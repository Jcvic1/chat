"""
Unit tests for service layer.
"""

import pytest

from app.core.exceptions import NotFoundError
from app.schemas.chat import ChatCreate, ChatUpdate
from app.schemas.message import MessageCreate
from app.services.chat import ChatService
from app.services.message import MessageService


class TestChatService:
    """Test cases for ChatService."""

    def test_create_chat(self, db_session):
        """Test creating a chat."""
        chat_service = ChatService(db_session)
        chat_data = ChatCreate(title="Test Chat")

        chat = chat_service.create_chat(chat_data)

        assert chat.id is not None
        assert chat.title == "Test Chat"
        assert chat.created_at is not None

    def test_get_chat(self, db_session, test_chat):
        """Test getting a chat by ID."""
        chat_service = ChatService(db_session)

        chat = chat_service.get_chat(test_chat.id)

        assert chat is not None
        assert chat.id == test_chat.id
        assert chat.title == test_chat.title

    def test_get_chat_not_found(self, db_session):
        """Test getting a non-existent chat."""
        chat_service = ChatService(db_session)

        chat = chat_service.get_chat(999)

        assert chat is None

    def test_get_chat_with_messages(self, db_session, test_chat, test_message):
        """Test getting a chat with messages."""
        chat_service = ChatService(db_session)

        chat = chat_service.get_chat_with_messages(test_chat.id)

        assert chat is not None
        assert len(chat.messages) == 1
        assert chat.messages[0].text == test_message.text

    def test_get_chat_with_messages_not_found(self, db_session):
        """Test getting non-existent chat with messages."""
        chat_service = ChatService(db_session)

        with pytest.raises(NotFoundError):
            chat_service.get_chat_with_messages(999)

    def test_update_chat(self, db_session, test_chat):
        """Test updating a chat."""
        chat_service = ChatService(db_session)
        update_data = ChatUpdate(title="Updated Chat")

        updated_chat = chat_service.update_chat(test_chat.id, update_data)

        assert updated_chat is not None
        assert updated_chat.title == "Updated Chat"
        assert updated_chat.id == test_chat.id

    def test_update_chat_not_found(self, db_session):
        """Test updating a non-existent chat."""
        chat_service = ChatService(db_session)
        update_data = ChatUpdate(title="Updated Chat")

        with pytest.raises(NotFoundError):
            chat_service.update_chat(999, update_data)

    def test_delete_chat(self, db_session, test_chat):
        """Test deleting a chat."""
        chat_service = ChatService(db_session)

        result = chat_service.delete_chat(test_chat.id)

        assert result is True

        # Verify chat is deleted
        chat = chat_service.get_chat(test_chat.id)
        assert chat is None

    def test_delete_chat_not_found(self, db_session):
        """Test deleting a non-existent chat."""
        chat_service = ChatService(db_session)

        with pytest.raises(NotFoundError):
            chat_service.delete_chat(999)

    def test_get_chats(self, db_session):
        """Test getting multiple chats."""
        chat_service = ChatService(db_session)

        # Create multiple chats
        for i in range(3):
            chat_data = ChatCreate(title=f"Test Chat {i}")
            chat_service.create_chat(chat_data)

        chats = chat_service.get_chats(limit=10)

        assert len(chats) >= 3

    def test_get_chat_messages(self, db_session, test_chat):
        """Test getting chat messages."""
        chat_service = ChatService(db_session)

        # Create multiple messages
        for i in range(3):
            message_data = MessageCreate(text=f"Message {i}")
            message_service = MessageService(db_session)
            message_service.create_message(
                chat_id=test_chat.id, message_data=message_data
            )

        messages = chat_service.get_chat_messages(test_chat.id, limit=10)

        assert len(messages) == 3


class TestMessageService:
    """Test cases for MessageService."""

    def test_create_message(self, db_session, test_chat):
        """Test creating a message."""
        message_service = MessageService(db_session)
        message_data = MessageCreate(text="Test Message")

        message = message_service.create_message(
            chat_id=test_chat.id, message_data=message_data
        )

        assert message.id is not None
        assert message.text == "Test Message"
        assert message.chat_id == test_chat.id
        assert message.created_at is not None

    def test_create_message_chat_not_found(self, db_session):
        """Test creating a message for non-existent chat."""
        message_service = MessageService(db_session)
        message_data = MessageCreate(text="Test Message")

        with pytest.raises(NotFoundError):
            message_service.create_message(chat_id=999, message_data=message_data)

    def test_get_message(self, db_session, test_message):
        """Test getting a message by ID."""
        message_service = MessageService(db_session)

        message = message_service.get_message(test_message.id)

        assert message is not None
        assert message.id == test_message.id
        assert message.text == test_message.text

    def test_get_latest_messages(self, db_session, test_chat):
        """Test getting latest messages."""
        message_service = MessageService(db_session)

        # Create multiple messages
        for i in range(5):
            message_data = MessageCreate(text=f"Message {i}")
            message_service.create_message(
                chat_id=test_chat.id, message_data=message_data
            )

        messages = message_service.get_latest_messages(test_chat.id, limit=3)

        assert len(messages) == 3
        assert all(msg.chat_id == test_chat.id for msg in messages)
