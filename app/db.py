import sqlite3
from pathlib import Path
import time
import uuid

DB_PATH = Path(__file__).parent / "stats.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS results(
        id TEXT PRIMARY KEY,
        task_id TEXT,
        type TEXT,
        task_text TEXT,
        correct_answer TEXT,
        user_answer TEXT,
        correct INTEGER,
        points INTEGER,
        timestamp INTEGER
    )""")
    conn.commit()
    conn.close()

init_db()

def save_result(task_id, ttype, text, correct_ans, user_ans, correct, points):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    rid = str(uuid.uuid4())
    cur.execute(
        "INSERT INTO results VALUES (?,?,?,?,?,?,?,?,?)",
        (rid, task_id, ttype, text, correct_ans, user_ans, int(correct), points, int(time.time()))
    )
    conn.commit()
    conn.close()


def get_all_results(limit: int = 10):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        SELECT task_id, type, task_text, correct_answer, user_answer, correct, points, timestamp
        FROM results
        ORDER BY timestamp DESC
        LIMIT ?
    """, (limit,))
    rows = cur.fetchall()
    conn.close()
    return rows
