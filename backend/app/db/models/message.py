"""
Message model representing a message in a chat.
"""

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.db.models.chat import Chat


class Message(Base):
    """Message model for storing chat messages.

    Attributes:
        id: Primary key identifier.
        chat_id: Foreign key to chat.
        text: Message text (1-5000 characters).
        created_at: Message creation timestamp.
        chat: Relationship to parent chat.
    """

    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    chat_id: Mapped[int] = mapped_column(
        ForeignKey("chats.id", ondelete="CASCADE"), nullable=False, index=True
    )
    text: Mapped[str] = mapped_column(String(5000), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),  # pylint: disable=not-callable
        default=datetime.now,
        nullable=False,
        index=True,
    )

    # Relationships
    chat: Mapped["Chat"] = relationship("Chat", back_populates="messages")

    def __repr__(self) -> str:
        """String representation of Message.

        Returns:
            String representation.
        """
        return f"<Message(id={self.id}, chat_id={self.chat_id})>"
