"""
appointment_tool.py

Hospital appointment operations via SQLite.
"""

import sqlite3
from datetime import datetime, timedelta

from database.init_db import get_db_path


class AppointmentTool:

    def __init__(self):
        self.db = get_db_path()

    def _connect(self):
        return sqlite3.connect(self.db)

    # ==========================================
    # Book Appointment
    # ==========================================

    def book(self, citizen, hospital, department="General Clinic"):
        try:
            conn = self._connect()
            cursor = conn.cursor()

            appointment_datetime = datetime.now() + timedelta(days=3)
            appointment_date = appointment_datetime.strftime("%Y-%m-%d")
            appointment_time = "10:00 AM"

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

        except Exception as e:
            return {
                "success": False,
                "message": f"Unable to book appointment: {e}",
            }

    # ==========================================
    # View My Appointments
    # ==========================================

    def get_appointments(self, civil_id):
        try:
            conn = self._connect()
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

        except Exception:
            return []

    # ==========================================
    # Cancel Appointment
    # ==========================================

    def cancel(self, appointment_id, civil_id):
        try:
            conn = self._connect()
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

        except Exception as e:
            return {
                "success": False,
                "message": f"Unable to cancel appointment: {e}",
            }

    # ==========================================
    # Reschedule / Change Request
    # ==========================================

    def request_change(self, appointment_id, civil_id, request_type="CHANGE"):
        try:
            conn = self._connect()
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT appointment_id, status
                FROM appointments
                WHERE appointment_id = ?
                AND civil_id = ?
                """,
                (appointment_id, civil_id),
            )
            appointment = cursor.fetchone()

            if not appointment:
                conn.close()
                return {
                    "success": False,
                    "message": "Appointment not found.",
                }

            if appointment[1] == "Cancelled":
                conn.close()
                return {
                    "success": False,
                    "message": "Cancelled appointments cannot be rescheduled.",
                }

            cursor.execute(
                """
                SELECT request_id
                FROM appointment_requests
                WHERE appointment_id = ?
                AND civil_id = ?
                AND status = 'Pending'
                LIMIT 1
                """,
                (appointment_id, civil_id),
            )
            existing_request = cursor.fetchone()

            if existing_request:
                conn.close()
                return {
                    "success": False,
                    "message": "A change request is already pending.",
                    "request_id": existing_request[0],
                }

            request_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cursor.execute(
                """
                INSERT INTO appointment_requests (
                    appointment_id,
                    civil_id,
                    request_type,
                    request_date,
                    status,
                    notes
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    appointment_id,
                    civil_id,
                    request_type,
                    request_date,
                    "Pending",
                    "Appointment change requested by citizen.",
                ),
            )

            request_id = cursor.lastrowid
            conn.commit()
            conn.close()

            return {
                "success": True,
                "message": "Appointment change request submitted successfully.",
                "request_id": request_id,
                "appointment_id": appointment_id,
                "status": "Pending",
            }

        except Exception as e:
            return {
                "success": False,
                "message": f"Unable to submit change request: {e}",
            }

    def reschedule(self, appointment_id, civil_id):
        return self.request_change(appointment_id, civil_id)

    # ==========================================
    # Change Request Status
    # ==========================================

    def check_status(self, civil_id):
        try:
            conn = self._connect()
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT request_id, appointment_id, status
                FROM appointment_requests
                WHERE civil_id = ?
                ORDER BY request_id DESC
                LIMIT 1
                """,
                (civil_id,),
            )
            row = cursor.fetchone()
            conn.close()

            if not row:
                return {"success": False}

            return {
                "success": True,
                "request_id": row[0],
                "appointment_id": row[1],
                "status": row[2],
            }

        except Exception:
            return {"success": False}

    # ==========================================
    # Clear Request Status
    # ==========================================

    def clear_status(self, request_id):
        try:
            conn = self._connect()
            cursor = conn.cursor()

            cursor.execute(
                """
                DELETE FROM appointment_requests
                WHERE request_id = ?
                """,
                (request_id,),
            )

            deleted = cursor.rowcount
            conn.commit()
            conn.close()

            if deleted == 0:
                return {
                    "success": False,
                    "message": "Request not found.",
                }

            return {
                "success": True,
                "message": "Request status cleared.",
            }

        except Exception as e:
            return {
                "success": False,
                "message": f"Unable to clear request status: {e}",
            }
