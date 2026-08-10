import sqlite3

conn = sqlite3.connect("database/government.db")
cursor = conn.cursor()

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
        "Single"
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
        "Married"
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
        "Single"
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
        "Married"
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
        "Single"
    )
]

vehicles = [
    (
        "12345678",
        "12345",
        "Toyota",
        "Land Cruiser",
        2023,
        "2027-01-01",
        "Active"
    ),
    (
        "12345678",
        "67890",
        "Nissan",
        "Patrol",
        2021,
        "2026-12-01",
        "Active"
    ),
    (
        "87654321",
        "55555",
        "Hyundai",
        "Elantra",
        2022,
        "2027-03-01",
        "Active"
    )
]

traffic_fines = [
    (
        "12345678",
        1,
        "Speeding",
        35,
        "Unpaid",
        "2026-07-10"
    ),
    (
        "12345678",
        2,
        "Parking",
        15,
        "Paid",
        "2026-06-20"
    ),
    (
        "87654321",
        3,
        "Seat Belt",
        20,
        "Unpaid",
        "2026-05-18"
    )
]

work_permits = [
    (
        "12345678",
        "PDO",
        "Electrical Engineer",
        "WP-100001",
        "2026-01-01",
        "2027-01-01",
        "Active"
    ),
    (
        "12345678",
        "OQ",
        "Data Analyst",
        "WP-100002",
        "2026-05-01",
        "2027-05-01",
        "Expired"
    )
]

properties = [
    (
        "12345678",
        "Residential Land",
        "Muscat",
        650,
        "TD-10001",
        "Owned"
    ),
    (
        "12345678",
        "Villa",
        "Seeb",
        820,
        "TD-10002",
        "Owned"
    ),
    (
        "87654321",
        "Commercial Land",
        "Salalah",
        1200,
        "TD-20001",
        "Owned"
    )
]

internet_services = [
    (
        "12345678",
        "Omantel",
        "Fiber 100 Mbps",
        "100 Mbps",
        "Active"
    ),
    (
        "87654321",
        "Ooredoo",
        "Home Broadband",
        "50 Mbps",
        "Active"
    )
]

cursor.executemany("""
INSERT INTO internet_services(
    civil_id,
    provider,
    package_name,
    speed,
    status
)
VALUES(?,?,?,?,?)
""", internet_services)

network_coverage = [
    (
        "Muscat",
        "Omantel",
        "5G",
        "Available"
    ),
    (
        "Muscat",
        "Ooredoo",
        "5G",
        "Available"
    ),
    (
        "Salalah",
        "Omantel",
        "4G",
        "Available"
    ),
    (
        "Sohar",
        "Vodafone",
        "5G",
        "Available"
    )
]

cursor.executemany("""
INSERT INTO network_coverage(
    wilayat,
    provider,
    technology,
    status
)
VALUES(?,?,?,?)
""", network_coverage)

# ===========================
# Executing Inserts
# ===========================

cursor.executemany("""
INSERT OR REPLACE INTO citizens
VALUES (?,?,?,?,?,?,?,?,?)
""", citizens)

cursor.executemany("""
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
""", vehicles)

cursor.executemany("""
INSERT INTO traffic_fines(
    civil_id,
    vehicle_id,
    violation,
    amount,
    status,
    issue_date
)
VALUES (?,?,?,?,?,?)
""", traffic_fines)

cursor.executemany("""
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
""", work_permits)

cursor.executemany("""
INSERT INTO properties(
    civil_id,
    property_type,
    wilayat,
    area,
    deed_number,
    status
)
VALUES(?,?,?,?,?,?)
""", properties)

conn.commit()
conn.close()

print("All database records inserted successfully.")