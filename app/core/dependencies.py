"""
Common dependencies for routes
"""
from fastapi import Depends
from sqlalchemy.orm import Session

from .database import get_db
from .security import get_current_active_user, get_current_superuser
from ..models.user import User


def get_current_user_optional(
    db: Session = Depends(get_db)
) -> User:
    """
    Get current user if authenticated, otherwise return None
    This is a simplified version for demonstration
    """
    # In a real application, you might want to handle optional authentication
    # This is just a placeholder
    return None


def require_superuser(
    current_user: User = Depends(get_current_superuser)
) -> User:
    """
    Require superuser authentication
    """
    return current_user


def require_active_user(
    current_user: User = Depends(get_current_active_user)
) -> User:
    """
    Require active user authentication
    """
    return current_user
