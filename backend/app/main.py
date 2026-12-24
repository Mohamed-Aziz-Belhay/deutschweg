from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from .config import CORS_ORIGINS
from .db import Base, engine
from .routers import account, cards, learning, tools


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="DeutschWeg API", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=CORS_ORIGINS, allow_methods=["*"], allow_headers=["*"])
for router in (account.router, learning.router, cards.router, tools.router):
    app.include_router(router, prefix="/api")

STATIC = (Path(__file__).parent.parent / "static").resolve()


@app.get("/{path:path}", include_in_schema=False)
def spa(path: str):
    """Serves the built Angular app (production)."""
    if path.startswith("api/") or not STATIC.exists():
        raise HTTPException(404)
    file = (STATIC / path).resolve()
    if path and file.is_relative_to(STATIC) and file.is_file():
        return FileResponse(file)
    return FileResponse(STATIC / "index.html")
