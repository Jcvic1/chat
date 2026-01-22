"""
Message schemas for request/response validation.
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.core.config import settings
from app.core.validation import sanitize_input


class MessageBase(BaseModel):
    """Base message schema with common fields.

    Attributes:
        text: Message text (1-5000 characters).
    """

    text: str = Field(
        ...,
        min_length=settings.MIN_MESSAGE_LENGTH,
        max_length=settings.MAX_MESSAGE_LENGTH,
        description="Message text (1-5000 characters)",
    )

    @field_validator("text", mode="before")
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
        json_schema_extra={"example": {"text": "Hello, world!"}},
    )


class MessageCreate(MessageBase):
    """Schema for creating a new message."""

    model_config = ConfigDict(json_schema_extra={"example": {"text": "Hello, world!"}})


class MessageUpdate(MessageBase):
    """Schema for updating an existing message."""


class MessageInDB(MessageBase):
    """Message schema for database representation.

    Attributes:
        id: Message identifier.
        chat_id: ID of the chat this message belongs to.
        created_at: Message creation timestamp.
    """

    id: int
    chat_id: int
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "chat_id": 1,
                "text": "Hello, world!",
                "created_at": "2024-01-01T12:00:00Z",
            }
        },
    )


class MessageResponse(MessageInDB):
    """Message schema for API responses."""


class MessagesWithCount(MessageInDB):
    """Message schema for API responses with message count."""

    messages_count: int
