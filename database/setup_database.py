
import sqlite3

conn = sqlite3.connect("database/government.db")

cursor = conn.cursor()

# ===========================
# Citizens
# ===========================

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

# ===========================
# Appointments
# ===========================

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

# ===========================
# Appointment Requests
# ===========================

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

# ===========================
# Notifications
# ===========================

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

# ===========================
# Businesses
# ===========================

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

# ===========================
# Work Permits
# ===========================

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

# ==================================
# Properties
# ==================================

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

# ==================================
# Vehicles
# ==================================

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

# ==================================
# Traffic Fines
# ==================================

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

# ==================================
# Internet Services
# ==================================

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

# ==================================
# Network Coverage
# ==================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS network_coverage (
    coverage_id INTEGER PRIMARY KEY AUTOINCREMENT,
    wilayat TEXT,
    provider TEXT,
    technology TEXT,
    status TEXT
)
""")

conn.commit()
conn.close()

print("Government database created successfully.")
