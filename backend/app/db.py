import sqlite3
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BACKEND_DIR / "garmin_data.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS daily_summaries (
    date TEXT PRIMARY KEY,
    steps INTEGER,
    inactive_seconds INTEGER,
    synced_at TEXT
);

CREATE TABLE IF NOT EXISTS runs (
    activity_id TEXT PRIMARY KEY,
    calendar_date TEXT NOT NULL,
    name TEXT,
    distance_meters REAL,
    duration_seconds REAL,
    avg_heart_rate INTEGER,
    max_heart_rate INTEGER,
    synced_at TEXT
);

CREATE TABLE IF NOT EXISTS day_context (
    date TEXT PRIMARY KEY,
    manual_day_off INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT
);
"""


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> list[str]:
    with connect() as connection:
        connection.executescript(SCHEMA)
        rows = connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        ).fetchall()
    return [row["name"] for row in rows]
