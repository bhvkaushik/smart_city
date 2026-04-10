import sqlite3

DB_NAME = "incidents.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    # Fresh correct schema
    c.execute("""
    CREATE TABLE IF NOT EXISTS incidents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT,
        severity TEXT,
        lat REAL,
        lon REAL,
        time TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_incident(type, severity, lat, lon, time):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    INSERT INTO incidents (type, severity, lat, lon, time)
    VALUES (?, ?, ?, ?, ?)
    """, (type, severity, lat, lon, time))

    conn.commit()
    conn.close()