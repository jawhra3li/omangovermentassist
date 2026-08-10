
"""
transport_tool.py

Ministry of Transport, Communications
and Information Technology Services
"""

import sqlite3


class TransportTool:

    def __init__(self):
        self.db = "database/government.db"

    # ==========================================
    # View My Internet Services
    # ==========================================

    def get_internet_services(self, civil_id):

        conn = sqlite3.connect(self.db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("""

        SELECT
            service_id,
            provider,
            package_name,
            speed,
            status

        FROM internet_services

        WHERE civil_id = ?

        ORDER BY service_id

        """, (civil_id,))

        rows = cursor.fetchall()

        conn.close()

        return [dict(row) for row in rows]

    # ==========================================
    # Check Network Coverage
    # ==========================================

    def check_coverage(self, wilayat):

        conn = sqlite3.connect(self.db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("""

        SELECT
            coverage_id,
            wilayat,
            provider,
            technology,
            status

        FROM network_coverage

        WHERE LOWER(wilayat) = LOWER(?)

        ORDER BY provider

        """, (wilayat,))

        rows = cursor.fetchall()

        conn.close()

        return [dict(row) for row in rows]

    # ==========================================
    # View Telecom Providers
    # ==========================================

    def get_providers(self):

        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute("""

        SELECT DISTINCT provider

        FROM network_coverage

        ORDER BY provider

        """)

        rows = cursor.fetchall()

        conn.close()

        return [row[0] for row in rows]

    # ==========================================
    # Request Internet Service
    # ==========================================

    def request_internet_service(
        self,
        citizen,
        provider,
        package_name,
        speed
    ):

        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute("""

        INSERT INTO internet_services(

            civil_id,
            provider,
            package_name,
            speed,
            status

        )

        VALUES(?,?,?,?,?)

        """, (

            citizen["civil_id"],
            provider,
            package_name,
            speed,
            "Pending"

        ))

        service_id = cursor.lastrowid

        conn.commit()
        conn.close()

        return {

            "success": True,
            "service_id": service_id,
            "civil_id": citizen["civil_id"],
            "provider": provider,
            "package_name": package_name,
            "speed": speed,
            "status": "Pending"

        }
