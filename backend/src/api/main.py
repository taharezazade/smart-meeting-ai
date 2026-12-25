from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.config.settings import get_settings
from src.api.v1.endpoints.meetings import router as meetings_router
from src.services.meeting_service import meeting_service


settings = get_settings()

@asynccontextmanager
async def lifespan(_: FastAPI):
    # BackgroundTasks are process-local. Surface interrupted work after a restart
    # instead of leaving meetings stuck forever in queued/processing states.
    meeting_service.recover_interrupted_jobs()
    yield


app = FastAPI(
    title=settings.app_name,
    description="Smart Meeting AI - Audio Intelligence API",
    version="0.3.0",
    debug=settings.debug,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_origin_regex=r"^(https?://(localhost|127\.0\.0\.1)(:\d+)?|tauri://localhost|https://localhost)$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "ok",
        "service": settings.app_name,
    }


app.include_router(
    meetings_router,
    prefix=settings.api_v1_prefix,
)