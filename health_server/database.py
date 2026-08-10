
import sqlite3
import os


# ==========================================
# Use Government Database
# ==========================================

DB_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "database",
        "government.db"
    )
)


def get_connection():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn


def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    # ==========================================
    # Appointments
    # (لن يتم إنشاؤه إذا كان موجوداً)
    # ==========================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments (

        appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,

        civil_id TEXT NOT NULL,

        hospital TEXT NOT NULL,

        department TEXT NOT NULL,

        appointment_date TEXT,

        appointment_time TEXT,

        status TEXT

    )
    """)

    # ==========================================
    # Appointment Requests
    # ==========================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointment_requests (

        request_id INTEGER PRIMARY KEY AUTOINCREMENT,

        appointment_id INTEGER,

        civil_id TEXT,

        request_type TEXT,

        request_date TEXT,

        status TEXT,

        notes TEXT

    )
    """)

    # ==========================================
    # Notifications
    # ==========================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notifications (

        notification_id INTEGER PRIMARY KEY AUTOINCREMENT,

        civil_id TEXT,

        title TEXT,

        message TEXT,

        created_at TEXT,

        is_read INTEGER DEFAULT 0

    )
    """)

    conn.commit()
    conn.close()
