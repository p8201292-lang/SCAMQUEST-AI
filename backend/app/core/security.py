import re


def clean_text(value: str) -> str:
    """Remove unwanted control characters from submitted text."""
    if not isinstance(value, str):
        raise ValueError("Input must be text.")

    cleaned = "".join(
        character
        for character in value
        if character in "\n\t" or ord(character) >= 32
    )

    return cleaned.strip()


def validate_text_length(value: str, max_length: int = 10000) -> bool:
    """Check whether submitted text is within the allowed length."""
    if not isinstance(value, str):
        return False

    return 0 < len(value.strip()) <= max_length


def validate_url_format(value: str) -> bool:
    """Check basic URL format without opening or visiting the URL."""
    if not isinstance(value, str):
        return False

    pattern = r"^https?://[^\s/$.?#].[^\s]*$"

    return bool(re.match(pattern, value.strip(), re.IGNORECASE))
