"""
API v1 router configuration.
"""

from fastapi import APIRouter

from .endpoints import chats

api_router = APIRouter()

# Include routers
api_router.include_router(chats.router, prefix="/chats", tags=["chats"])
