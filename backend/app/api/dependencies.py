"""
FastAPI dependencies for dependency injection.
"""

from typing import Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import get_db

# Security scheme (can be used for future authentication)
security = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security),
    db: Session = Depends(get_db),
) -> Optional[dict]:
    """Get current authenticated user.

    Args:
        credentials: HTTP authorization credentials.
        db: Database session.

    Returns:
        User data or None if not authenticated.

    Note:
        Currently returns None as authentication is not implemented.
        Can be extended with JWT or other auth methods.
    """

    return None


def get_current_active_user(
    current_user: Optional[dict] = Depends(get_current_user),
) -> dict:
    """Get current active user.

    Args:
        current_user: Current user from get_current_user.

    Returns:
        User data.

    Raises:
        HTTPException: If user is not authenticated.
    """
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return current_user


def validate_chat_access(
    chat_id: int,
    db: Session = Depends(get_db),
) -> bool:
    """Validate if chat exists.

    Args:
        chat_id: Chat identifier.
        db: Database session.

    Returns:
        True if chat exists.

    Raises:
        HTTPException: If chat does not exist.
    """
    from app.db.repositories.chat import ChatRepository

    chat_repo = ChatRepository(db)
    chat = chat_repo.get(chat_id)

    if not chat:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Chat with id {chat_id} not found",
        )

    return True


# Pagination dependencies
def get_pagination_parameters(
    skip: int = 0,
    limit: int = settings.DEFAULT_PAGE_SIZE,
) -> dict:
    """Get pagination parameters.

    Args:
        skip: Number of items to skip.
        limit: Maximum number of items to return.

    Returns:
        Dictionary with pagination parameters.
    """
    return {
        "skip": max(skip, 0),
        "limit": min(max(limit, 1), settings.MAX_PAGE_SIZE),
    }


def get_message_limit(
    limit: int = settings.DEFAULT_PAGE_SIZE,
) -> int:
    """Get message limit with validation.

    Args:
        limit: Desired limit.

    Returns:
        Validated limit.
    """
    return min(max(limit, 1), settings.MAX_PAGE_SIZE)
