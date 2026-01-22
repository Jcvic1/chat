"""
Message repository for message-specific operations.
"""

from typing import Sequence

from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.db.models.message import Message

from .base import BaseRepository


class MessageRepository(BaseRepository[Message]):
    """Repository for message operations.

    Args:
        db: Database session.
    """

    def __init__(self, db: Session) -> None:
        """Initialize message repository.

        Args:
            db: Database session.
        """
        super().__init__(Message, db)

    def get_latest_messages(self, chat_id: int, limit: int = 20) -> Sequence[Message]:
        """Get latest messages for a chat.

        Args:
            chat_id: Chat identifier.
            limit: Maximum number of messages to return.

        Returns:
            List of messages sorted by creation time (ascending).
        """
        stmt = (
            select(Message)
            .where(Message.chat_id == chat_id)
            .order_by(desc(Message.created_at))
            .limit(limit)
        )
        messages = self.db.execute(stmt).scalars().all()

        # Return in chronological order for UI
        return sorted(messages, key=lambda x: x.created_at)

    def get_messages_before(
        self, chat_id: int, before_id: int, limit: int = 20
    ) -> Sequence[Message]:
        """Get messages before a specific message using cursor-based logic.

        Args:
            chat_id: Chat identifier.
            before_id: Message ID to get messages before.
            limit: Maximum number of messages to return.

        Returns:
            List of messages sorted by creation time (descending).
        """

        target = self.get(before_id)
        if not target:
            return []

        stmt = (
            select(Message)
            .where(Message.chat_id == chat_id, Message.created_at < target.created_at)
            .order_by(desc(Message.created_at), desc(Message.id))
            .limit(limit)
        )

        return self.db.execute(stmt).scalars().all()
