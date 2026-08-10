
"""
action_executor.py

Executes actions selected by ActionAgent.
"""

import re

from service_catalog import SERVICES
from tools.appointment_tool import AppointmentTool
from tools.business_tool import BusinessTool
from tools.housing_tool import HousingTool
from tools.labour_tool import LabourTool
from tools.login_tool import login
from user_session import session
from tools.rop_tool import ROPTool
from tools.transport_tool import TransportTool


class ActionExecutor:

    def __init__(self):
        self.appointment_tool = AppointmentTool()
        self.business_tool = BusinessTool()
        self.labour_tool = LabourTool()
        self.housing_tool = HousingTool()
        self.rop_tool = ROPTool()
        self.transport_tool = TransportTool()

    # ==============================================
    # Execute
    # ==============================================

    def execute(self, action):
        action_type = action.get("action", "NONE")
        target = action.get("target", "")

        # ----------------------------
        # LOGIN
        # ----------------------------
        if action_type == "LOGIN":
            question = action.get("question", "")
            match = re.search(r"\d{8}", question)

            if not match:
                return {"type": "ERROR", "message": "Civil ID not found."}

            civil_id = match.group()
            result = login(civil_id)

            if result["success"]:
                session.login(result["citizen"])
                return {
                    "type": "LOGIN",
                    "message": result["message"],
                    "citizen": result["citizen"],
                }

            return {"type": "ERROR", "message": result["message"]}

        # ----------------------------
        # VIEW APPOINTMENTS
        # ----------------------------
        elif action_type == "VIEW_APPOINTMENTS":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            appointments = self.appointment_tool.get_appointments(
                citizen["civil_id"]
            )

            if not appointments:
                return {
                    "type": "VIEW_APPOINTMENTS",
                    "message": "You don't have any appointments.",
                    "appointments": [],
                }

            text = "📅 Your Appointments\n\n"

            for appt in appointments:
                text += (
                    f"Appointment ID: {appt['appointment_id']}\n"
                    f"Hospital: {appt['hospital']}\n"
                    f"Department: {appt['department']}\n"
                    f"Date: {appt['date']}\n"
                    f"Time: {appt['time']}\n"
                    f"Status: {appt['status']}\n\n"
                )

            return {
                "type": "VIEW_APPOINTMENTS",
                "message": text,
                "appointments": appointments,
            }

        # ----------------------------
        # OPEN URL
        # ----------------------------
        elif action_type == "OPEN_URL":
            service = SERVICES.get(target)

            if service:
                return {
                    "type": "OPEN_URL",
                    "service": service["name"],
                    "url": service["url"],
                    "ministry": service["ministry"],
                    "message": f"Open {service['name']}",
                }

            return {"type": "ERROR", "message": "Unknown service."}

        # ----------------------------
        # DOWNLOAD FORM
        # ----------------------------
        elif action_type == "DOWNLOAD_FORM":
            service = SERVICES.get(target)

            if service:
                return {
                    "type": "DOWNLOAD_FORM",
                    "service": service["name"],
                    "url": service["url"],
                    "message": f"Download form from {service['name']}",
                }

            return {"type": "ERROR", "message": "Unknown form."}

        # ----------------------------
        # BOOK APPOINTMENT
        # ----------------------------
        elif action_type == "BOOK_APPOINTMENT":
            if not session.is_logged_in():
                return {
                    "type": "ERROR",
                    "message": "Please login first using your Civil ID.",
                }

            citizen = session.get_user()
            hospital = "Khoula Hospital"
            question = action.get("question", "")

            if "النهضة" in question:
                hospital = "Al Nahdha Hospital"
            elif "خولة" in question:
                hospital = "Khoula Hospital"
            elif "السلطاني" in question:
                hospital = "Royal Hospital"

            appointment = self.appointment_tool.book(
                citizen,
                hospital,
                "General Clinic",
            )

            if not appointment.get("success"):
                return {
                    "type": "ERROR",
                    "message": appointment.get(
                        "message",
                        "Unable to book appointment.",
                    ),
                }

            return {
                "type": "BOOK_APPOINTMENT",
                "message": (
                    f"Appointment booked successfully.\n\n"
                    f"Appointment ID: {appointment['appointment_id']}\n"
                    f"Hospital: {appointment['hospital']}\n"
                    f"Department: {appointment['department']}\n"
                    f"Date: {appointment['date']}\n"
                    f"Time: {appointment['time']}"
                ),
                "appointment": appointment,
            }

        # ----------------------------
        # CANCEL APPOINTMENT
        # ----------------------------
        elif action_type == "CANCEL_APPOINTMENT":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            appointment_id = action.get("id")

            if appointment_id is None:
                question = action.get("question", "")
                match = re.search(r"\d+", question)

                if not match:
                    return {
                        "type": "ERROR",
                        "message": "Please provide the appointment ID.",
                    }

                appointment_id = int(match.group())

            else:
                appointment_id = int(appointment_id)

            result = self.appointment_tool.cancel(
                appointment_id,
                citizen["civil_id"]
            )

            if not result["success"]:
                return {
                    "type": "ERROR",
                    "message": result["message"]
                }

            return {
                "type": "CANCEL_APPOINTMENT",
                "message": (
                    f"Appointment #{appointment_id} "
                    f"has been cancelled successfully."
                ),
                "appointment": result,
            }

        # ----------------------------
        # RESCHEDULE APPOINTMENT
        # ----------------------------
        elif action_type == "RESCHEDULE_APPOINTMENT":

            if not session.is_logged_in():
                return {
                    "type": "ERROR",
                    "message": "Please login first."
                }

            citizen = session.get_user()

            # ======================================
            # Get Appointment ID
            # ======================================

            appointment_id = (
                action.get("id")
                or action.get("appointment_id")
            )

            # ======================================
            # Fallback: Get ID from question
            # ======================================

            if appointment_id is None:

                question = action.get(
                    "question",
                    ""
                )

                match = re.search(
                    r"\d+",
                    question
                )

                if not match:

                    return {
                        "type": "ERROR",
                        "message": "Please provide Appointment ID."
                    }

                appointment_id = int(
                    match.group()
                )

            else:

                appointment_id = int(
                    appointment_id
                )

            # ======================================
            # Debug
            # ======================================

            print(
                "================================="
            )

            print(
                "RESCHEDULE APPOINTMENT"
            )

            print(
                "Appointment ID:",
                appointment_id
            )

            print(
                "Civil ID:",
                citizen["civil_id"]
            )

            print(
                "================================="
            )

            # ======================================
            # Send Change Request
            # ======================================

            response = self.appointment_tool.request_change(
                appointment_id,
                citizen["civil_id"]
            )

            print(
                "Change Request Response:",
                response
            )

            # ======================================
            # Error
            # ======================================

            if not response.get("success"):

                return {
                    "type": "ERROR",
                    "message": response.get(
                        "message",
                        "Unable to submit appointment change request."
                    )
                }

            # ======================================
            # Success
            # ======================================

            return {
                "type": "CHANGE_REQUEST",

                "message": (
                    "🔄 Appointment change request submitted successfully.\n\n"
                    f"Appointment ID: {appointment_id}\n"
                    "Status: Pending Approval.\n\n"
                    "The Ministry of Health will select the new "
                    "appointment date and time."
                ),

                "request": response
            }

        # ----------------------------
        # VIEW BUSINESSES
        # ----------------------------
        elif action_type == "VIEW_BUSINESSES":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            businesses = self.business_tool.get_businesses(
                citizen["civil_id"]
            )

            if not businesses:
                return {
                    "type": "VIEW_BUSINESSES",
                    "message": "You don't have any business registrations.",
                    "businesses": [],
                }

            text = "📄 Your Business Registrations\n\n"

            for b in businesses:
                text += (
                    f"Business ID: {b['business_id']}\n"
                    f"Name: {b['business_name']}\n"
                    f"Type: {b['business_type']}\n"
                    f"Governorate: {b['governorate']}\n"
                    f"Expiry: {b['expiry_date']}\n"
                    f"Status: {b['status']}\n\n"
                )

            return {
                "type": "VIEW_BUSINESSES",
                "message": text,
                "businesses": businesses,
            }

        # ----------------------------
        # CREATE BUSINESS
        # ----------------------------
        elif action_type == "CREATE_BUSINESS":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            question = action.get("question", "").lower()

            business_name = "My Company"

            if "مطعم" in question:
                business_name = "New Restaurant"
                business_type = "Restaurant"
            elif "مقهى" in question:
                business_name = "New Coffee Shop"
                business_type = "Coffee Shop"
            elif "شركة" in question:
                business_name = "New Company"
                business_type = "Commercial Company"
            elif "صالون" in question:
                business_name = "Beauty Salon"
                business_type = "Salon"
            elif "مغسلة" in question:
                business_name = "Laundry"
                business_type = "Laundry"
            else:
                business_type = "Commercial"

            governorate = citizen["governorate"]

            business = self.business_tool.create(
                citizen,
                business_name,
                business_type,
                governorate
            )

            return {
                "type": "CREATE_BUSINESS",
                "message": (
                    f"Business registration created successfully.\n\n"
                    f"Business ID: {business['business_id']}\n"
                    f"Business Name: {business['business_name']}\n"
                    f"Business Type: {business['business_type']}\n"
                    f"Governorate: {business['governorate']}\n"
                    f"Status: {business['status']}"
                ),
                "business": business,
            }

        # ----------------------------
        # RENEW BUSINESS
        # ----------------------------
        elif action_type == "RENEW_BUSINESS":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            question = action.get("question", "")
            match = re.search(r"\d+", question)

            if not match:
                return {
                    "type": "ERROR",
                    "message": "Please provide the Business ID.",
                }

            business_id = int(match.group())

            result = self.business_tool.renew(
                business_id,
                citizen["civil_id"]
            )

            if not result["success"]:
                return {
                    "type": "ERROR",
                    "message": result["message"]
                }

            return {
                "type": "RENEW_BUSINESS",
                "message": (
                    f"Business #{business_id} renewed successfully.\n\n"
                    f"New Expiry Date: {result['expiry_date']}"
                ),
                "business": result,
            }

        # ----------------------------
        # CANCEL BUSINESS
        # ----------------------------
        elif action_type == "CANCEL_BUSINESS":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            question = action.get("question", "")
            match = re.search(r"\d+", question)

            if not match:
                return {
                    "type": "ERROR",
                    "message": "Please provide the Business ID.",
                }

            business_id = int(match.group())

            result = self.business_tool.cancel(
                business_id,
                citizen["civil_id"]
            )

            if not result["success"]:
                return {
                    "type": "ERROR",
                    "message": result["message"]
                }

            return {
                "type": "CANCEL_BUSINESS",
                "message": (
                    f"Business #{business_id} cancelled successfully."
                ),
                "business": result,
            }

        # ----------------------------
        # VIEW WORK PERMITS
        # ----------------------------
        elif action_type == "VIEW_WORK_PERMITS":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            permits = self.labour_tool.get_permits(
                citizen["civil_id"]
            )

            if not permits:
                return {
                    "type": "VIEW_WORK_PERMITS",
                    "message": "You don't have any work permits.",
                    "permits": [],
                }

            text = "📄 Your Work Permits\n\n"

            for permit in permits:
                text += (
                    f"Permit ID: {permit['permit_id']}\n"
                    f"Employer: {permit['employer']}\n"
                    f"Job Title: {permit['job_title']}\n"
                    f"Permit Number: {permit['permit_number']}\n"
                    f"Issue Date: {permit['issue_date']}\n"
                    f"Expiry Date: {permit['expiry_date']}\n"
                    f"Status: {permit['status']}\n\n"
                )

            return {
                "type": "VIEW_WORK_PERMITS",
                "message": text,
                "permits": permits,
            }

        # ----------------------------
        # CREATE WORK PERMIT
        # ----------------------------
        elif action_type == "CREATE_WORK_PERMIT":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            question = action.get("question", "").lower()

            employer = "Ministry of Labour"
            job_title = "Employee"

            if "pdo" in question:
                employer = "PDO"
            elif "oq" in question:
                employer = "OQ"
            elif "omantel" in question:
                employer = "Omantel"

            if "engineer" in question or "مهندس" in question:
                job_title = "Engineer"
            elif "analyst" in question or "محلل" in question:
                job_title = "Data Analyst"

            permit = self.labour_tool.create(
                citizen,
                employer,
                job_title
            )

            return {
                "type": "CREATE_WORK_PERMIT",
                "message": (
                    f"Work Permit created successfully.\n\n"
                    f"Permit ID: {permit['permit_id']}\n"
                    f"Employer: {permit['employer']}\n"
                    f"Job Title: {permit['job_title']}\n"
                    f"Permit Number: {permit['permit_number']}\n"
                    f"Expiry: {permit['expiry_date']}"
                ),
                "permit": permit,
            }

        # ----------------------------
        # RENEW WORK PERMIT
        # ----------------------------
        elif action_type == "RENEW_WORK_PERMIT":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            question = action.get("question", "")
            match = re.search(r"\d+", question)

            if not match:
                return {
                    "type": "ERROR",
                    "message": "Please provide Permit ID.",
                }

            permit_id = int(match.group())

            result = self.labour_tool.renew(
                permit_id,
                citizen["civil_id"]
            )

            if not result["success"]:
                return {
                    "type": "ERROR",
                    "message": result["message"]
                }

            return {
                "type": "RENEW_WORK_PERMIT",
                "message": (
                    f"Permit #{permit_id} renewed successfully.\n\n"
                    f"New Expiry Date: {result['expiry_date']}"
                ),
                "permit": result,
            }

        # ----------------------------
        # CANCEL WORK PERMIT
        # ----------------------------
        elif action_type == "CANCEL_WORK_PERMIT":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            question = action.get("question", "")
            match = re.search(r"\d+", question)

            if not match:
                return {
                    "type": "ERROR",
                    "message": "Please provide Permit ID.",
                }

            permit_id = int(match.group())

            result = self.labour_tool.cancel(
                permit_id,
                citizen["civil_id"]
            )

            if not result["success"]:
                return {
                    "type": "ERROR",
                    "message": result["message"]
                }

            return {
                "type": "CANCEL_WORK_PERMIT",
                "message": (
                    f"Work Permit #{permit_id} cancelled successfully."
                ),
                "permit": result,
            }

        # ----------------------------
        # VIEW PROPERTIES
        # ----------------------------
        elif action_type == "VIEW_PROPERTIES":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            properties = self.housing_tool.get_properties(
                citizen["civil_id"]
            )

            if not properties:
                return {
                    "type": "VIEW_PROPERTIES",
                    "message": "You don't own any properties.",
                    "properties": [],
                }

            text = "🏠 Your Properties\n\n"

            for p in properties:
                text += (
                    f"Property ID: {p['property_id']}\n"
                    f"Type: {p['property_type']}\n"
                    f"Wilayat: {p['wilayat']}\n"
                    f"Area: {p['area']} sqm\n"
                    f"Deed: {p['deed_number']}\n"
                    f"Status: {p['status']}\n\n"
                )

            return {
                "type": "VIEW_PROPERTIES",
                "message": text,
                "properties": properties,
            }

        # ----------------------------
        # TRANSFER PROPERTY
        # ----------------------------
        elif action_type == "TRANSFER_PROPERTY":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            question = action.get("question", "")
            match = re.search(r"\d+", question)

            if not match:
                return {
                    "type": "ERROR",
                    "message": "Please provide the Property ID.",
                }

            property_id = int(match.group())

            result = self.housing_tool.transfer(
                property_id,
                citizen["civil_id"]
            )

            if not result["success"]:
                return {
                    "type": "ERROR",
                    "message": result["message"]
                }

            return {
                "type": "TRANSFER_PROPERTY",
                "message": (
                    f"Transfer request submitted for "
                    f"Property #{property_id}."
                ),
                "property": result,
            }

        # ----------------------------
        # ISSUE TITLE DEED
        # ----------------------------
        elif action_type == "ISSUE_TITLE_DEED":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            question = action.get("question", "")
            match = re.search(r"\d+", question)

            if not match:
                return {
                    "type": "ERROR",
                    "message": "Please provide the Property ID.",
                }

            property_id = int(match.group())

            result = self.housing_tool.issue_title_deed(
                property_id,
                citizen["civil_id"]
            )

            if not result["success"]:
                return {
                    "type": "ERROR",
                    "message": result["message"]
                }

            return {
                "type": "ISSUE_TITLE_DEED",
                "message": (
                    f"Title Deed issued successfully.\n\n"
                    f"Property ID: {property_id}\n"
                    f"Deed Number: {result['deed_number']}"
                ),
                "property": result,
            }

        # ----------------------------
        # PROPERTY DETAILS
        # ----------------------------
        elif action_type == "PROPERTY_DETAILS":
            if not session.is_logged_in():
                return {"type": "ERROR", "message": "Please login first."}

            citizen = session.get_user()
            question = action.get("question", "")
            match = re.search(r"\d+", question)

            if not match:
                return {
                    "type": "ERROR",
                    "message": "Please provide the Property ID.",
                }

            property_id = int(match.group())

            property_info = self.housing_tool.property_details(
                property_id,
                citizen["civil_id"]
            )

            if not property_info:
                return {
                    "type": "ERROR",
                    "message": "Property not found."
                }

            return {
                "type": "PROPERTY_DETAILS",
                "message": (
                    f"Property Details\n\n"
                    f"Property ID: {property_info['property_id']}\n"
                    f"Type: {property_info['property_type']}\n"
                    f"Wilayat: {property_info['wilayat']}\n"
                    f"Area: {property_info['area']} sqm\n"
                    f"Deed Number: {property_info['deed_number']}\n"
                    f"Status: {property_info['status']}"
                ),
                "property": property_info,
            }

        # ----------------------------
        # VIEW VEHICLES
        # ----------------------------
        elif action_type == "VIEW_VEHICLES":
            if not session.is_logged_in():
                return {
                    "type": "ERROR",
                    "message": "Please login first."
                }

            citizen = session.get_user()
            vehicles = self.rop_tool.get_vehicles(
                citizen["civil_id"]
            )

            if not vehicles:
                return {
                    "type": "VIEW_VEHICLES",
                    "message": "You don't have any vehicles.",
                    "vehicles": []
                }

            text = "🚗 Your Vehicles\n\n"

            for v in vehicles:
                text += (
                    f"Vehicle ID: {v['vehicle_id']}\n"
                    f"Plate: {v['plate_number']}\n"
                    f"Make: {v['make']}\n"
                    f"Model: {v['model']}\n"
                    f"Year: {v['year']}\n"
                    f"Status: {v['status']}\n\n"
                )

            return {
                "type": "VIEW_VEHICLES",
                "message": text,
                "vehicles": vehicles
            }

        # ----------------------------
        # VIEW TRAFFIC FINES
        # ----------------------------
        elif action_type == "VIEW_TRAFFIC_FINES":
            if not session.is_logged_in():
                return {
                    "type": "ERROR",
                    "message": "Please login first."
                }

            citizen = session.get_user()
            fines = self.rop_tool.get_fines(
                citizen["civil_id"]
            )

            if not fines:
                return {
                    "type": "VIEW_TRAFFIC_FINES",
                    "message": "No traffic fines found.",
                    "fines": []
                }

            text = "🚨 Your Traffic Fines\n\n"

            for fine in fines:
                text += (
                    f"Fine ID: {fine['fine_id']}\n"
                    f"Violation: {fine['violation']}\n"
                    f"Amount: {fine['amount']} OMR\n"
                    f"Status: {fine['status']}\n"
                    f"Issue Date: {fine['issue_date']}\n\n"
                )

            return {
                "type": "VIEW_TRAFFIC_FINES",
                "message": text,
                "fines": fines
            }

        # ----------------------------
        # VIEW INTERNET SERVICES
        # ----------------------------
        elif action_type == "VIEW_INTERNET_SERVICES":
            if not session.is_logged_in():
                return {
                    "type": "ERROR",
                    "message": "Please login first."
                }

            citizen = session.get_user()
            services = self.transport_tool.get_internet_services(
                citizen["civil_id"]
            )

            if not services:
                return {
                    "type": "VIEW_INTERNET_SERVICES",
                    "message": "No internet services found.",
                    "services": []
                }

            text = "🌐 Your Internet Services\n\n"

            for service in services:
                text += (
                    f"Service ID: {service['service_id']}\n"
                    f"Provider: {service['provider']}\n"
                    f"Package: {service['package_name']}\n"
                    f"Speed: {service['speed']}\n"
                    f"Status: {service['status']}\n\n"
                )

            return {
                "type": "VIEW_INTERNET_SERVICES",
                "message": text,
                "services": services
            }

        # ----------------------------
        # CHECK NETWORK COVERAGE
        # ----------------------------
        elif action_type == "CHECK_NETWORK_COVERAGE":
            question = action.get("question", "")
            wilayat = "Muscat"

            if "صلالة" in question:
                wilayat = "Salalah"
            elif "صحار" in question:
                wilayat = "Sohar"

            coverage = self.transport_tool.check_coverage(wilayat)

            if not coverage:
                return {
                    "type": "CHECK_NETWORK_COVERAGE",
                    "message": "No coverage information found.",
                    "coverage": []
                }

            text = f"📡 Network Coverage - {wilayat}\n\n"

            for c in coverage:
                text += (
                    f"Provider: {c['provider']}\n"
                    f"Technology: {c['technology']}\n"
                    f"Status: {c['status']}\n\n"
                )

            return {
                "type": "CHECK_NETWORK_COVERAGE",
                "message": text,
                "coverage": coverage
            }

        # ----------------------------
        # VIEW PROVIDERS
        # ----------------------------
        elif action_type == "VIEW_PROVIDERS":
            providers = self.transport_tool.get_providers()
            text = "📱 Telecom Providers\n\n"

            for provider in providers:
                text += f"• {provider}\n"

            return {
                "type": "VIEW_PROVIDERS",
                "message": text,
                "providers": providers
            }

        # ----------------------------
        # REQUEST INTERNET SERVICE
        # ----------------------------
        elif action_type == "REQUEST_INTERNET_SERVICE":
            if not session.is_logged_in():
                return {
                    "type": "ERROR",
                    "message": "Please login first."
                }

            citizen = session.get_user()
            question = action.get("question", "").lower()

            provider = "Omantel"

            if "ooredoo" in question:
                provider = "Ooredoo"
            elif "vodafone" in question:
                provider = "Vodafone"

            package = "Fiber 100 Mbps"
            speed = "100 Mbps"

            service = self.transport_tool.request_internet_service(
                citizen,
                provider,
                package,
                speed
            )

            return {
                "type": "REQUEST_INTERNET_SERVICE",
                "message": (
                    f"Internet service request submitted successfully.\n\n"
                    f"Provider: {service['provider']}\n"
                    f"Package: {service['package_name']}\n"
                    f"Speed: {service['speed']}\n"
                    f"Status: {service['status']}"
                ),
                "service": service
            }

        # ----------------------------
        # START SERVICE
        # ----------------------------
        elif action_type == "START_SERVICE":
            service = SERVICES.get(target)

            if service:
                return {
                    "type": "START_SERVICE",
                    "service": service["name"],
                    "url": service["url"],
                    "message": f"Start service using {service['name']}",
                }

            return {
                "type": "ERROR",
                "message": "Unknown government service.",
            }

        # ----------------------------
        # NONE
        # ----------------------------
        return {
            "type": "NONE",
            "message": ""
        }

