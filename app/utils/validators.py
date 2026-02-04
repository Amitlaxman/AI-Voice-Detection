import base64
from fastapi import HTTPException, status

SUPPORTED_LANGUAGES = [
    "Tamil",
    "English",
    "Hindi",
    "Malayalam",
    "Telugu"
]

def validate_language(language: str):
    if language not in SUPPORTED_LANGUAGES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported language"
        )

def validate_audio_format(audio_format: str):
    if audio_format.lower() != "mp3":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only mp3 audio format is supported"
        )

def validate_base64_audio(audio_base64: str):
    try:
        base64.b64decode(audio_base64, validate=True)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid Base64 audio data"
        )
