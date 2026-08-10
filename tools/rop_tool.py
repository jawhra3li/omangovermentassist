import sqlite3


class ROPTool:

    def __init__(self):
        self.db = "database/government.db"


    # ==========================================
    # View Vehicles
    # ==========================================

    def get_vehicles(self, civil_id):

        conn = sqlite3.connect(self.db)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""

        SELECT *

        FROM vehicles

        WHERE civil_id = ?

        """, (civil_id,))

        rows = cursor.fetchall()

        conn.close()

        return [dict(row) for row in rows]


    # ==========================================
    # View Traffic Fines
    # ==========================================

    def get_fines(self, civil_id):

        conn = sqlite3.connect(self.db)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""

        SELECT *

        FROM traffic_fines

        WHERE civil_id = ?

        """, (civil_id,))

        rows = cursor.fetchall()

        conn.close()

        return [dict(row) for row in rows]
