from fastapi import FastAPI
from app.routes.voice_detection import router as voice_router

app = FastAPI(title="AI Voice Detection API")

app.include_router(voice_router)
