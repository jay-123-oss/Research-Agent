from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from pathlib import Path

from api.chat import router as chat_router


# -----------------------------
# Paths
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent

STATIC_DIR = BASE_DIR / "frontend" / "static"
TEMPLATE_DIR = BASE_DIR / "frontend" / "templates"


# -----------------------------
# App
# -----------------------------

app = FastAPI(
    title="AI Newspaper Agent",
    version="1.0.0",
    description="AI-powered Newspaper Generator using LangGraph + Mistral + Tavily"
)


# -----------------------------
# CORS
# -----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Static Files
# -----------------------------

if STATIC_DIR.exists():

    app.mount(
        "/static",
        StaticFiles(directory=STATIC_DIR),
        name="static"
    )


# -----------------------------
# Templates
# -----------------------------

templates = Jinja2Templates(
    directory=TEMPLATE_DIR
)


# -----------------------------
# Frontend Route
# -----------------------------

@app.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request
        }
    )


# -----------------------------
# API Router
# -----------------------------

app.include_router(
    chat_router,
    prefix="/api",
    tags=["Chat"]
)


# -----------------------------
# Health Check
# -----------------------------

@app.get("/health")
async def health():

    return {
        "status": "healthy",
        "service": "AI Newspaper Agent"
    }
# -----------------------------
# Run Application
# -----------------------------

if __name__ == "__main__":

    import os
    import uvicorn

    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    reload = os.getenv("RELOAD", "false").lower() in ("true", "1")

    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=reload
    )