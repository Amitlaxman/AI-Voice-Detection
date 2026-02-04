from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["Voice Detection"])

@router.get("/health")
def health_check():
    return {"status": "ok"}
