import os
import secrets


def _db_url() -> str:
    url = os.getenv("DATABASE_URL", "")
    for prefix in ("postgres://", "postgresql://"):
        if url.startswith(prefix):
            return "postgresql+psycopg://" + url[len(prefix):]
    return url or "sqlite:///./deutschweg.db"


DATABASE_URL = _db_url()
# A random key means sessions reset on restart: set SECRET_KEY in production.
SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_hex(32)
LLM_API_KEY = os.getenv("LLM_API_KEY", "")
LLM_BASE_URL = os.getenv("LLM_BASE_URL") or "https://api.groq.com/openai/v1"
LLM_MODEL = os.getenv("LLM_MODEL") or "openai/gpt-oss-20b"
DEEPL_API_KEY = os.getenv("DEEPL_API_KEY", "")
# Password reset e-mails (Brevo HTTP API: free hosts often block SMTP).
BREVO_API_KEY = os.getenv("BREVO_API_KEY", "")
MAIL_FROM = os.getenv("MAIL_FROM", "")
# Public address of the site, used in e-mail links. Never taken from request headers.
APP_URL = (os.getenv("APP_URL") or os.getenv("RENDER_EXTERNAL_URL") or "http://localhost:8000").rstrip("/")
# Local use only: print the reset link in the terminal when no e-mail service is set.
SHOW_RESET_LINK = os.getenv("SHOW_RESET_LINK", "") == "1"
CORS_ORIGINS = [o for o in os.getenv("CORS_ORIGINS", "http://localhost:4200").split(",") if o]
