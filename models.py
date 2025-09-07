from sqlalchemy import Column, String, Integer, Text, JSON, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime
from typing import Optional, Dict, Any

Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    
    id = Column(String(255), primary_key=True)
    name = Column(String(255), nullable=False)
    department = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=func.current_timestamp())
    updated_at = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())
    
    profiles = relationship("Profile", back_populates="user", cascade="all, delete-orphan")
    user_score = relationship("UserScore", back_populates="user", uselist=False, cascade="all, delete-orphan")
    collected_profiles = relationship("CollectedProfile", foreign_keys="[CollectedProfile.collector_user_id]", back_populates="collector_user", cascade="all, delete-orphan")
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "department": self.department,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }


class Profile(Base):
    __tablename__ = "profiles"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(255), ForeignKey("users.id"), nullable=False)
    department = Column(String(255), nullable=False)
    name = Column(String(255), nullable=False)
    hobby = Column(Text)
    qr_code_data = Column(JSON)
    created_at = Column(DateTime, default=func.current_timestamp())
    updated_at = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())
    
    user = relationship("User", back_populates="profiles")
    collected_by = relationship("CollectedProfile", foreign_keys="[CollectedProfile.collected_profile_id]", back_populates="collected_profile", cascade="all, delete-orphan")
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "user_id": self.user_id,
            "department": self.department,
            "name": self.name,
            "hobby": self.hobby,
            "qr_code_data": self.qr_code_data,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }
    
    def to_qr_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "user_id": self.user_id,
            "department": self.department,
            "name": self.name,
            "hobby": self.hobby
        }


class UserScore(Base):
    __tablename__ = "user_scores"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(255), ForeignKey("users.id"), nullable=False, unique=True)
    total_score = Column(Integer, default=0)
    profiles_collected = Column(Integer, default=0)
    last_updated = Column(DateTime, default=func.current_timestamp(), onupdate=func.current_timestamp())
    created_at = Column(DateTime, default=func.current_timestamp())
    
    user = relationship("User", back_populates="user_score")
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "user_id": self.user_id,
            "total_score": self.total_score,
            "profiles_collected": self.profiles_collected,
            "last_updated": self.last_updated.isoformat() if self.last_updated else None,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }


class CollectedProfile(Base):
    __tablename__ = "collected_profiles"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    collector_user_id = Column(String(255), ForeignKey("users.id"), nullable=False)
    collected_profile_id = Column(Integer, ForeignKey("profiles.id"), nullable=False)
    collected_at = Column(DateTime, default=func.current_timestamp())
    points_earned = Column(Integer, default=1)
    
    __table_args__ = (UniqueConstraint('collector_user_id', 'collected_profile_id', name='unique_collection'),)
    
    collector_user = relationship("User", foreign_keys=[collector_user_id], back_populates="collected_profiles")
    collected_profile = relationship("Profile", foreign_keys=[collected_profile_id], back_populates="collected_by")
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "collector_user_id": self.collector_user_id,
            "collected_profile_id": self.collected_profile_id,
            "collected_at": self.collected_at.isoformat() if self.collected_at else None,
            "points_earned": self.points_earned
        }