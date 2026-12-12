"""
PSAdvisor Configuration
Loads env variables and defines model/app constants.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ── Core Secrets ───────────────────────────────────────────────────────────────
GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
SUPABASE_URL: str = os.getenv("SUPABASE_URL", "")
SUPABASE_SERVICE_ROLE_KEY: str = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")
FRONTEND_URL: str = os.getenv("FRONTEND_URL", "http://localhost:5173")

# ── Available Gemini Models ────────────────────────────────────────────────────
AVAILABLE_MODELS: dict = {
    "gemini-3.5-flash-lite": {
        "display_name": "Gemini 3.5 Flash Lite",
        "description": "Fast, cost-efficient model for PSAdvisor analysis",
    },
}

DEFAULT_MODEL: str = "gemini-3.5-flash-lite"

# ── App Constants ──────────────────────────────────────────────────────────────
MAX_FILE_SIZE_BYTES: int = 10 * 1024 * 1024  # 10 MB
ALLOWED_MIME_TYPES: list[str] = [
    "application/pdf",
    "image/png",
    "image/jpeg",
    "image/webp",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
]
