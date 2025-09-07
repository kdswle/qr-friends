from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from database import get_db
from models import User, Profile, UserScore, CollectedProfile
from schemas import (
    ProfileCreate, ProfileResponse, ProfileQRResponse,
    ProfileCollectRequest, ProfileCollectResponse, 
    CollectedProfilesResponse, CollectedProfileItem
)

router = APIRouter(tags=["profiles"])


@router.post("/users/{user_id}/profile", response_model=ProfileResponse, status_code=status.HTTP_201_CREATED)
async def create_or_update_profile(user_id: str, profile_data: ProfileCreate, db: Session = Depends(get_db)):
    """Create or update user profile"""
    # Check if user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    
    # Check if profile already exists
    existing_profile = db.query(Profile).filter(Profile.user_id == user_id).first()
    
    qr_code_data = {
        "user_id": user_id,
        "department": profile_data.department,
        "name": profile_data.name,
        "hobby": profile_data.hobby
    }
    
    if existing_profile:
        # Update existing profile
        existing_profile.department = profile_data.department
        existing_profile.name = profile_data.name
        existing_profile.hobby = profile_data.hobby
        existing_profile.qr_code_data = qr_code_data
        db.commit()
        db.refresh(existing_profile)
        return ProfileResponse.from_orm(existing_profile)
    else:
        # Create new profile
        new_profile = Profile(
            user_id=user_id,
            department=profile_data.department,
            name=profile_data.name,
            hobby=profile_data.hobby,
            qr_code_data=qr_code_data
        )
        db.add(new_profile)
        db.commit()
        db.refresh(new_profile)
        return ProfileResponse.from_orm(new_profile)


@router.get("/users/{user_id}/profile", response_model=ProfileResponse)
async def get_user_profile(user_id: str, db: Session = Depends(get_db)):
    """Get user profile"""
    profile = db.query(Profile).filter(Profile.user_id == user_id).first()
    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )
    return ProfileResponse.from_orm(profile)


@router.get("/profiles/{profile_id}", response_model=ProfileQRResponse)
async def get_profile_by_id(profile_id: int, db: Session = Depends(get_db)):
    """Get profile by ID (for QR code scanning)"""
    profile = db.query(Profile).filter(Profile.id == profile_id).first()
    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )
    return ProfileQRResponse.from_orm(profile)


@router.post("/users/{user_id}/collect", response_model=ProfileCollectResponse, status_code=status.HTTP_201_CREATED)
async def collect_profile(user_id: str, collect_data: ProfileCollectRequest, db: Session = Depends(get_db)):
    """Collect a profile (QR scan)"""
    # Check if collector user exists
    collector = db.query(User).filter(User.id == user_id).first()
    if not collector:
        raise HTTPException(
            status_code=404,
            detail="Collector user not found"
        )
    
    # Check if profile to collect exists
    profile = db.query(Profile).filter(Profile.id == collect_data.profile_id).first()
    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )
    
    # Check if user is trying to collect their own profile
    if profile.user_id == user_id:
        raise HTTPException(
            status_code=400,
            detail="Cannot collect your own profile"
        )
    
    # Check if profile already collected
    existing_collection = db.query(CollectedProfile).filter(
        CollectedProfile.collector_user_id == user_id,
        CollectedProfile.collected_profile_id == collect_data.profile_id
    ).first()
    
    if existing_collection:
        raise HTTPException(
            status_code=409,
            detail="Profile already collected"
        )
    
    try:
        # Create collection record
        collection = CollectedProfile(
            collector_user_id=user_id,
            collected_profile_id=collect_data.profile_id,
            points_earned=1
        )
        db.add(collection)
        
        # Update user score
        user_score = db.query(UserScore).filter(UserScore.user_id == user_id).first()
        if user_score:
            user_score.total_score += 1
            user_score.profiles_collected += 1
        else:
            # Create score record if doesn't exist
            user_score = UserScore(
                user_id=user_id,
                total_score=1,
                profiles_collected=1
            )
            db.add(user_score)
        
        db.commit()
        
        return ProfileCollectResponse(
            message="Profile collected successfully",
            points_earned=1,
            total_score=user_score.total_score,
            collected_profile=ProfileQRResponse.from_orm(profile)
        )
        
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Profile already collected"
        )


@router.get("/users/{user_id}/collected", response_model=CollectedProfilesResponse)
async def get_collected_profiles(user_id: str, db: Session = Depends(get_db)):
    """Get all profiles collected by user"""
    # Check if user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    
    # Get user score
    user_score = db.query(UserScore).filter(UserScore.user_id == user_id).first()
    total_score = user_score.total_score if user_score else 0
    
    # Get collected profiles
    collections = db.query(CollectedProfile, Profile).join(
        Profile, CollectedProfile.collected_profile_id == Profile.id
    ).filter(
        CollectedProfile.collector_user_id == user_id
    ).order_by(CollectedProfile.collected_at.desc()).all()
    
    collected_items = []
    for collection, profile in collections:
        collected_items.append(CollectedProfileItem(
            id=profile.id,
            name=profile.name,
            department=profile.department,
            hobby=profile.hobby,
            collected_at=collection.collected_at,
            points_earned=collection.points_earned
        ))
    
    return CollectedProfilesResponse(
        total_collected=len(collected_items),
        total_score=total_score,
        profiles=collected_items
    )