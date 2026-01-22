"""
Database initialization module.
This module can be used to initialize the database with test data or run setup
tasks.
"""
import random

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models.chat import Chat
from app.db.models.message import Message

CHAT_TITLES = [
    "General Discussion",
    "Tech Support",
    "Random Talk",
    "Movies/TV",
    "Anime Lounge",
    "Music Chat",
    "Gaming Hub",
    "Programming",
    "Design/UI",
    "Off Topic",
    "Daily Thoughts",
    "Startup Ideas",
]

MESSAGE_SNIPPETS = [
    "Hey everyone!",
    "What do you think about this?",
    "That’s interesting 🤔",
    "I totally agree.",
    "Not sure about that.",
    "Can someone explain this?",
    "Just finished watching it.",
    "This made my day 😄",
    "Any recommendations?",
    "Let’s talk about it.",
    "I ran into an issue earlier.",
    "That solution worked for me.",
    "What’s your experience?",
    "Sounds good to me.",
    "I’ll check it out later.",
]


def init_db(db: Session) -> None:
    """
    Initialize the database with test data.
    """
    # Check if any chats exist
    existing_chat_count = db.execute(select(Chat).limit(1)).scalar_one_or_none()

    if existing_chat_count:
        print("Database already contains data. Dropping tables.")

    chats: list[Chat] = []

    # Create test chats
    for title in CHAT_TITLES[: random.randint(10, len(CHAT_TITLES))]:
        chat = Chat(title=title)
        db.add(chat)
        chats.append(chat)

    db.commit()

    # Refresh to get IDs
    for chat in chats:
        db.refresh(chat)

    messages: list[Message] = []

    for chat in chats:
        message_count = random.randint(10, 30)

        for i in range(message_count):
            text = (
                f"{random.choice(MESSAGE_SNIPPETS)} " f"(msg {i + 1} in {chat.title})"
            )

            messages.append(
                Message(
                    chat_id=chat.id,
                    text=text,
                )
            )

    db.add_all(messages)
    db.commit()

    print(
        f"Database initialized with "
        f"{len(chats)} chats and {len(messages)} messages."
    )
