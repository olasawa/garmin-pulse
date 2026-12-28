from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI

ROOT_DIR = Path(__file__).resolve().parents[2]
load_dotenv(ROOT_DIR / ".env")

app = FastAPI(title="Garmin Pulse")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
