"""
Unit tests for Pydantic schemas.
"""

import pytest
from pydantic import ValidationError

from app.schemas.chat import ChatCreate, ChatUpdate
from app.schemas.message import MessageCreate, MessageUpdate


class TestChatSchemas:
    """Test cases for chat schemas."""

    def test_chat_create_valid(self):
        """Test valid chat creation."""
        chat = ChatCreate(title="Valid Chat")
        assert chat.title == "Valid Chat"

    def test_chat_create_empty_title(self):
        """Test chat creation with empty title."""
        with pytest.raises(ValidationError):
            ChatCreate(title="")

    def test_chat_create_title_whitespace(self):
        """Test chat creation with whitespace-only title."""
        with pytest.raises(ValidationError):
            ChatCreate(title="   ")

    def test_chat_create_title_too_long(self):
        """Test chat creation with title too long."""
        long_title = "a" * 201
        with pytest.raises(ValidationError):
            ChatCreate(title=long_title)

    def test_chat_create_title_trimming(self):
        """Test chat title trimming."""
        chat = ChatCreate(title="  Test Chat  ")
        assert chat.title == "Test Chat"

    def test_chat_update_valid(self):
        """Test valid chat update."""
        chat = ChatUpdate(title="Updated Chat")
        assert chat.title == "Updated Chat"


class TestMessageSchemas:
    """Test cases for message schemas."""

    def test_message_create_valid(self):
        """Test valid message creation."""
        message = MessageCreate(text="Valid message")
        assert message.text == "Valid message"

    def test_message_create_empty_text(self):
        """Test message creation with empty text."""
        with pytest.raises(ValidationError):
            MessageCreate(text="")

    def test_message_create_text_whitespace(self):
        """Test message creation with whitespace-only text."""
        with pytest.raises(ValidationError):
            MessageCreate(text="   ")

    def test_message_create_text_too_long(self):
        """Test message creation with text too long."""
        long_text = "a" * 5001
        with pytest.raises(ValidationError):
            MessageCreate(text=long_text)

    def test_message_create_text_trimming(self):
        """Test message text trimming."""
        message = MessageCreate(text="  Test message  ")
        assert message.text == "Test message"

    def test_message_update_valid(self):
        """Test valid message update."""
        message = MessageUpdate(text="Updated message")
        assert message.text == "Updated message"
