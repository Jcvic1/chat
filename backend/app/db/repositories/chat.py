"""
Chat repository for chat-specific operations.
"""

from typing import Optional, Sequence

from sqlalchemy import desc, func, select
from sqlalchemy.orm import Session

from app.db.models.chat import Chat
from app.db.models.message import Message

from .base import BaseRepository


class ChatRepository(BaseRepository[Chat]):
    """Repository for chat operations.

    Args:
        db: Database session.
    """

    def __init__(self, db: Session) -> None:
        """Initialize chat repository.

        Args:
            db: Database session.
        """
        super().__init__(Chat, db)

    def get_with_messages(
        self, chat_id: int, message_limit: int = 20
    ) -> Optional[Chat]:
        """Get chat with its latest messages.

        Args:
            chat_id: Chat identifier.
            message_limit: Maximum number of messages to load.

        Returns:
            Chat with messages or None if not found.
        """
        chat = self.db.execute(
            select(Chat).where(Chat.id == chat_id)
        ).scalar_one_or_none()

        if chat:
            stmt = (
                select(Message)
                .where(Message.chat_id == chat_id)
                .order_by(desc(Message.created_at))
                .limit(message_limit)
            )
            messages = self.db.execute(stmt).scalars().all()

            # Sort messages chronologically for the UI
            chat.messages = sorted(messages, key=lambda x: x.created_at)

        return chat

    def get_all_with_message_count(
        self, skip: int = 0, limit: int = 100
    ) -> Sequence[Chat]:
        """Get all chats with message count.

        Args:
            skip: Number of records to skip.
            limit: Maximum number of records to return.

        Returns:
            List of chats with message counts.
        """

        count_subquery = (
            select(
                Message.chat_id,
                func.count(Message.id).label("total"),  # pylint: disable=not-callable
            )
            .group_by(Message.chat_id)
            .subquery()
        )

        stmt = (
            select(Chat, count_subquery.c.total)
            .outerjoin(count_subquery, Chat.id == count_subquery.c.chat_id)
            .order_by(desc(Chat.created_at))
            .offset(skip)
            .limit(limit)
        )

        results = self.db.execute(stmt).all()

        final_chats = []
        for chat, total in results:
            chat.message_count = total or 0
            final_chats.append(chat)

        return final_chats

    def get_chat_messages(
        self, chat_id: int, skip: int = 0, limit: int = 100
    ) -> Sequence[Message]:
        """Get messages for a specific chat.

        Args:
            chat_id: Chat identifier.
            skip: Number of messages to skip.
            limit: Maximum number of messages to return.

        Returns:
            List of messages.
        """
        stmt = (
            select(Message)
            .where(Message.chat_id == chat_id)
            .order_by(Message.created_at)
            .offset(skip)
            .limit(limit)
        )
        return self.db.execute(stmt).scalars().all()
