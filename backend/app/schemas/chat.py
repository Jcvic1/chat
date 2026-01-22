"""
Chat schemas for request/response validation.
"""

from datetime import datetime
from typing import List

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.core.config import settings
from app.core.validation import sanitize_input

from .message import MessageResponse


class ChatBase(BaseModel):
    """Base chat schema with common fields.

    Attributes:
        title: Chat title (1-200 characters).
    """

    title: str = Field(
        ...,
        min_length=settings.MIN_MESSAGE_LENGTH,
        max_length=settings.MAX_CHAT_TITLE_LENGTH,
        description="Chat title (1-200 characters)",
    )

    @field_validator("title", mode="before")
    @classmethod
    def sanitize_text(cls, v: str) -> str:
        """Sanitize user input to prevent XSS and other attacks.

        Args:
            text: Input text to sanitize.

        Returns:
            Sanitized text.
        """
        return sanitize_input(v)

    model_config = ConfigDict(
        str_strip_whitespace=True,
        from_attributes=True,
        json_schema_extra={"example": {"title": "General Discussion"}},
    )


class ChatCreate(ChatBase):
    """Schema for creating a new chat."""


class ChatUpdate(ChatBase):
    """Schema for updating an existing chat."""


class ChatInDB(ChatBase):
    """Chat schema for database representation.

    Attributes:
        id: Chat identifier.
        created_at: Chat creation timestamp.
    """

    id: int
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "title": "General Discussion",
                "created_at": "2024-01-01T12:00:00Z",
            }
        },
    )


class ChatWithMessages(ChatInDB):
    """Chat schema including messages.

    Attributes:
        messages: List of messages in the chat.
    """

    messages: List[MessageResponse] = Field(
        default_factory=list, description="List of messages in the chat"
    )

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "title": "General Discussion",
                "created_at": "2024-01-01T12:00:00Z",
                "messages": [],
            }
        },
    )


class ChatResponse(ChatInDB):
    """Chat schema for API responses."""
