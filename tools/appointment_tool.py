"""
appointment_tool.py

Creates hospital appointments.
"""

import sqlite3
import requests

from datetime import datetime, timedelta


class AppointmentTool:

    def __init__(self):
        self.db = "database/government.db"

    # ==========================================
    # Book Appointment
    # ==========================================

    def book(self, citizen, hospital, department="General Clinic"):
        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        # ======================================
        # Auto Date & Time
        # ======================================
        appointment_datetime = datetime.now() + timedelta(days=3)
        appointment_date = appointment_datetime.strftime("%Y-%m-%d")
        appointment_time = "10:00 AM"

        # ======================================
        # Insert
        # ======================================
        cursor.execute(
            """
            INSERT INTO appointments(
                civil_id,
                hospital,
                department,
                appointment_date,
                appointment_time,
                status
            )
            VALUES(?,?,?,?,?,?)
            """,
            (
                citizen["civil_id"],
                hospital,
                department,
                appointment_date,
                appointment_time,
                "Booked",
            ),
        )

        appointment_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return {
            "success": True,
            "appointment_id": appointment_id,
            "citizen_name": citizen["full_name"],
            "civil_id": citizen["civil_id"],
            "hospital": hospital,
            "department": department,
            "date": appointment_date,
            "time": appointment_time,
            "status": "Booked",
        }

    # ==========================================
    # View My Appointments
    # ==========================================

    def get_appointments(self, civil_id):
        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT
                appointment_id,
                hospital,
                department,
                appointment_date,
                appointment_time,
                status
            FROM appointments
            WHERE civil_id = ?
            ORDER BY appointment_date
            """,
            (civil_id,),
        )

        rows = cursor.fetchall()
        conn.close()

        appointments = []
        for row in rows:
            appointments.append(
                {
                    "appointment_id": row[0],
                    "hospital": row[1],
                    "department": row[2],
                    "date": row[3],
                    "time": row[4],
                    "status": row[5],
                }
            )

        return appointments

    # ==========================================
    # Cancel Appointment
    # ==========================================

    def cancel(self, appointment_id, civil_id):
        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE appointments
            SET status = 'Cancelled'
            WHERE appointment_id = ?
            AND civil_id = ?
            AND status != 'Cancelled'
            """,
            (appointment_id, civil_id),
        )

        conn.commit()

        if cursor.rowcount == 0:
            conn.close()
            return {
                "success": False,
                "message": "Appointment not found.",
            }

        conn.close()
        return {
            "success": True,
            "appointment_id": appointment_id,
            "status": "Cancelled",
        }

    # ==========================================
    # Reschedule Appointment
    # ==========================================

    def reschedule(self, appointment_id, civil_id):
        try:
            response = requests.post(
                "http://127.0.0.1:8000/appointment/change-request",
                json={
                    "appointment_id": appointment_id,
                    "civil_id": civil_id,
                    "reason": "Requested by citizen"
                },
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()
                return {
                    "success": True,
                    "appointment_id": appointment_id,
                    "status": data["status"],
                    "message": data["message"]
                }

            return {
                "success": False,
                "message": "Health Server returned an error."
            }

        except Exception as e:
            return {
                "success": False,
                "message": f"Unable to connect to Health Server: {e}"
            }