from datetime import datetime, timedelta

from fastapi import APIRouter, Body

from database import get_connection

router = APIRouter()


# ==========================================================
# BOOK APPOINTMENT
# ==========================================================

@router.post("/appointment/book")
def book_appointment(data: dict = Body(...)):

    civil_id = data.get("civil_id")
    hospital = data.get("hospital")
    department = data.get("department", "General Clinic")

    # --------------------------------------
    # Validate Input
    # --------------------------------------

    if not civil_id:
        return {
            "success": False,
            "message": "Civil ID is required."
        }

    if not hospital:
        return {
            "success": False,
            "message": "Hospital is required."
        }

    # --------------------------------------
    # Generate Appointment
    # --------------------------------------

    appointment_datetime = datetime.now() + timedelta(days=3)

    appointment_date = appointment_datetime.strftime("%Y-%m-%d")
    appointment_time = "10:00 AM"

    # --------------------------------------
    # Database
    # --------------------------------------

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO appointments (
            civil_id,
            hospital,
            department,
            appointment_date,
            appointment_time,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        civil_id,
        hospital,
        department,
        appointment_date,
        appointment_time,
        "Booked"
    ))

    appointment_id = cursor.lastrowid

    conn.commit()
    conn.close()

    # --------------------------------------
    # Response
    # --------------------------------------

    return {
        "success": True,
        "message": "Appointment booked successfully.",
        "appointment_id": appointment_id,
        "civil_id": civil_id,
        "hospital": hospital,
        "department": department,
        "date": appointment_date,
        "time": appointment_time,
        "status": "Booked"
    }


# ==========================================================
# CANCEL APPOINTMENT
# ==========================================================

@router.post("/appointment/cancel")
def cancel_appointment(data: dict = Body(...)):

    appointment_id = data.get("appointment_id")
    civil_id = data.get("civil_id")

    # --------------------------------------
    # Validate Input
    # --------------------------------------

    if not appointment_id:
        return {
            "success": False,
            "message": "Appointment ID is required."
        }

    if not civil_id:
        return {
            "success": False,
            "message": "Civil ID is required."
        }

    # --------------------------------------
    # Database
    # --------------------------------------

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            appointment_id,
            status
        FROM appointments
        WHERE appointment_id=?
        AND civil_id=?
    """, (
        appointment_id,
        civil_id
    ))

    appointment = cursor.fetchone()

    if not appointment:
        conn.close()

        return {
            "success": False,
            "message": "Appointment not found."
        }

    # --------------------------------------
    # Already Cancelled
    # --------------------------------------

    if appointment[1] == "Cancelled":
        conn.close()

        return {
            "success": False,
            "message": "Appointment is already cancelled."
        }

    # --------------------------------------
    # Cancel
    # --------------------------------------

    cursor.execute("""
        UPDATE appointments
        SET status='Cancelled'
        WHERE appointment_id=?
        AND civil_id=?
    """, (
        appointment_id,
        civil_id
    ))

    conn.commit()
    conn.close()

    return {
        "success": True,
        "message": "Appointment cancelled successfully.",
        "appointment_id": appointment_id,
        "status": "Cancelled"
    }


# ==========================================================
# CREATE APPOINTMENT CHANGE REQUEST
# ==========================================================

@router.post("/appointment/change-request")
def create_change_request(data: dict = Body(...)):

    appointment_id = data.get("appointment_id")
    civil_id = data.get("civil_id")
    request_type = data.get("request_type", "CHANGE")

    # --------------------------------------
    # Validate Input
    # --------------------------------------

    if not appointment_id:
        return {
            "success": False,
            "message": "Appointment ID is required."
        }

    if not civil_id:
        return {
            "success": False,
            "message": "Civil ID is required."
        }

    # --------------------------------------
    # Check Appointment
    # --------------------------------------

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            appointment_id,
            hospital,
            department,
            appointment_date,
            appointment_time,
            status
        FROM appointments
        WHERE appointment_id=?
        AND civil_id=?
    """, (
        appointment_id,
        civil_id
    ))

    appointment = cursor.fetchone()

    if not appointment:
        conn.close()

        return {
            "success": False,
            "message": "Appointment not found."
        }

    # --------------------------------------
    # Cannot Reschedule Cancelled Appointment
    # --------------------------------------

    if appointment[5] == "Cancelled":
        conn.close()

        return {
            "success": False,
            "message": "Cancelled appointments cannot be rescheduled."
        }

    # --------------------------------------
    # Check Existing Pending Request
    # --------------------------------------

    cursor.execute("""
        SELECT request_id
        FROM appointment_requests
        WHERE appointment_id=?
        AND civil_id=?
        AND status='Pending'
        LIMIT 1
    """, (
        appointment_id,
        civil_id
    ))

    existing_request = cursor.fetchone()

    if existing_request:
        conn.close()

        return {
            "success": False,
            "message": "A change request is already pending.",
            "request_id": existing_request[0]
        }

    # --------------------------------------
    # Create Request
    # --------------------------------------

    request_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO appointment_requests (
            appointment_id,
            civil_id,
            request_type,
            request_date,
            status,
            notes
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        appointment_id,
        civil_id,
        request_type,
        request_date,
        "Pending",
        "Appointment change requested by citizen."
    ))

    request_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return {
        "success": True,
        "message": "Appointment change request submitted successfully.",
        "request_id": request_id,
        "appointment_id": appointment_id,
        "status": "Pending"
    }


# ==========================================================
# GET LATEST REQUEST STATUS
# Citizen
# ==========================================================

