"""
User repository for user data access
"""
from typing import Optional
from sqlalchemy.orm import Session

from .base import BaseRepository
from ..models.user import User


class UserRepository(BaseRepository[User]):
    """Repository for user data access"""

    def __init__(self, db: Session):
        super().__init__(User, db)

    def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email"""
        return self.db.query(User).filter(User.email == email).first()

    def get_by_username(self, username: str) -> Optional[User]:
        """Get user by username"""
        return self.db.query(User).filter(User.username == username).first()

    def get_active_users(self, skip: int = 0, limit: int = 100):
        """Get active users"""
        return self.db.query(User).filter(
            User.is_active == True
        ).offset(skip).limit(limit).all()

    def get_superusers(self, skip: int = 0, limit: int = 100):
        """Get superusers"""
        return self.db.query(User).filter(
            User.is_superuser == True
        ).offset(skip).limit(limit).all()
