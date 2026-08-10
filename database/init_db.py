"""
Shared SQLite initialization for database/government.db.

Used on Streamlit startup and by setup_database.py / populate_database.py.
"""

import sqlite3
from pathlib import Path

DB_DIR = Path(__file__).resolve().parent
DB_PATH = DB_DIR / "government.db"


def get_db_path() -> str:
    return str(DB_PATH)


def _connect() -> sqlite3.Connection:
    DB_DIR.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(get_db_path())


def create_tables(conn: sqlite3.Connection | None = None) -> None:
    own_conn = conn is None
    if own_conn:
        conn = _connect()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS citizens (
        civil_id TEXT PRIMARY KEY,
        full_name TEXT NOT NULL,
        birth_date TEXT,
        phone TEXT,
        email TEXT,
        governorate TEXT,
        wilayat TEXT,
        nationality TEXT,
        marital_status TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments (
        appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        civil_id TEXT NOT NULL,
        hospital TEXT NOT NULL,
        department TEXT,
        appointment_date TEXT,
        appointment_time TEXT,
        status TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (civil_id)
        REFERENCES citizens(civil_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointment_requests (
        request_id INTEGER PRIMARY KEY AUTOINCREMENT,
        appointment_id INTEGER,
        civil_id TEXT,
        request_type TEXT,
        request_date TEXT,
        status TEXT,
        notes TEXT,
        FOREIGN KEY (appointment_id)
        REFERENCES appointments(appointment_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notifications (
        notification_id INTEGER PRIMARY KEY AUTOINCREMENT,
        civil_id TEXT,
        title TEXT,
        message TEXT,
        created_at TEXT,
        is_read INTEGER DEFAULT 0,
        FOREIGN KEY (civil_id)
        REFERENCES citizens(civil_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS businesses (
        business_id INTEGER PRIMARY KEY AUTOINCREMENT,
        civil_id TEXT NOT NULL,
        business_name TEXT NOT NULL,
        business_type TEXT NOT NULL,
        governorate TEXT,
        registration_date TEXT,
        expiry_date TEXT,
        status TEXT,
        FOREIGN KEY (civil_id)
        REFERENCES citizens(civil_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS work_permits (
        permit_id INTEGER PRIMARY KEY AUTOINCREMENT,
        civil_id TEXT NOT NULL,
        employer TEXT NOT NULL,
        job_title TEXT NOT NULL,
        permit_number TEXT NOT NULL,
        issue_date TEXT,
        expiry_date TEXT,
        status TEXT,
        FOREIGN KEY (civil_id)
        REFERENCES citizens(civil_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS properties (
        property_id INTEGER PRIMARY KEY AUTOINCREMENT,
        civil_id TEXT NOT NULL,
        property_type TEXT,
        wilayat TEXT,
        area REAL,
        deed_number TEXT,
        status TEXT,
        FOREIGN KEY (civil_id)
        REFERENCES citizens(civil_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vehicles (
        vehicle_id INTEGER PRIMARY KEY AUTOINCREMENT,
        civil_id TEXT NOT NULL,
        plate_number TEXT,
        make TEXT,
        model TEXT,
        year INTEGER,
        registration_expiry TEXT,
        status TEXT,
        FOREIGN KEY (civil_id)
        REFERENCES citizens(civil_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS traffic_fines (
        fine_id INTEGER PRIMARY KEY AUTOINCREMENT,
        civil_id TEXT NOT NULL,
        vehicle_id INTEGER,
        violation TEXT,
        amount REAL,
        status TEXT,
        issue_date TEXT,
        FOREIGN KEY (civil_id)
        REFERENCES citizens(civil_id),
        FOREIGN KEY (vehicle_id)
        REFERENCES vehicles(vehicle_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS internet_services (
        service_id INTEGER PRIMARY KEY AUTOINCREMENT,
        civil_id TEXT NOT NULL,
        provider TEXT,
        package_name TEXT,
        speed TEXT,
        status TEXT,
        FOREIGN KEY(civil_id)
        REFERENCES citizens(civil_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS network_coverage (
        coverage_id INTEGER PRIMARY KEY AUTOINCREMENT,
        wilayat TEXT,
        provider TEXT,
        technology TEXT,
        status TEXT
    )
    """)

    if own_conn:
        conn.commit()
        conn.close()


def seed_sample_data(conn: sqlite3.Connection | None = None, *, force: bool = False) -> bool:
    """
    Insert demo records. Skips seeding when citizens already exist unless force=True.
    Returns True when seed data was inserted.
    """
    own_conn = conn is None
    if own_conn:
        conn = _connect()

    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM citizens")
    if cursor.fetchone()[0] > 0 and not force:
        if own_conn:
            conn.close()
        return False

    citizens = [
        (
            "12345678",
            "Mohammed Al-Mammari",
            "1998-04-15",
            "91234567",
            "mohammed@example.com",
            "Muscat",
            "Muscat",
            "Omani",
            "Single",
        ),
        (
            "87654321",
            "Ahmed Al-Harthy",
            "1994-09-20",
            "92345678",
            "ahmed@example.com",
            "Dhofar",
            "Salalah",
            "Omani",
            "Married",
        ),
        (
            "11223344",
            "Fatma Al-Rashidi",
            "1996-11-10",
            "93456789",
            "fatma@example.com",
            "Al Batinah",
            "Sohar",
            "Omani",
            "Single",
        ),
        (
            "55667788",
            "Ali Al-Hinai",
            "1989-06-05",
            "94567890",
            "ali@example.com",
            "Muscat",
            "Seeb",
            "Omani",
            "Married",
        ),
        (
            "99887766",
            "Sara Al-Balushi",
            "2000-01-12",
            "95678901",
            "sara@example.com",
            "Musandam",
            "Khasab",
            "Omani",
            "Single",
        ),
    ]

    vehicles = [
        ("12345678", "12345", "Toyota", "Land Cruiser", 2023, "2027-01-01", "Active"),
        ("12345678", "67890", "Nissan", "Patrol", 2021, "2026-12-01", "Active"),
        ("87654321", "55555", "Hyundai", "Elantra", 2022, "2027-03-01", "Active"),
    ]

    traffic_fines = [
        ("12345678", 1, "Speeding", 35, "Unpaid", "2026-07-10"),
        ("12345678", 2, "Parking", 15, "Paid", "2026-06-20"),
        ("87654321", 3, "Seat Belt", 20, "Unpaid", "2026-05-18"),
    ]

    work_permits = [
        (
            "12345678",
            "PDO",
            "Electrical Engineer",
            "WP-100001",
            "2026-01-01",
            "2027-01-01",
            "Active",
        ),
        (
            "12345678",
            "OQ",
            "Data Analyst",
            "WP-100002",
            "2026-05-01",
            "2027-05-01",
            "Expired",
        ),
    ]

    properties = [
        ("12345678", "Residential Land", "Muscat", 650, "TD-10001", "Owned"),
        ("12345678", "Villa", "Seeb", 820, "TD-10002", "Owned"),
        ("87654321", "Commercial Land", "Salalah", 1200, "TD-20001", "Owned"),
    ]

    internet_services = [
        ("12345678", "Omantel", "Fiber 100 Mbps", "100 Mbps", "Active"),
        ("87654321", "Ooredoo", "Home Broadband", "50 Mbps", "Active"),
    ]

    network_coverage = [
        ("Muscat", "Omantel", "5G", "Available"),
        ("Muscat", "Ooredoo", "5G", "Available"),
        ("Salalah", "Omantel", "4G", "Available"),
        ("Sohar", "Vodafone", "5G", "Available"),
    ]

    cursor.executemany(
        """
        INSERT OR REPLACE INTO citizens
        VALUES (?,?,?,?,?,?,?,?,?)
        """,
        citizens,
    )

    cursor.executemany(
        """
        INSERT INTO vehicles(
            civil_id,
            plate_number,
            make,
            model,
            year,
            registration_expiry,
            status
        )
        VALUES (?,?,?,?,?,?,?)
        """,
        vehicles,
    )

    cursor.executemany(
        """
        INSERT INTO traffic_fines(
            civil_id,
            vehicle_id,
            violation,
            amount,
            status,
            issue_date
        )
        VALUES (?,?,?,?,?,?)
        """,
        traffic_fines,
    )

    cursor.executemany(
        """
        INSERT INTO work_permits(
            civil_id,
            employer,
            job_title,
            permit_number,
            issue_date,
            expiry_date,
            status
        )
        VALUES(?,?,?,?,?,?,?)
        """,
        work_permits,
    )

    cursor.executemany(
        """
        INSERT INTO properties(
            civil_id,
            property_type,
            wilayat,
            area,
            deed_number,
            status
        )
        VALUES(?,?,?,?,?,?)
        """,
        properties,
    )

    cursor.executemany(
        """
        INSERT INTO internet_services(
            civil_id,
            provider,
            package_name,
            speed,
            status
        )
        VALUES(?,?,?,?,?)
        """,
        internet_services,
    )

    cursor.executemany(
        """
        INSERT INTO network_coverage(
            wilayat,
            provider,
            technology,
            status
        )
        VALUES(?,?,?,?)
        """,
        network_coverage,
    )

    if own_conn:
        conn.commit()
        conn.close()

    return True


def ensure_database() -> None:
    """Create tables and seed demo data when the database file or citizens table is empty."""
    conn = _connect()
    try:
        create_tables(conn)
        seed_sample_data(conn)
        conn.commit()
    finally:
        conn.close()
