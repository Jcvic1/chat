"""
Extra validation for text input.
"""

import bleach


def sanitize_input(text: str) -> str:
    """Sanitize user input to prevent XSS and other attacks.

    Args:
        text: Input text to sanitize.

    Returns:
        Sanitized text.
    """

    return bleach.clean(
        text,
        tags=[],
        attributes={},
        strip=True,
    )
