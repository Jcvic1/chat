"""
Base repository class with common database operations.
"""

from typing import Any, Generic, Optional, Sequence, Type, TypeVar

from sqlalchemy import delete, func, insert, select, update
from sqlalchemy.orm import Session

from app.db.base import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):
    """Base repository with common CRUD operations.

    Args:
        model: SQLAlchemy model class.
        db: Database session.
    """

    def __init__(self, model: Type[ModelType], db: Session) -> None:
        """Initialize repository.

        Args:
            model: SQLAlchemy model class.
            db: Database session.
        """
        self.model = model
        self.db = db

    def get(self, id: Any) -> Optional[ModelType]:
        """Get a record by ID.

        Args:
            id: Record identifier.

        Returns:
            Model instance or None if not found.
        """
        return self.db.execute(
            select(self.model).where(self.model.id == id)
        ).scalar_one_or_none()

    def get_multi(
        self, skip: int = 0, limit: int = 100, **filters
    ) -> Sequence[ModelType]:
        """Get multiple records with pagination.

        Args:
            skip: Number of records to skip.
            limit: Maximum number of records to return.
            **filters: Filter conditions.

        Returns:
            List of model instances.
        """
        query = select(self.model)

        # Apply filters
        for field, value in filters.items():
            if hasattr(self.model, field):
                query = query.where(getattr(self.model, field) == value)

        return self.db.execute(query.offset(skip).limit(limit)).scalars().all()

    def create(self, **data) -> ModelType:
        """Create a new record.

        Args:
            **data: Model data.

        Returns:
            Created model instance.
        """

        stmt = insert(self.model).values(**data).returning(self.model)
        result = self.db.execute(stmt).scalar_one()
        self.db.commit()
        return result

    def update(self, id: Any, **data) -> Optional[ModelType]:
        """Update a record.

        Args:
            id: Record identifier.
            **data: Data to update.

        Returns:
            Updated model instance or None if not found.
        """
        stmt = (
            update(self.model)
            .where(self.model.id == id)
            .values(**data)
            .returning(self.model)
        )
        result = self.db.execute(stmt).scalar_one_or_none()
        self.db.commit()
        return result

    def delete(self, id: Any) -> bool:
        """Delete a record.

        Args:
            id: Record identifier.

        Returns:
            True if deleted, False if not found.
        """
        stmt = delete(self.model).where(self.model.id == id)
        result = self.db.execute(stmt)
        self.db.commit()
        return result.rowcount > 0

    def count(self, **filters) -> int:
        """Count records matching filters.

        Args:
            **filters: Filter conditions.

        Returns:
            Count of records.
        """
        query = select(func.count()).select_from(  # pylint: disable=not-callable
            self.model
        )

        # Apply filters
        for field, value in filters.items():
            if hasattr(self.model, field):
                query = query.where(getattr(self.model, field) == value)

        return self.db.execute(query).scalar() or 0
