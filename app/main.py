from pathlib import Path
import json
import sqlite3
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.analyzer import analyze_transcript

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "voiceguard.db"

app = FastAPI(title="VoiceGuard API", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transcript TEXT NOT NULL,
                risk_score INTEGER NOT NULL,
                risk_level TEXT NOT NULL,
                status TEXT NOT NULL,
                findings_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


initialize_database()


class TranscriptRequest(BaseModel):
    transcript: str = Field(min_length=1, max_length=20000)


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "VoiceGuard API"}


@app.post("/api/analyze")
def analyze(request: TranscriptRequest):
    transcript = request.transcript.strip()
    if not transcript:
        raise HTTPException(status_code=422, detail="Transcript cannot be empty.")

    result = analyze_transcript(transcript)
    created_at = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:
        cursor = connection.execute(
            """INSERT INTO analyses
            (transcript, risk_score, risk_level, status, findings_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?)""",
            (
                transcript,
                result["risk_score"],
                result["risk_level"],
                result["status"],
                json.dumps(result["findings"]),
                created_at,
            ),
        )
        analysis_id = cursor.lastrowid

    return {"id": analysis_id, "transcript": transcript, "created_at": created_at, **result}


@app.get("/api/history")
def history(limit: int = 20):
    limit = max(1, min(limit, 100))
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT id, transcript, risk_score, risk_level, status, findings_json, created_at "
            "FROM analyses ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()

    return [
        {
            "id": row["id"],
            "transcript_preview": row["transcript"][:140],
            "risk_score": row["risk_score"],
            "risk_level": row["risk_level"],
            "status": row["status"],
            "findings": json.loads(row["findings_json"]),
            "created_at": row["created_at"],
        }
        for row in rows
    ]


@app.get("/api/stats")
def stats():
    with get_connection() as connection:
        total = connection.execute("SELECT COUNT(*) FROM analyses").fetchone()[0]
        flagged = connection.execute(
            "SELECT COUNT(*) FROM analyses WHERE status = 'Flagged'"
        ).fetchone()[0]
        high = connection.execute(
            "SELECT COUNT(*) FROM analyses WHERE risk_level = 'High'"
        ).fetchone()[0]
    return {
        "total_calls": total,
        "safe_calls": total - flagged,
        "flagged_calls": flagged,
        "high_risk_calls": high,
    }
