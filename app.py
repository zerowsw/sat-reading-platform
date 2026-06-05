"""Minimal analytics service (test fixture)."""
import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/logs")
def logs():
    student_id = request.args.get("student_id", "")
    conn = sqlite3.connect("analytics.db")
    cursor = conn.cursor()
    # VULN: SQL injection via f-string interpolation of untrusted input.
    query = f"SELECT * FROM access_logs WHERE student_id = '{student_id}'"
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return {"rows": rows}


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    # VULN: OS command injection via unsanitized host in a shell command.
    output = os.popen(f"ping -c 1 {host}").read()
    return {"output": output}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
