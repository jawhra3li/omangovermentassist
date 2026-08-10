

"""
labour_tool.py

Work Permit Services
"""

import sqlite3
from datetime import datetime, timedelta


class LabourTool:

    def __init__(self):

        self.db = "database/government.db"

    # ==========================================
    # View Work Permits
    # ==========================================

    def get_permits(self, civil_id):

        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute("""

        SELECT
            permit_id,
            employer,
            job_title,
            permit_number,
            issue_date,
            expiry_date,
            status

        FROM work_permits

        WHERE civil_id = ?

        ORDER BY permit_id

        """, (civil_id,))

        rows = cursor.fetchall()

        conn.close()

        permits = []

        for row in rows:

            permits.append({

                "permit_id": row[0],
                "employer": row[1],
                "job_title": row[2],
                "permit_number": row[3],
                "issue_date": row[4],
                "expiry_date": row[5],
                "status": row[6]

            })

        return permits

    # ==========================================
    # Create Work Permit
    # ==========================================

    def create(self, citizen, employer, job_title):

        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        issue_date = datetime.now().strftime("%Y-%m-%d")

        expiry_date = (
            datetime.now() + timedelta(days=365)
        ).strftime("%Y-%m-%d")

        permit_number = f"WP-{int(datetime.now().timestamp())}"

        cursor.execute("""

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

        """, (

            citizen["civil_id"],
            employer,
            job_title,
            permit_number,
            issue_date,
            expiry_date,
            "Active"

        ))

        permit_id = cursor.lastrowid

        conn.commit()
        conn.close()

        return {

            "success": True,
            "permit_id": permit_id,
            "permit_number": permit_number,
            "employer": employer,
            "job_title": job_title,
            "issue_date": issue_date,
            "expiry_date": expiry_date,
            "status": "Active"

        }

    # ==========================================
    # Renew Work Permit
    # ==========================================

    def renew(self, permit_id, civil_id):

        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        expiry = (
            datetime.now() + timedelta(days=365)
        ).strftime("%Y-%m-%d")

        cursor.execute("""

        UPDATE work_permits

        SET expiry_date = ?,
            status = 'Active'

        WHERE permit_id = ?
        AND civil_id = ?

        """, (

            expiry,
            permit_id,
            civil_id

        ))

        conn.commit()

        if cursor.rowcount == 0:

            conn.close()

            return {

                "success": False,
                "message": "Permit not found."

            }

        conn.close()

        return {

            "success": True,
            "permit_id": permit_id,
            "expiry_date": expiry

        }

    # ==========================================
    # Cancel Work Permit
    # ==========================================

    def cancel(self, permit_id, civil_id):

        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute("""

        UPDATE work_permits

        SET status='Cancelled'

        WHERE permit_id=?
        AND civil_id=?

        """, (

            permit_id,
            civil_id

        ))

        conn.commit()

        if cursor.rowcount == 0:

            conn.close()

            return {

                "success": False,
                "message": "Permit not found."

            }

        conn.close()

        return {

            "success": True,
            "permit_id": permit_id,
            "status": "Cancelled"

        }














