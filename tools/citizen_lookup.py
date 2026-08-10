"""
citizen_lookup.py

Search for a citizen using Civil ID.
"""

import sqlite3

from database.init_db import get_db_path


DATABASE = get_db_path()


class CitizenLookup:

    def __init__(self):
        self.db = DATABASE

    def find_by_civil_id(self, civil_id):

        conn = sqlite3.connect(self.db)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *
            FROM citizens
            WHERE civil_id = ?
            """,
            (civil_id,)
        )

        row = cursor.fetchone()

        conn.close()

        if row is None:
            return None

        return dict(row)


lookup = CitizenLookup()