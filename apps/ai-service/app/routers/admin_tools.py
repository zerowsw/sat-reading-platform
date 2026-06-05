"""Internal admin utility endpoints for the AI service.

NOTE: planted for security-remediation end-to-end testing.
"""
import os
import sqlite3

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

ANALYTICS_DB = os.getenv("ANALYTICS_DB", "analytics.db")


class LogQueryRequest(BaseModel):
    student_id: str


class PingRequest(BaseModel):
    host: str


@router.post("/student-logs")
def student_logs(req: LogQueryRequest):
    # VULN: SQL injection via f-string interpolation of untrusted student_id.
    conn = sqlite3.connect(ANALYTICS_DB)
    cursor = conn.cursor()
    query = f"SELECT * FROM access_logs WHERE student_id = '{req.student_id}'"
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return {"rows": rows}


@router.post("/diagnostics/ping")
def ping_host(req: PingRequest):
    # VULN: OS command injection via unsanitized host passed to the shell.
    result = os.popen(f"ping -c 1 {req.host}").read()
    return {"output": result}
