from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import get_db
from models import User, UserScore
from schemas import UserScoreResponse, RankingResponse, RankingEntry, TopRankingResponse

router = APIRouter(tags=["scores"])


@router.get("/users/{user_id}/score", response_model=UserScoreResponse)
async def get_user_score(user_id: str, db: Session = Depends(get_db)):
    """Get user score and rank"""
    # Check if user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    
    # Get user score
    user_score = db.query(UserScore).filter(UserScore.user_id == user_id).first()
    if not user_score:
        # Create initial score if doesn't exist
        user_score = UserScore(
            user_id=user_id,
            total_score=0,
            profiles_collected=0
        )
        db.add(user_score)
        db.commit()
        db.refresh(user_score)
    
    # Calculate rank
    rank_query = text("""
        SELECT COUNT(*) + 1 as rank
        FROM user_scores us
        WHERE (us.total_score > :user_score)
           OR (us.total_score = :user_score AND us.profiles_collected > :profiles_collected)
           OR (us.total_score = :user_score AND us.profiles_collected = :profiles_collected AND us.user_id < :user_id)
    """)
    
    rank_result = db.execute(rank_query, {
        "user_score": user_score.total_score,
        "profiles_collected": user_score.profiles_collected,
        "user_id": user_id
    }).fetchone()
    
    rank = rank_result[0] if rank_result else 1
    
    return UserScoreResponse(
        user_id=user_id,
        total_score=user_score.total_score,
        profiles_collected=user_score.profiles_collected,
        rank=rank,
        last_updated=user_score.last_updated
    )


@router.get("/ranking", response_model=RankingResponse)
async def get_ranking(db: Session = Depends(get_db)):
    """Get full ranking"""
    ranking_query = text("""
        SELECT 
            ROW_NUMBER() OVER (ORDER BY us.total_score DESC, us.profiles_collected DESC, u.created_at ASC) as rank_number,
            u.id as user_id,
            u.name,
            u.department,
            us.total_score,
            us.profiles_collected
        FROM users u
        JOIN user_scores us ON u.id = us.user_id
        ORDER BY us.total_score DESC, us.profiles_collected DESC, u.created_at ASC
    """)
    
    results = db.execute(ranking_query).fetchall()
    
    ranking = []
    for row in results:
        ranking.append(RankingEntry(
            rank=row.rank_number,
            user_id=row.user_id,
            name=row.name,
            department=row.department,
            total_score=row.total_score,
            profiles_collected=row.profiles_collected
        ))
    
    return RankingResponse(ranking=ranking)


@router.get("/ranking/top/{limit}", response_model=TopRankingResponse)
async def get_top_ranking(limit: int, db: Session = Depends(get_db)):
    """Get top N ranking"""
    if limit <= 0 or limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 100"
        )
    
    ranking_query = text("""
        SELECT 
            ROW_NUMBER() OVER (ORDER BY us.total_score DESC, us.profiles_collected DESC, u.created_at ASC) as rank_number,
            u.id as user_id,
            u.name,
            u.department,
            us.total_score,
            us.profiles_collected
        FROM users u
        JOIN user_scores us ON u.id = us.user_id
        ORDER BY us.total_score DESC, us.profiles_collected DESC, u.created_at ASC
        LIMIT :limit
    """)
    
    results = db.execute(ranking_query, {"limit": limit}).fetchall()
    
    ranking = []
    for row in results:
        ranking.append(RankingEntry(
            rank=row.rank_number,
            user_id=row.user_id,
            name=row.name,
            department=row.department,
            total_score=row.total_score,
            profiles_collected=row.profiles_collected
        ))
    
    return TopRankingResponse(limit=limit, ranking=ranking)