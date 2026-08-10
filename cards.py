
import streamlit as st
from ui.actions import action_buttons


# =====================================================
# Appointment Card
# =====================================================

def appointment_card(appt, key_prefix=""):

    status = appt.get("status", "")

    colors = {
        "Booked": "🟢",
        "Cancelled": "🔴",
        "Rescheduled": "🟡",
    }

    icon = colors.get(status, "⚪")

    with st.container(border=True):

        st.subheader(f"🏥 {appt['hospital']}")

        st.write(f"**Department:** {appt['department']}")
        st.write(f"📅 **Date:** {appt['date']}")
        st.write(f"🕒 **Time:** {appt['time']}")
        st.write(f"{icon} **Status:** {status}")

        st.divider()

        action_buttons(
            action_type="appointment",
            item_id=appt["appointment_id"],
            key_prefix=key_prefix
        )


# =====================================================
# Business Card
# =====================================================

def business_card(business):

    with st.container(border=True):

        st.subheader(f"🏢 {business['business_name']}")

        st.write(f"**Type:** {business['business_type']}")
        st.write(f"📍 Governorate: {business['governorate']}")
        st.write(f"📅 Expiry: {business['expiry_date']}")
        st.write(f"📌 Status: {business['status']}")

        st.divider()

        action_buttons(
            action_type="business",
            item_id=business["business_id"]
        )


# =====================================================
# Work Permit Card
# =====================================================

def work_permit_card(permit):

    with st.container(border=True):

        st.subheader(f"💼 {permit['job_title']}")

        st.write(f"Employer: {permit['employer']}")
        st.write(f"Permit No: {permit['permit_number']}")
        st.write(f"Issue Date: {permit['issue_date']}")
        st.write(f"Expiry Date: {permit['expiry_date']}")
        st.write(f"Status: {permit['status']}")

        st.divider()

        action_buttons(
            action_type="permit",
            item_id=permit["permit_id"]
        )


# =====================================================
# Property Card
# =====================================================

def property_card(prop):

    with st.container(border=True):

        st.subheader(f"🏠 Property #{prop['property_id']}")

        st.write(f"Type: {prop['property_type']}")
        st.write(f"Wilayat: {prop['wilayat']}")
        st.write(f"Area: {prop['area']} sqm")
        st.write(f"Deed Number: {prop['deed_number']}")
        st.write(f"Status: {prop['status']}")

        st.divider()

        action_buttons(
            action_type="property",
            item_id=prop["property_id"]
        )


# =====================================================
# Vehicle Card
# =====================================================

def vehicle_card(vehicle):

    with st.container(border=True):

        st.subheader(f"🚗 {vehicle['plate_number']}")

        st.write(f"Model: {vehicle['model']}")
        st.write(f"Year: {vehicle['year']}")
        st.write(f"Status: {vehicle['status']}")

        st.divider()

        action_buttons(
            action_type="vehicle",
            item_id=vehicle["vehicle_id"]
        )


# =====================================================
# Driving License Card
# =====================================================

def license_card(license_data):

    with st.container(border=True):

        st.subheader("🪪 Driving License")

        st.write(f"License No: {license_data['license_number']}")
        st.write(f"Category: {license_data['category']}")
        st.write(f"Issue Date: {license_data['issue_date']}")
        st.write(f"Expiry Date: {license_data['expiry_date']}")
        st.write(f"Status: {license_data['status']}")

        st.divider()

        action_buttons(
            action_type="license",
            item_id=license_data["license_number"]
        )
