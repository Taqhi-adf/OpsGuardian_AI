"""Small SQLite repository. Replace with PostgreSQL for a multi-instance deployment."""
import sqlite3
from pathlib import Path
from app.core.config import DATABASE_PATH

def connect():
    Path(DATABASE_PATH).parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DATABASE_PATH, check_same_thread=False)
    con.row_factory = sqlite3.Row
    return con

def initialize():
    with connect() as con:
        con.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            severity TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'ANALYZED',
            analysis TEXT,
            recommendation TEXT,
            evidence TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")
        con.execute("""
        CREATE TABLE IF NOT EXISTS knowledge_chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            content TEXT NOT NULL
        )""")
        con.execute("""
        CREATE TABLE IF NOT EXISTS audit_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            incident_id INTEGER,
            event TEXT NOT NULL,
            actor TEXT NOT NULL,
            details TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")

def save_incident(title, description, severity, analysis, recommendation, evidence):
    with connect() as con:
        cur = con.execute(
            """INSERT INTO incidents(title,description,severity,analysis,recommendation,evidence)
               VALUES(?,?,?,?,?,?)""",
            (title, description, severity, analysis, recommendation, evidence))
        incident_id = cur.lastrowid
        con.execute("INSERT INTO audit_events(incident_id,event,actor,details) VALUES(?,?,?,?)",
                    (incident_id, "INCIDENT_ANALYZED", "system", "AI analysis completed"))
        return incident_id

def list_incidents():
    with connect() as con:
        return [dict(r) for r in con.execute("SELECT * FROM incidents ORDER BY id DESC").fetchall()]

def get_incident(incident_id):
    with connect() as con:
        row = con.execute("SELECT * FROM incidents WHERE id=?", (incident_id,)).fetchone()
        return dict(row) if row else None

def set_status(incident_id, status, actor="operator"):
    with connect() as con:
        cur = con.execute("UPDATE incidents SET status=? WHERE id=?", (status, incident_id))
        if cur.rowcount:
            con.execute("INSERT INTO audit_events(incident_id,event,actor,details) VALUES(?,?,?,?)",
                        (incident_id, status, actor, "Status changed by authorized operator"))
        return cur.rowcount > 0

def replace_knowledge(chunks):
    with connect() as con:
        con.execute("DELETE FROM knowledge_chunks")
        con.executemany("INSERT INTO knowledge_chunks(source,content) VALUES(?,?)", chunks)

def get_knowledge():
    with connect() as con:
        return [dict(r) for r in con.execute("SELECT * FROM knowledge_chunks").fetchall()]

def audit_for(incident_id):
    with connect() as con:
        return [dict(r) for r in con.execute(
            "SELECT * FROM audit_events WHERE incident_id=? ORDER BY id", (incident_id,)).fetchall()]
