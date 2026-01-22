"""
Pytest configuration and fixtures for testing.
"""

from typing import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import get_db
from app.main import app

# Test database URL (in-memory SQLite for tests)
SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///:memory:"

# Create test engine
engine = create_engine(
    SQLALCHEMY_TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
    echo=False,
)

# Create test session
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db() -> Generator[Session, None, None]:
    """Override the get_db dependency for testing.

    Yields:
        Test database session.
    """
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(scope="session")
def test_engine():
    """Fixture to create test database engine.

    Yields:
        SQLAlchemy engine.
    """
    return engine


@pytest.fixture(scope="function")
def db_session(test_engine) -> Generator[Session, None, None]:
    """Fixture to create a fresh database session for each test.

    Args:
        test_engine: Test database engine.

    Yields:
        Database session.
    """
    # Create the tables
    Base.metadata.create_all(bind=test_engine)

    # Create a new session
    session = TestingSessionLocal()

    try:
        yield session
    finally:
        session.close()
        # Drop all tables after test
        Base.metadata.drop_all(bind=test_engine)


@pytest.fixture(scope="function")
def client(db_session) -> Generator[TestClient, None, None]:
    """Fixture to create a test client with overridden database session.

    Args:
        db_session: Database session.

    Yields:
        Test client.
    """

    # Override get_db with the current session
    def override_get_db_for_test():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db_for_test

    with TestClient(app, base_url="http://localhost") as test_client:
        yield test_client

    # Clear overrides
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def test_chat(db_session):
    """Fixture to create a test chat.

    Args:
        db_session: Database session.

    Returns:
        Chat instance.
    """
    from app.db.models.chat import Chat

    chat = Chat(title="Test Chat")
    db_session.add(chat)
    db_session.commit()
    db_session.refresh(chat)

    return chat


@pytest.fixture(scope="function")
def test_message(db_session, test_chat):
    """Fixture to create a test message.

    Args:
        db_session: Database session.
        test_chat: Test chat.

    Returns:
        Message instance.
    """
    from app.db.models.message import Message

    message = Message(chat_id=test_chat.id, text="Test Message")
    db_session.add(message)
    db_session.commit()
    db_session.refresh(message)

    return message


# Configure pytest
def pytest_configure(config):
    """Configure pytest.

    Args:
        config: Pytest configuration.
    """
    config.addinivalue_line(
        "markers", "slow: marks tests as slow (deselect with '-m \"not slow\"')"
    )
    config.addinivalue_line("markers", "integration: marks tests as integration tests")
    config.addinivalue_line("markers", "unit: marks tests as unit tests")


def pytest_collection_modifyitems(config, items):
    """Modify test items.

    Args:
        config: Pytest configuration.
        items: Test items.
    """
    for item in items:
        # Mark tests based on their location
        if "integration" in item.nodeid:
            item.add_marker(pytest.mark.integration)
        elif "unit" in item.nodeid:
            item.add_marker(pytest.mark.unit)
