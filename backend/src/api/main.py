from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.config.settings import get_settings
from src.api.v1.endpoints.meetings import router as meetings_router


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Smart Meeting AI - Audio Intelligence API",
    version="0.1.0",
    debug=settings.debug,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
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