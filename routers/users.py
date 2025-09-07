from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List

from database import get_db
from models import User, UserScore
from schemas import UserCreate, UserUpdate, UserResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Create a new user"""
    db_user = db.query(User).filter(User.id == user.id).first()
    if db_user:
        raise HTTPException(
            status_code=409,
            detail="User already exists"
        )
    
    try:
        new_user = User(
            id=user.id,
            name=user.name,
            department=user.department
        )
        db.add(new_user)
        
        # Create initial user score record
        user_score = UserScore(
            user_id=user.id,
            total_score=0,
            profiles_collected=0
        )
        db.add(user_score)
        
        db.commit()
        db.refresh(new_user)
        
        return UserResponse.from_orm(new_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="User already exists"
        )


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str, db: Session = Depends(get_db)):
    """Get user by ID"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return UserResponse.from_orm(user)


@router.put("/{user_id}", response_model=UserResponse)
async def update_user(user_id: str, user_update: UserUpdate, db: Session = Depends(get_db)):
    """Update user information"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    
    if user_update.name is not None:
        user.name = user_update.name
    if user_update.department is not None:
        user.department = user_update.department
    
    db.commit()
    db.refresh(user)
    
    return UserResponse.from_orm(user)