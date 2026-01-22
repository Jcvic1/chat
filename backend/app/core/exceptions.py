"""
Custom exceptions for the application.
"""

from typing import Any, Dict, Optional

from fastapi import status


class AppException(Exception):
    """Base application exception."""

    def __init__(
        self,
        message: str,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Initialize exception.

        Args:
            message: Error message.
            status_code: HTTP status code.
            details: Additional error details.
        """
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class NotFoundError(AppException):
    """Resource not found exception."""

    def __init__(
        self, resource: str, resource_id: Any, details: Optional[Dict[str, Any]] = None
    ) -> None:
        """Initialize not found error.

        Args:
            resource: Resource type (e.g., "chat", "message").
            resource_id: Resource identifier.
            details: Additional error details.
        """
        message = f"{resource.capitalize()} with id {resource_id} not found"
        super().__init__(
            message=message, status_code=status.HTTP_404_NOT_FOUND, details=details
        )


class ValidationError(AppException):
    """Validation error exception."""

    def __init__(
        self,
        message: str,
        field: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Initialize validation error.

        Args:
            message: Error message.
            field: Field that failed validation.
            details: Additional error details.
        """
        error_details = details or {}
        if field:
            error_details["field"] = field

        super().__init__(
            message=message,
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            details=error_details,
        )


class DatabaseError(AppException):
    """Database operation error."""

    def __init__(
        self, message: str, operation: str, details: Optional[Dict[str, Any]] = None
    ) -> None:
        """Initialize database error.

        Args:
            message: Error message.
            operation: Database operation that failed.
            details: Additional error details.
        """
        error_details = details or {}
        error_details["operation"] = operation

        super().__init__(
            message=message,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            details=error_details,
        )


class ServiceError(AppException):
    """Service layer error."""

    def __init__(
        self, message: str, service: str, details: Optional[Dict[str, Any]] = None
    ) -> None:
        """Initialize service error.

        Args:
            message: Error message.
            service: Service name.
            details: Additional error details.
        """
        error_details = details or {}
        error_details["service"] = service

        super().__init__(
            message=message,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            details=error_details,
        )
