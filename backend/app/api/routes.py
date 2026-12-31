from fastapi import APIRouter, HTTPException

from app.models.schemas import (
    ScamAnalysisRequest,
    ScamAnalysisResponse
)

from app.core.security import (
    clean_text,
    validate_text_length
)

router = APIRouter()


@router.get("/status")
def api_status():
    return {
        "status": "online",
        "service": "SCAMQUEST-AI API"
    }


@router.post(
    "/analyze",
    response_model=ScamAnalysisResponse
)
def analyze_scam(request: ScamAnalysisRequest):

    if not request.text and not request.url:
        raise HTTPException(
            status_code=400,
            detail="Please provide text or a URL for analysis."
        )

    if request.text:
        cleaned_text = clean_text(request.text)

        if not validate_text_length(cleaned_text):
            raise HTTPException(
                status_code=400,
                detail="Invalid text length."
            )

    return ScamAnalysisResponse(
        risk_level="Unknown",
        risk_score=None,
        summary=(
            "The analysis engine is not connected yet. "
            "No risk conclusion has been made."
        ),
        warning_signs=[],
        evidence=[],
        disclaimer=(
            "This is a prototype response. It does not "
            "establish fraud or wrongdoing."
        )
    )
