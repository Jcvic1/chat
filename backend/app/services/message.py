"""
Message service for business logic operations.
"""

from typing import Optional, Sequence

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.db.models.message import Message
from app.db.repositories.chat import ChatRepository
from app.db.repositories.message import MessageRepository
from app.schemas.message import MessageCreate, MessageUpdate


class MessageService:
    """Service for message operations."""

    def __init__(self, db: Session) -> None:
        """Initialize message service.

        Args:
            db: Database session.
        """
        self.message_repo = MessageRepository(db)
        self.chat_repo = ChatRepository(db)

    def create_message(self, chat_id: int, message_data: MessageCreate) -> Message:
        """Create a new message.

        Args:
            chat_id: Chat identifier.
            message_data: Message creation data.

        Returns:
            Created message data.

        Raises:
            NotFoundError: If chat is not found.
            ValidationError: If message data is invalid.
        """
        # Verify chat exists
        chat = self.chat_repo.get(chat_id)
        if not chat:
            raise NotFoundError(resource="chat", resource_id=chat_id)

        return self.message_repo.create(chat_id=chat_id, **message_data.model_dump())

    def get_message(self, message_id: int) -> Optional[Message]:
        """Get a message by ID.

        Args:
            message_id: Message identifier.

        Returns:
            Message data or None if not found.
        """
        return self.message_repo.get(message_id)

    def get_messages(
        self, chat_id: Optional[int] = None, skip: int = 0, limit: int = 100
    ) -> Sequence[Message]:
        """Get multiple messages with optional filtering.

        Args:
            chat_id: Optional chat ID filter.
            skip: Number of messages to skip.
            limit: Maximum number of messages to return.

        Returns:
            List of messages.
        """
        filters = {}
        if chat_id:
            filters["chat_id"] = chat_id

        return self.message_repo.get_multi(skip, limit, **filters)

    def get_latest_messages(self, chat_id: int, limit: int = 20) -> Sequence[Message]:
        """Get latest messages for a chat.

        Args:
            chat_id: Chat identifier.
            limit: Maximum number of messages to return.

        Returns:
            List of latest messages.

        Raises:
            NotFoundError: If chat is not found.
        """
        # Verify chat exists
        chat = self.chat_repo.get(chat_id)
        if not chat:
            raise NotFoundError(resource="chat", resource_id=chat_id)

        return self.message_repo.get_latest_messages(chat_id, limit)

    def update_message(
        self, message_id: int, message_data: MessageUpdate
    ) -> Optional[Message]:
        """Update a message.

        Args:
            message_id: Message identifier.
            message_data: Message update data.

        Returns:
            Updated message data or None if not found.

        Raises:
            NotFoundError: If message is not found.
        """
        message = self.message_repo.update(message_id, **message_data.model_dump())
        if not message:
            raise NotFoundError(resource="message", resource_id=message_id)
        return message

    def delete_message(self, message_id: int) -> bool:
        """Delete a message.

        Args:
            message_id: Message identifier.

        Returns:
            True if deleted, False if not found.

        Raises:
            NotFoundError: If message is not found.
        """
        message = self.message_repo.get(message_id)
        if not message:
            raise NotFoundError(resource="message", resource_id=message_id)

        return self.message_repo.delete(message_id)
