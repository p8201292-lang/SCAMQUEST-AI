from fastapi import APIRouter, HTTPException

from app.models.schemas import (
    ScamAnalysisRequest,
    ScamAnalysisResponse
)

from app.core.security import (
    clean_text,
    validate_text_length
)

from app.services.text_analysis import detect_warning_signs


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

    warning_signs = []

    if request.text:
        cleaned_text = clean_text(request.text)

        if not validate_text_length(cleaned_text):
            raise HTTPException(
                status_code=400,
                detail="Invalid text length."
            )

        warning_signs = detect_warning_signs(cleaned_text)

    if warning_signs:
        summary = (
            "Potential financial warning signs were identified. "
            "Further evidence and verification are required."
        )
    elif request.text:
        summary = (
            "No predefined warning patterns were detected. "
            "This does not guarantee that the content is safe."
        )
    else:
        summary = (
            "URL received. URL analysis is not implemented yet."
        )

    return ScamAnalysisResponse(
        risk_level="Unknown",
        risk_score=None,
        summary=summary,
        warning_signs=warning_signs,
        evidence=[],
        disclaimer=(
            "Keyword screening is preliminary and does not "
            "establish fraud or wrongdoing."
        )
    )
