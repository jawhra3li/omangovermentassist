"""
business_tool.py

Business Registration Services
"""

import sqlite3
from datetime import datetime, timedelta


class BusinessTool:

    def __init__(self):

        self.db = "database/government.db"

    # ==========================================
    # Create Business
    # ==========================================

    def create(

        self,

        citizen,

        business_name,

        business_type,

        governorate

    ):

        conn = sqlite3.connect(self.db)

        cursor = conn.cursor()

        registration_date = datetime.now().strftime("%Y-%m-%d")

        expiry_date = (

            datetime.now() + timedelta(days=365)

        ).strftime("%Y-%m-%d")

        cursor.execute("""

        INSERT INTO businesses(

            civil_id,

            business_name,

            business_type,

            governorate,

            registration_date,

            expiry_date,

            status

        )

        VALUES(?,?,?,?,?,?,?)

        """,(

            citizen["civil_id"],

            business_name,

            business_type,

            governorate,

            registration_date,

            expiry_date,

            "Active"

        ))

        business_id = cursor.lastrowid

        conn.commit()

        conn.close()

        return {

            "success": True,

            "business_id": business_id,

            "business_name": business_name,

            "business_type": business_type,

            "governorate": governorate,

            "registration_date": registration_date,

            "expiry_date": expiry_date,

            "status": "Active"

        }

    # ==========================================
    # View Businesses
    # ==========================================

    def get_businesses(

        self,

        civil_id

    ):

        conn = sqlite3.connect(self.db)

        cursor = conn.cursor()

        cursor.execute("""

        SELECT

            business_id,

            business_name,

            business_type,

            governorate,

            registration_date,

            expiry_date,

            status

        FROM businesses

        WHERE civil_id=?

        ORDER BY business_id

        """,(civil_id,))

        rows = cursor.fetchall()

        conn.close()

        businesses = []

        for row in rows:

            businesses.append({

                "business_id": row[0],

                "business_name": row[1],

                "business_type": row[2],

                "governorate": row[3],

                "registration_date": row[4],

                "expiry_date": row[5],

                "status": row[6]

            })

        return businesses

    # ==========================================
    # Renew Business
    # ==========================================

    def renew(

        self,

        business_id,

        civil_id

    ):

        conn = sqlite3.connect(self.db)

        cursor = conn.cursor()

        new_expiry = (

            datetime.now() + timedelta(days=365)

        ).strftime("%Y-%m-%d")

        cursor.execute("""

        UPDATE businesses

        SET

            expiry_date=?,

            status='Renewed'

        WHERE

            business_id=?

            AND civil_id=?

        """,(

            new_expiry,

            business_id,

            civil_id

        ))

        conn.commit()

        if cursor.rowcount == 0:

            conn.close()

            return {

                "success": False,

                "message": "Business not found."

            }

        conn.close()

        return {

            "success": True,

            "business_id": business_id,

            "expiry_date": new_expiry,

            "status": "Renewed"

        }

    # ==========================================
    # Cancel Business
    # ==========================================

    def cancel(

        self,

        business_id,

        civil_id

    ):

        conn = sqlite3.connect(self.db)

        cursor = conn.cursor()

        cursor.execute("""

        UPDATE businesses

        SET status='Cancelled'

        WHERE

            business_id=?

            AND civil_id=?

            AND status!='Cancelled'

        """,(

            business_id,

            civil_id

        ))

        conn.commit()

        if cursor.rowcount == 0:

            conn.close()

            return {

                "success": False,

                "message": "Business not found."

            }

        conn.close()

        return {

            "success": True,

            "business_id": business_id,

            "status": "Cancelled"

        }


