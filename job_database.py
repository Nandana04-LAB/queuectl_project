import sqlite3
from datetime import datetime
from .settings import DB_NAME, MAX_RETRIES

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    # Directly use MAX_RETRIES in CREATE TABLE
    cur.execute(f"""
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        command TEXT NOT NULL,
        status TEXT DEFAULT 'pending',
        retries INTEGER DEFAULT 0,
        max_retries INTEGER DEFAULT {MAX_RETRIES},
        created_at TEXT,
        updated_at TEXT
    )
    """)
    conn.commit()
    conn.close()

def add_job(command):
    now = datetime.now().isoformat()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO jobs (command, status, created_at, updated_at) VALUES (?, 'pending', ?, ?)",
        (command, now, now)
    )
    conn.commit()
    conn.close()

def get_pending_job():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM jobs WHERE status='pending' ORDER BY id LIMIT 1")
    job = cur.fetchone()
    conn.close()
    return job

def update_job_status(job_id, status):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE jobs SET status=?, updated_at=? WHERE id=?",
        (status, datetime.now().isoformat(), job_id)
    )
    conn.commit()
    conn.close()

def increment_retry(job_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE jobs SET retries = retries + 1, updated_at=? WHERE id=?",
        (datetime.now().isoformat(), job_id)
    )
    conn.commit()
    conn.close()

def get_all_jobs():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM jobs ORDER BY id DESC")
    jobs = cur.fetchall()
    conn.close()
    return jobs
