from pydantic import BaseModel, Field
from typing import Optional, Literal


class ScamAnalysisRequest(BaseModel):
    text: Optional[str] = Field(
        default=None,
        max_length=10000
    )

    url: Optional[str] = Field(
        default=None,
        max_length=2048
    )

    language: Literal["English", "Hindi", "Punjabi"] = "English"


class EvidenceItem(BaseModel):
    title: str
    source: str
    url: Optional[str] = None
    publication_date: Optional[str] = None

    verification_status: Literal[
        "Verified",
        "Unverified",
        "Contradictory",
        "Insufficient Evidence"
    ] = "Unverified"


class RiskExplanation(BaseModel):
    warning_sign: str
    explanation: str
    status: str


class ScamAnalysisResponse(BaseModel):
    risk_level: Literal[
        "Low",
        "Medium",
        "High",
        "Unknown"
    ]

    risk_score: Optional[int] = Field(
        default=None,
        ge=0,
        le=100
    )

    summary: str

    warning_signs: list[str] = Field(
        default_factory=list
    )

    explanations: list[RiskExplanation] = Field(
        default_factory=list
    )

    evidence: list[EvidenceItem] = Field(
        default_factory=list
    )

    disclaimer: str = (
        "This AI analysis is informational and does not "
        "establish fraud or wrongdoing."
    )
