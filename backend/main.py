"""
StadiumIQ — FIFA World Cup 2026 AI Stadium Assistant
FastAPI application entry point.
"""
from __future__ import annotations
import logging
import os
from contextlib import asynccontextmanager
from typing import AsyncGenerator
from dotenv import load_dotenv
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s")
logger = logging.getLogger("stadiumiq")

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    logger.info("StadiumIQ backend starting — FIFA World Cup 2026")
    yield
    logger.info("StadiumIQ backend shutting down")

app = FastAPI(title="StadiumIQ API", description="AI-powered FIFA World Cup 2026 stadium assistant", version="1.0.0", lifespan=lifespan)

frontend_url = os.environ.get("FRONTEND_URL", "http://localhost:5173")
extra_origins = [
    origin.strip()
    for origin in os.environ.get("ALLOWED_ORIGINS", "").split(",")
    if origin.strip()
]
allowed_origins = sorted({
    "http://localhost:5173",
    "http://localhost:3000",
    "http://127.0.0.1:5173",
    frontend_url,
    *extra_origins,
})
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_origin_regex=r"^https:\/\/[a-zA-Z0-9-]+\.vercel\.app$",
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

from routes.chat import router as chat_router
from routes.crowd import router as crowd_router
from routes.transport import router as transport_router
from routes.volunteer import router as volunteer_router
from routes.incident import router as incident_router

app.include_router(chat_router)
app.include_router(crowd_router)
app.include_router(transport_router)
app.include_router(volunteer_router)
app.include_router(incident_router)

@app.get("/", tags=["Health"])
async def health_check() -> dict:
    return {"status": "healthy", "service": "StadiumIQ API", "version": "1.0.0", "event": "FIFA World Cup 2026"}

@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError) -> JSONResponse:
    logger.warning("ValueError at %s: %s", request.url.path, exc)
    return JSONResponse(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, content={"detail": str(exc)})

@app.exception_handler(Exception)
async def generic_error_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.error("Unhandled error at %s: %s", request.url.path, exc, exc_info=True)
    return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, content={"detail": "Internal server error."})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=int(os.environ.get("PORT", "8000")), reload=True)
