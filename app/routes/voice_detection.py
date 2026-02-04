from fastapi import APIRouter, Depends
from app.auth import verify_api_key
from app.schemas import VoiceDetectionRequest
from app.utils.validators import (
    validate_language,
    validate_audio_format,
    validate_base64_audio
)

router = APIRouter(
    prefix="/api",
    tags=["Voice Detection"],
    dependencies=[Depends(verify_api_key)]
)

@router.post("/voice-detection")
def voice_detection(request: VoiceDetectionRequest):

    validate_language(request.language)
    validate_audio_format(request.audioFormat)
    validate_base64_audio(request.audioBase64)

    return {
        "status": "success",
        "message": "Input validation passed"
    }
