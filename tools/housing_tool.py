
"""
housing_tool.py

Housing Services
"""

import sqlite3


class HousingTool:

    def __init__(self):

        self.db = "database/government.db"

    # ==========================================
    # View Properties
    # ==========================================

    def get_properties(self, civil_id):

        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute("""

        SELECT

            property_id,
            property_type,
            wilayat,
            area,
            deed_number,
            status

        FROM properties

        WHERE civil_id=?

        ORDER BY property_id

        """, (civil_id,))

        rows = cursor.fetchall()

        conn.close()

        properties = []

        for row in rows:

            properties.append({

                "property_id": row[0],
                "property_type": row[1],
                "wilayat": row[2],
                "area": row[3],
                "deed_number": row[4],
                "status": row[5]

            })

        return properties

    # ==========================================
    # Transfer Property
    # ==========================================

    def transfer(self, property_id, civil_id):

        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute("""

        UPDATE properties

        SET status='Transfer Requested'

        WHERE property_id=?
        AND civil_id=?

        """, (

            property_id,
            civil_id

        ))

        conn.commit()

        if cursor.rowcount == 0:

            conn.close()

            return {

                "success": False,
                "message": "Property not found."

            }

        conn.close()

        return {

            "success": True,
            "property_id": property_id,
            "status": "Transfer Requested"

        }

    # ==========================================
    # Issue Title Deed
    # ==========================================

    def issue_title_deed(self, property_id, civil_id):

        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute("""

        SELECT deed_number

        FROM properties

        WHERE property_id=?
        AND civil_id=?

        """, (

            property_id,
            civil_id

        ))

        row = cursor.fetchone()

        conn.close()

        if not row:

            return {

                "success": False,
                "message": "Property not found."

            }

        return {

            "success": True,
            "property_id": property_id,
            "deed_number": row[0]

        }

    # ==========================================
    # Property Details
    # ==========================================

    def property_details(self, property_id, civil_id):

        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute("""

        SELECT

            property_id,
            property_type,
            wilayat,
            area,
            deed_number,
            status

        FROM properties

        WHERE property_id=?
        AND civil_id=?

        """, (

            property_id,
            civil_id

        ))

        row = cursor.fetchone()

        conn.close()

        if not row:

            return None

        return {

            "property_id": row[0],
            "property_type": row[1],
            "wilayat": row[2],
            "area": row[3],
            "deed_number": row[4],
            "status": row[5]

        }

