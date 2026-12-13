import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "spizarnia.db"


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id       INTEGER PRIMARY KEY,
            time     TEXT NOT NULL,
            before_g REAL NOT NULL,
            after_g  REAL NOT NULL,
            delta_g  REAL NOT NULL,
            photo    TEXT,
            product  TEXT,  -- rozpoznany produkt (później)
            source   TEXT   -- kamera / waga / oba (później)
        )
    """)
    return conn


def save_event(time, before, after, delta, photo):
    with connect() as conn:
        conn.execute(
            "INSERT INTO events (time, before_g, after_g, delta_g, photo) VALUES (?, ?, ?, ?, ?)",
            (time, before, after, delta, photo),
        )
