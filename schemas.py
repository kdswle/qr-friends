from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


# User schemas
class UserCreate(BaseModel):
    id: str = Field(..., min_length=1, max_length=255, description="Unique user identifier")
    name: str = Field(..., min_length=1, max_length=255, description="User's full name")
    department: str = Field(..., min_length=1, max_length=255, description="User's department")


class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255, description="User's full name")
    department: Optional[str] = Field(None, min_length=1, max_length=255, description="User's department")


class UserResponse(BaseModel):
    id: str
    name: str
    department: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# Profile schemas
class ProfileCreate(BaseModel):
    department: str = Field(..., min_length=1, max_length=255, description="User's department")
    name: str = Field(..., min_length=1, max_length=255, description="User's full name")
    hobby: Optional[str] = Field(None, description="User's hobbies")


class ProfileResponse(BaseModel):
    id: int
    user_id: str
    department: str
    name: str
    hobby: Optional[str] = None
    qr_code_data: Optional[Dict[str, Any]] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ProfileQRResponse(BaseModel):
    id: int
    user_id: str
    department: str
    name: str
    hobby: Optional[str] = None

    class Config:
        from_attributes = True


# Collection schemas
class ProfileCollectRequest(BaseModel):
    profile_id: int = Field(..., gt=0, description="ID of the profile to collect")


class ProfileCollectResponse(BaseModel):
    message: str
    points_earned: int
    total_score: int
    collected_profile: ProfileQRResponse


class CollectedProfileItem(BaseModel):
    id: int
    name: str
    department: str
    hobby: Optional[str] = None
    collected_at: datetime
    points_earned: int

    class Config:
        from_attributes = True


class CollectedProfilesResponse(BaseModel):
    total_collected: int
    total_score: int
    profiles: List[CollectedProfileItem]


# Score schemas
class UserScoreResponse(BaseModel):
    user_id: str
    total_score: int
    profiles_collected: int
    rank: Optional[int] = None
    last_updated: Optional[datetime] = None

    class Config:
        from_attributes = True


# Ranking schemas
class RankingEntry(BaseModel):
    rank: int
    user_id: str
    name: str
    department: str
    total_score: int
    profiles_collected: int

    class Config:
        from_attributes = True


class RankingResponse(BaseModel):
    ranking: List[RankingEntry]


class TopRankingResponse(BaseModel):
    limit: int
    ranking: List[RankingEntry]


# Health schema
class HealthResponse(BaseModel):
    status: str
    timestamp: datetime
    database: str


# Error schemas
class ErrorDetail(BaseModel):
    field: str
    message: str


class ErrorResponse(BaseModel):
    error: str
    message: str
    details: Optional[List[str]] = None