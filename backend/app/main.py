from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings

app = FastAPI(
    title="RecoverIQ API",
    description="AI-assisted recovery operations platform",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", tags=["health"])
def root():
    return {"service": "RecoverIQ API", "status": "running"}

@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}
