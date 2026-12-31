from datetime import datetime, timezone
from typing import Optional


VALID_STATUSES = {
    "Verified",
    "Unverified",
    "Contradictory",
    "Insufficient Evidence"
}


def create_evidence_record(
    title: str,
    source: str,
    url: Optional[str] = None,
    publication_date: Optional[str] = None,
    verification_status: str = "Unverified"
) -> dict:
    """
    Create a structured evidence record.

    Records are unverified by default.
    A source must not be labelled verified without
    an actual verification process.
    """

    if not title.strip():
        raise ValueError("Evidence title cannot be empty.")

    if not source.strip():
        raise ValueError("Evidence source cannot be empty.")

    if verification_status not in VALID_STATUSES:
        raise ValueError("Invalid verification status.")

    return {
        "title": title.strip(),
        "source": source.strip(),
        "url": url,
        "publication_date": publication_date,
        "retrieval_date": datetime.now(
            timezone.utc
        ).isoformat(),
        "verification_status": verification_status
    }


def organise_evidence(records: list[dict]) -> list[dict]:
    """Return evidence records in a consistent structure."""

    return [
        record
        for record in records
        if isinstance(record, dict)
    ]
