"""
Chat API endpoints.
"""

from typing import List, Sequence

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import (get_db, get_message_limit,
                                  get_pagination_parameters,
                                  validate_chat_access)
from app.core.exceptions import NotFoundError, ValidationError
from app.db.models.chat import Chat
from app.db.models.message import Message
from app.schemas.chat import (ChatCreate, ChatResponse, ChatUpdate,
                              ChatWithMessages)
from app.schemas.message import MessageCreate, MessageResponse
from app.services.chat import ChatService
from app.services.message import MessageService

router = APIRouter()


@router.post(
    "/",
    response_model=ChatResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new chat",
    description="Create a new chat with the given title.",
)
def create_chat(
    chat: ChatCreate,
    db: Session = Depends(get_db),
) -> Chat:
    """Create a new chat.

    Args:
        chat: Chat creation data.
        db: Database session.

    Returns:
        Created chat.

    Raises:
        HTTPException: If validation fails.
    """
    try:
        chat_service = ChatService(db)
        return chat_service.create_chat(chat)
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=e.message,
        ) from e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create chat",
        ) from e


@router.get(
    "/",
    response_model=List[ChatResponse],
    summary="Get all chats",
    description="Get a list of all chats with pagination.",
)
def read_chats(
    pagination: dict = Depends(get_pagination_parameters),
    db: Session = Depends(get_db),
) -> Sequence[Chat]:
    """Get all chats.

    Args:
        pagination: Pagination parameters.
        db: Database session.

    Returns:
        List of chats.
    """
    chat_service = ChatService(db)
    return chat_service.get_chats(
        skip=pagination["skip"],
        limit=pagination["limit"],
    )


@router.get(
    "/{chat_id}",
    response_model=ChatWithMessages,
    summary="Get chat with messages",
    description="Get a chat by ID with its latest messages.",
)
def read_chat(
    chat_id: int,
    limit: int = Depends(get_message_limit),
    _: bool = Depends(validate_chat_access),
    db: Session = Depends(get_db),
) -> Chat | None:
    """Get a chat with its latest messages.

    Args:
        chat_id: Chat identifier.
        limit: Maximum number of messages to include.
        _: Chat access validation.
        db: Database session.

    Returns:
        Chat with messages.

    Raises:
        HTTPException: If chat is not found.
    """
    try:
        chat_service = ChatService(db)
        return chat_service.get_chat_with_messages(chat_id, limit)
    except NotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message,
        ) from e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get chat",
        ) from e


@router.put(
    "/{chat_id}",
    response_model=ChatResponse,
    summary="Update a chat",
    description="Update an existing chat.",
)
def update_chat(
    chat_id: int,
    chat: ChatUpdate,
    _: bool = Depends(validate_chat_access),
    db: Session = Depends(get_db),
) -> Chat | None:
    """Update a chat.

    Args:
        chat_id: Chat identifier.
        chat: Chat update data.
        _: Chat access validation.
        db: Database session.

    Returns:
        Updated chat.

    Raises:
        HTTPException: If chat is not found or validation fails.
    """
    try:
        chat_service = ChatService(db)
        return chat_service.update_chat(chat_id, chat)
    except NotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message,
        ) from e
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=e.message,
        ) from e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update chat",
        ) from e


@router.delete(
    "/{chat_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a chat",
    description="Delete a chat and all its messages.",
)
def delete_chat(
    chat_id: int,
    _: bool = Depends(validate_chat_access),
    db: Session = Depends(get_db),
) -> None:
    """Delete a chat.

    Args:
        chat_id: Chat identifier.
        _: Chat access validation.
        db: Database session.

    Raises:
        HTTPException: If chat is not found.
    """
    try:
        chat_service = ChatService(db)
        chat_service.delete_chat(chat_id)
    except NotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message,
        ) from e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete chat",
        ) from e


@router.post(
    "/{chat_id}/messages/",
    response_model=MessageResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Send a message",
    description="Send a message to a chat.",
)
def create_message(
    chat_id: int,
    message: MessageCreate,
    _: bool = Depends(validate_chat_access),
    db: Session = Depends(get_db),
) -> Message:
    """Send a message to a chat.

    Args:
        chat_id: Chat identifier.
        message: Message creation data.
        _: Chat access validation.
        db: Database session.

    Returns:
        Created message.

    Raises:
        HTTPException: If validation fails.
    """
    try:
        message_service = MessageService(db)
        return message_service.create_message(chat_id, message)
    except NotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=e.message,
        ) from e
    except ValidationError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=e.message,
        ) from e
    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to send message",
        ) from e


@router.get(
    "/{chat_id}/messages/",
    response_model=List[MessageResponse],
    summary="Get chat messages",
    description="Get messages from a chat with pagination.",
)
def read_messages(
    chat_id: int,
    pagination: dict = Depends(get_pagination_parameters),
    _: bool = Depends(validate_chat_access),
    db: Session = Depends(get_db),
) -> Sequence[Chat]:
    """Get messages from a chat.

    Args:
        chat_id: Chat identifier.
        pagination: Pagination parameters.
        _: Chat access validation.
        db: Database session.

    Returns:
        List of messages.
    """
    chat_service = ChatService(db)
    return chat_service.get_chat_messages(
        chat_id,
        skip=pagination["skip"],
        limit=pagination["limit"],
    )