@router.get("/appointment/status/{civil_id}")
def appointment_status(civil_id: str):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            request_id,
            appointment_id,
            status
        FROM appointment_requests
        WHERE civil_id=?
        ORDER BY request_id DESC
        LIMIT 1
    """, (
        civil_id,
    ))

    row = cursor.fetchone()

    conn.close()

    if not row:
        return {
            "success": False
        }

    return {
        "success": True,
        "request_id": row[0],
        "appointment_id": row[1],
        "status": row[2]
    }


# ==========================================================
# GET ALL APPOINTMENT REQUESTS
# Ministry
# ==========================================================

@router.get("/appointment/requests")
def get_requests():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            request_id,
            appointment_id,
            civil_id,
            request_type,
            request_date,
            status
        FROM appointment_requests
        ORDER BY request_id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    requests = []

    for row in rows:

        requests.append({
            "request_id": row[0],
            "appointment_id": row[1],
            "civil_id": row[2],
            "request_type": row[3],
            "request_date": row[4],
            "status": row[5]
        })

    return requests



# ==========================================================
# APPROVE APPOINTMENT CHANGE REQUEST
# Ministry
# ==========================================================

from fastapi import Query


@router.post("/appointment/approve/{request_id}")
def approve_request(
    request_id: int,
    new_date: str = Query(..., description="New appointment date (YYYY-MM-DD)"),
    new_time: str = Query(..., description="New appointment time (e.g. 11:30 AM)")
):

    conn = get_connection()
    cursor = conn.cursor()

    # --------------------------------------
    # Validate Date
    # --------------------------------------

    try:
        datetime.strptime(new_date, "%Y-%m-%d")
    except ValueError:
        conn.close()

        return {
            "success": False,
            "message": "Invalid date format. Use YYYY-MM-DD."
        }

    # --------------------------------------
    # Validate Time
    # --------------------------------------

    try:
        datetime.strptime(new_time, "%I:%M %p")
    except ValueError:
        conn.close()

        return {
            "success": False,
            "message": "Invalid time format. Use format like 11:30 AM."
        }

    # --------------------------------------
    # Find Request
    # --------------------------------------

    cursor.execute("""
        SELECT
            request_id,
            appointment_id,
            civil_id,
            status
        FROM appointment_requests
        WHERE request_id=?
    """, (
        request_id,
    ))

    request = cursor.fetchone()

    if not request:
        conn.close()

        return {
            "success": False,
            "message": "Request not found."
        }

    appointment_id = request[1]
    civil_id = request[2]
    request_status = request[3]

    # --------------------------------------
    # Check Request Status
    # --------------------------------------

    if request_status != "Pending":
        conn.close()

        return {
            "success": False,
            "message": f"Request is already {request_status}."
        }

    # --------------------------------------
    # Check Appointment
    # --------------------------------------

    cursor.execute("""
        SELECT
            appointment_id,
            hospital,
            department,
            appointment_date,
            appointment_time
        FROM appointments
        WHERE appointment_id=?
        AND civil_id=?
    """, (
        appointment_id,
        civil_id
    ))

    appointment = cursor.fetchone()

    if not appointment:
        conn.close()

        return {
            "success": False,
            "message": "Appointment not found."
        }

    # --------------------------------------
    # Update Appointment
    # Ministry chooses the new date/time
    # --------------------------------------

    cursor.execute("""
        UPDATE appointments
        SET
            appointment_date=?,
            appointment_time=?,
            status='Rescheduled'
        WHERE appointment_id=?
        AND civil_id=?
    """, (
        new_date,
        new_time,
        appointment_id,
        civil_id
    ))

    # --------------------------------------
    # Update Request
    # --------------------------------------

    cursor.execute("""
        UPDATE appointment_requests
        SET status='Approved'
        WHERE request_id=?
    """, (
        request_id,
    ))

    # --------------------------------------
    # Create Notification
    # --------------------------------------

    notification_title = "Appointment Rescheduled"

    notification_message = (
        f"Your appointment #{appointment_id} at "
        f"{appointment[1]} has been rescheduled successfully. "
        f"New date: {new_date}, New time: {new_time}."
    )

    created_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute("""
        INSERT INTO notifications (
            civil_id,
            title,
            message,
            created_at,
            is_read
        )
        VALUES (?, ?, ?, ?, 0)
    """, (
        civil_id,
        notification_title,
        notification_message,
        created_at
    ))

    conn.commit()
    conn.close()

    # --------------------------------------
    # Response
    # --------------------------------------

    return {
        "success": True,
        "request_id": request_id,
        "appointment_id": appointment_id,
        "new_date": new_date,
        "new_time": new_time,
        "status": "Approved",
        "notification": True
    }





# ==========================================================
# CLEAR REQUEST STATUS
# ==========================================================

@router.post("/appointment/clear-status/{request_id}")
def clear_status(request_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM appointment_requests
        WHERE request_id=?
    """, (
        request_id,
    ))

    deleted = cursor.rowcount

    conn.commit()
    conn.close()

    if deleted == 0:
        return {
            "success": False,
            "message": "Request not found."
        }

    return {
        "success": True,
        "message": "Request status cleared."
    }


# ==========================================================
# GET CITIZEN APPOINTMENTS
# ==========================================================

@router.get("/appointments/{civil_id}")
def get_appointments(civil_id: str):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            appointment_id,
            hospital,
            department,
            appointment_date,
            appointment_time,
            status
        FROM appointments
        WHERE civil_id=?
        ORDER BY appointment_date
    """, (
        civil_id,
    ))

    rows = cursor.fetchall()

    conn.close()

    appointments = []

    for row in rows:

        appointments.append({
            "appointment_id": row[0],
            "hospital": row[1],
            "department": row[2],
            "date": row[3],
            "time": row[4],
            "status": row[5]
        })

    return appointments



