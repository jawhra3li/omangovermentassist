"""
appointment_tool.py

Hospital appointment operations via Render Health API.
"""

from tools.health_api import HealthAPI


class AppointmentTool:

    def __init__(self):
        # Render API
        self.api = HealthAPI()

    # ==========================================
    # Book Appointment
    # ==========================================

    def book(
        self,
        citizen,
        hospital,
        department="General Clinic"
    ):

        try:

            result = self.api.book_appointment(
                civil_id=citizen["civil_id"],
                hospital=hospital,
                department=department
            )

            if not result.get("success"):

                return {
                    "success": False,
                    "message": result.get(
                        "message",
                        "Unable to book appointment."
                    )
                }

            # Add citizen name locally because
            # Render API does not return it.
            result["citizen_name"] = citizen.get(
                "full_name",
                ""
            )

            return result

        except Exception as e:

            return {
                "success": False,
                "message": f"Unable to book appointment: {e}"
            }

    # ==========================================
    # View My Appointments
    # ==========================================

    def get_appointments(self, civil_id):

        try:

            appointments = self.api.get_appointments(
                civil_id
            )

            # HealthAPI returns [] if request fails
            if not isinstance(appointments, list):
                return []

            return appointments

        except Exception:

            return []

    # ==========================================
    # Cancel Appointment
    # ==========================================

    def cancel(
        self,
        appointment_id,
        civil_id
    ):

        try:

            result = self.api.cancel_appointment(
                appointment_id=appointment_id,
                civil_id=civil_id
            )

            if not result.get("success"):

                return {
                    "success": False,
                    "message": result.get(
                        "message",
                        "Unable to cancel appointment."
                    )
                }

            return result

        except Exception as e:

            return {
                "success": False,
                "message": f"Unable to cancel appointment: {e}"
            }

    # ==========================================
    # Reschedule / Change Request
    # ==========================================

    def request_change(
        self,
        appointment_id,
        civil_id,
        request_type="CHANGE"
    ):

        try:

            result = self.api.change_appointment(
                appointment_id=appointment_id,
                civil_id=civil_id
            )

            if not result.get("success"):

                return {
                    "success": False,
                    "message": result.get(
                        "message",
                        "Unable to submit appointment change request."
                    )
                }

            return result

        except Exception as e:

            return {
                "success": False,
                "message": (
                    "Unable to submit appointment change request: "
                    f"{e}"
                )
            }

    # ==========================================
    # Reschedule
    # ==========================================

    def reschedule(
        self,
        appointment_id,
        civil_id
    ):

        return self.request_change(
            appointment_id,
            civil_id
        )

    # ==========================================
    # Get Pending Requests
    # Ministry
    # ==========================================

    def get_requests(self):

        try:

            result = self.api.get_requests()

            if not isinstance(result, list):
                return []

            return result

        except Exception:

            return []

    # ==========================================
    # Approve Request
    # Ministry
    # ==========================================

    def approve(
        self,
        request_id,
        new_date,
        new_time
    ):

        try:

            # The Render API requires the new date/time
            # as query parameters.
            result = self.api.approve(
                request_id,
                new_date=new_date,
                new_time=new_time
            )

            return result

        except Exception as e:

            return {
                "success": False,
                "message": (
                    f"Unable to approve appointment request: {e}"
                )
            }

    # ==========================================
    # Check Change Request Status
    # ==========================================

    def check_status(self, civil_id):

        try:

            result = self.api.check_status(
                civil_id
            )

            return result

        except Exception:

            return {
                "success": False
            }

    # ==========================================
    # Clear Notification / Request Status
    # ==========================================

    def clear_status(self, request_id):

        try:

            result = self.api.clear_status(
                request_id
            )

            return result

        except Exception as e:

            return {
                "success": False,
                "message": str(e)
            }
