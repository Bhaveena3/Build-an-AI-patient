import sqlite3
from datetime import datetime

DB_NAME = "patient_avatar.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def add_column_if_missing(cur, table, column, datatype):
    cur.execute(f"PRAGMA table_info({table})")
    existing_columns = [row[1] for row in cur.fetchall()]

    if column not in existing_columns:
        cur.execute(f"ALTER TABLE {table} ADD COLUMN {column} {datatype}")


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS video_observations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT,
            video_path TEXT,
            segment_start TEXT,
            segment_end TEXT,
            transcript_text TEXT,
            facial_response TEXT,
            body_language TEXT,
            frame_path TEXT,
            created_at TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS chatbot_interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            patient_response TEXT,
            facial_response TEXT,
            body_language TEXT,
            created_at TEXT
        )
    """)

    add_column_if_missing(cur, "video_observations", "source", "TEXT")
    add_column_if_missing(cur, "video_observations", "video_path", "TEXT")
    add_column_if_missing(cur, "video_observations", "segment_start", "TEXT")
    add_column_if_missing(cur, "video_observations", "segment_end", "TEXT")
    add_column_if_missing(cur, "video_observations", "transcript_text", "TEXT")
    add_column_if_missing(cur, "video_observations", "facial_response", "TEXT")
    add_column_if_missing(cur, "video_observations", "body_language", "TEXT")
    add_column_if_missing(cur, "video_observations", "frame_path", "TEXT")
    add_column_if_missing(cur, "video_observations", "created_at", "TEXT")

    conn.commit()
    conn.close()


def save_video_observation(
    source,
    video_path,
    segment_start,
    segment_end,
    transcript_text,
    facial_response,
    body_language,
    frame_path
):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO video_observations (
            source, video_path, segment_start, segment_end,
            transcript_text, facial_response, body_language,
            frame_path, created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        source,
        video_path,
        segment_start,
        segment_end,
        transcript_text,
        facial_response,
        body_language,
        frame_path,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def save_chatbot_interaction(question, patient_response, facial_response, body_language):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO chatbot_interactions (
            question, patient_response, facial_response, body_language, created_at
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        question,
        patient_response,
        facial_response,
        body_language,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_recent_video_context(limit=10):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT transcript_text, facial_response, body_language
        FROM video_observations
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    rows = cur.fetchall()
    conn.close()

    context = []

    for transcript, face, body in rows:
        context.append(
            f"Transcript: {transcript or 'No transcript'} | "
            f"Facial: {face or 'Not observed'} | "
            f"Body: {body or 'Not observed'}"
        )

    return "\n".join(context)


def get_all_video_observations():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT source, segment_start, segment_end, transcript_text,
               facial_response, body_language, frame_path, created_at
        FROM video_observations
        ORDER BY id DESC
    """)

    rows = cur.fetchall()
    conn.close()
    return rows


def get_all_chatbot_interactions():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT question, patient_response, facial_response,
               body_language, created_at
        FROM chatbot_interactions
        ORDER BY id DESC
    """)

    rows = cur.fetchall()
    conn.close()
    return rows