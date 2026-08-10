

import requests

BASE_URL = "https://oman-health-api.onrender.com"


class HealthAPI:

    # ==========================================
    # View Appointments
    # ==========================================
    def get_appointments(self, civil_id):
        try:
            response = requests.get(
                f"{BASE_URL}/appointments/{civil_id}",
                timeout=5
            )
            return response.json()

        except Exception:
            return []

    # ==========================================
    # Book Appointment
    # ==========================================
    def book_appointment(
        self,
        civil_id,
        hospital,
        department
    ):
        response = requests.post(
            f"{BASE_URL}/appointment/book",
            json={
                "civil_id": civil_id,
                "hospital": hospital,
                "department": department
            },
            timeout=5
        )

        return response.json()

    # ==========================================
    # Cancel Appointment
    # ==========================================
    def cancel_appointment(
        self,
        appointment_id,
        civil_id
    ):
        response = requests.post(
            f"{BASE_URL}/appointment/cancel",
            json={
                "appointment_id": appointment_id,
                "civil_id": civil_id
            },
            timeout=5
        )

        return response.json()

    # ==========================================
    # Change Appointment
    # ==========================================
    def change_appointment(
        self,
        appointment_id,
        civil_id
    ):
        try:
            response = requests.post(
                f"{BASE_URL}/appointment/change-request",
                json={
                    "appointment_id": appointment_id,
                    "civil_id": civil_id,
                    "request_type": "CHANGE"
                },
                timeout=5
            )

            return response.json()

        except Exception as e:
            return {
                "success": False,
                "message": str(e)
            }

    # ==========================================
    # Get Pending Requests
    # ==========================================
    def get_requests(self):
        try:
            response = requests.get(
                f"{BASE_URL}/appointment/requests",
                timeout=5
            )

            return response.json()

        except Exception:
            return []

    # ==========================================
    # Approve Request
    # ==========================================
    def approve(self, request_id):
        try:
            response = requests.post(
                f"{BASE_URL}/appointment/approve/{request_id}",
                timeout=5
            )

            return response.json()

        except Exception as e:
            return {
                "success": False,
                "message": str(e)
            }

    # ==========================================
    # Check Status
    # ==========================================
    def check_status(self, civil_id):
        try:
            response = requests.get(
                f"{BASE_URL}/appointment/status/{civil_id}",
                timeout=5
            )

            return response.json()

        except Exception:
            return {
                "success": False
            }

    # ==========================================
    # Clear Notification
    # ==========================================
    def clear_status(self, request_id):
        try:
            response = requests.post(
                f"{BASE_URL}/appointment/clear-status/{request_id}",
                timeout=5
            )

            return response.json()

        except Exception as e:
            return {
                "success": False,
                "message": str(e)
            }
