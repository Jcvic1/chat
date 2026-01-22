"""
Chat model representing a chat room.
"""

from datetime import datetime
from typing import TYPE_CHECKING, List

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.db.models.message import Message


class Chat(Base):
    """Chat model for storing chat information.

    Attributes:
        id: Primary key identifier.
        title: Chat title (1-200 characters).
        created_at: Chat creation timestamp.
        messages: Relationship to messages in this chat.
    """

    __tablename__ = "chats"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),  # pylint: disable=not-callable
        default=datetime.now,
        nullable=False,
    )

    # Relationships
    messages: Mapped[List["Message"]] = relationship(
        "Message",
        back_populates="chat",
        cascade="all, delete-orphan",
        lazy="selectin",
        order_by="Message.created_at",
    )

    def __repr__(self) -> str:
        """String representation of Chat.

        Returns:
            String representation.
        """
        return f"<Chat(id={self.id}, title='{self.title}')>"
