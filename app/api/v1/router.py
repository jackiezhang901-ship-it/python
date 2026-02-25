"""
API v1 router - aggregates all v1 endpoints
"""
from fastapi import APIRouter

from .auth import router as auth_router
from .users import router as users_router

router = APIRouter()

# Include sub-routers
router.include_router(auth_router, prefix="/auth", tags=["Authentication"])
router.include_router(users_router, prefix="/users", tags=["Users"])
