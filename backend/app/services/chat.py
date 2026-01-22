"""
Chat service for business logic operations.
"""

from typing import Optional, Sequence

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.db.models.chat import Chat
from app.db.models.message import Message
from app.db.repositories.chat import ChatRepository
from app.db.repositories.message import MessageRepository
from app.schemas.chat import ChatCreate, ChatUpdate


class ChatService:
    """Service for chat operations."""

    def __init__(self, db: Session) -> None:
        """Initialize chat service.

        Args:
            db: Database session.
        """
        self.chat_repo = ChatRepository(db)
        self.message_repo = MessageRepository(db)

    def create_chat(self, chat_data: ChatCreate) -> Chat:
        """Create a new chat.

        Args:
            chat_data: Chat creation data.

        Returns:
            Created chat data.

        Raises:
            ValidationError: If chat data is invalid.
        """
        return self.chat_repo.create(**chat_data.model_dump())

    def get_chat(self, chat_id: int) -> Optional[Chat]:
        """Get a chat by ID.

        Args:
            chat_id: Chat identifier.

        Returns:
            Chat data or None if not found.
        """
        return self.chat_repo.get(chat_id)

    def get_chat_with_messages(
        self, chat_id: int, message_limit: int = 20
    ) -> Optional[Chat]:
        """Get a chat with its latest messages.

        Args:
            chat_id: Chat identifier.
            message_limit: Maximum number of messages to include.

        Returns:
            Chat with messages or None if not found.

        Raises:
            NotFoundError: If chat is not found.
        """
        chat = self.chat_repo.get_with_messages(chat_id, message_limit)
        if not chat:
            raise NotFoundError(resource="chat", resource_id=chat_id)
        return chat

    def get_chats(self, skip: int = 0, limit: int = 100) -> Sequence[Chat]:
        """Get multiple chats with pagination.

        Args:
            skip: Number of chats to skip.
            limit: Maximum number of chats to return.

        Returns:
            List of chats.
        """
        return self.chat_repo.get_all_with_message_count(skip, limit)

    def update_chat(self, chat_id: int, chat_data: ChatUpdate) -> Optional[Chat]:
        """Update a chat.

        Args:
            chat_id: Chat identifier.
            chat_data: Chat update data.

        Returns:
            Updated chat data or None if not found.

        Raises:
            NotFoundError: If chat is not found.
        """
        chat = self.chat_repo.update(chat_id, **chat_data.model_dump())
        if not chat:
            raise NotFoundError(resource="chat", resource_id=chat_id)
        return chat

    def delete_chat(self, chat_id: int) -> bool:
        """Delete a chat.

        Args:
            chat_id: Chat identifier.

        Returns:
            True if deleted, False if not found.

        Raises:
            NotFoundError: If chat is not found.
        """
        chat = self.chat_repo.get(chat_id)
        if not chat:
            raise NotFoundError(resource="chat", resource_id=chat_id)

        return self.chat_repo.delete(chat_id)

    def get_chat_messages(
        self, chat_id: int, skip: int = 0, limit: int = 100
    ) -> Sequence[Message]:
        """Get messages for a chat.

        Args:
            chat_id: Chat identifier.
            skip: Number of messages to skip.
            limit: Maximum number of messages to return.

        Returns:
            List of messages.

        Raises:
            NotFoundError: If chat is not found.
        """
        # Verify chat exists
        chat = self.chat_repo.get(chat_id)
        if not chat:
            raise NotFoundError(resource="chat", resource_id=chat_id)

        return self.chat_repo.get_chat_messages(chat_id, skip, limit)
