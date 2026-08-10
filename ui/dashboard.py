
import streamlit as st

from user_session import session
from language import t

from tools.business_tool import BusinessTool
from tools.labour_tool import LabourTool
from tools.housing_tool import HousingTool
from tools.rop_tool import ROPTool
from tools.appointment_tool import AppointmentTool


# =========================================================
# TOOLS
# =========================================================

business_tool = BusinessTool()
labour_tool = LabourTool()
housing_tool = HousingTool()
rop_tool = ROPTool()
appointment_tool = AppointmentTool()


# =========================================================
# DASHBOARD
# =========================================================

def render_dashboard():

    # =====================================================
    # LOGIN CHECK
    # =====================================================

    if not session.is_logged_in():
        return

    citizen = session.get_user()

    if not citizen:
        return

    civil_id = citizen.get("civil_id")

    # =====================================================
    # HEADER
    # =====================================================

    st.markdown(
        f"### 👋 {t('welcome')}"
    )

    st.caption(
        t("dashboard_subtitle")
    )

    # =====================================================
    # APPOINTMENT REQUEST STATUS
    # =====================================================

    status = appointment_tool.check_status(civil_id)

    if (
        status.get("success")
        and status.get("status") == "Approved"
    ):

        if t("approved") == "تمت الموافقة":

            st.success(
                "✅ تمت الموافقة على طلب تغيير الموعد "
                "من وزارة الصحة."
            )

        else:

            st.success(
                "✅ Your appointment change request has been "
                "approved by the Ministry of Health."
            )

        appointment_tool.clear_status(
            status["request_id"]
        )

    elif (
        status.get("success")
        and status.get("status") == "Pending"
    ):

        if t("pending") == "قيد المراجعة":

            st.warning(
                "⏳ طلب تغيير الموعد الخاص بك قيد المراجعة "
                "من وزارة الصحة."
            )

        else:

            st.warning(
                "⏳ Your appointment change request is currently "
                "under review by the Ministry of Health."
            )

    # =====================================================
    # CITIZEN INFORMATION
    # =====================================================

    st.markdown(
        f"### 👤 {t('citizen_information')}"
    )

    with st.container(border=True):

        col1, col2, col3 = st.columns(3)

        # -------------------------------------------------
        # NAME
        # -------------------------------------------------

        with col1:

            st.caption(
                t("name")
            )

            st.markdown(
                f"**{citizen.get('full_name', 'N/A')}**"
            )

        # -------------------------------------------------
        # CIVIL ID
        # -------------------------------------------------

        with col2:

            st.caption(
                t("civil_id")
            )

            st.markdown(
                f"**{citizen.get('civil_id', 'N/A')}**"
            )

        # -------------------------------------------------
        # GOVERNORATE
        # -------------------------------------------------

        with col3:

            st.caption(
                t("governorate")
            )

            st.markdown(
                f"**{citizen.get('governorate', 'N/A')}**"
            )

        st.markdown("")

        st.success(
            f"🟢 {t('account_active')}"
        )

    # =====================================================
    # GET SERVICES DATA
    # =====================================================

    appointments = appointment_tool.get_appointments(
        civil_id
    )

    businesses = business_tool.get_businesses(
        civil_id
    )

    permits = labour_tool.get_permits(
        civil_id
    )

    properties = housing_tool.get_properties(
        civil_id
    )

    vehicles = rop_tool.get_vehicles(
        civil_id
    )

    # =====================================================
    # SERVICES TITLE
    # =====================================================

    st.markdown(
        f"### 🏛️ {t('my_services')}"
    )

    st.caption(
        (
            "نظرة عامة على خدماتك الحكومية المسجلة"
            if t("total") == "الإجمالي"
            else
            "Overview of your registered government services"
        )
    )

    # =====================================================
    # SERVICE CARD HELPER
    # =====================================================

    def service_card(
        container,
        icon,
        title,
        value,
        description
    ):

        with container:

            with st.container(border=True):

                st.markdown(
                    f"### {icon} {title}"
                )

                st.metric(
                    t("total"),
                    value
                )

                st.caption(
                    description
                )

    # =====================================================
    # ROW 1
    # =====================================================

    col1, col2, col3 = st.columns(3)

    service_card(
        col1,
        "🏥",
        t("appointments"),
        len(appointments),
        t("healthcare_appointments")
    )

    service_card(
        col2,
        "🏢",
        t("businesses"),
        len(businesses),
        t("registered_businesses")
    )

    service_card(
        col3,
        "💼",
        t("work_permits"),
        len(permits),
        t("work_permits_desc")
    )

    # =====================================================
    # ROW 2
    # =====================================================

    col1, col2, col3 = st.columns(3)

    service_card(
        col1,
        "🏠",
        t("properties"),
        len(properties),
        t("registered_properties")
    )

    service_card(
        col2,
        "🚗",
        t("vehicles"),
        len(vehicles),
        t("registered_vehicles")
    )

    # =====================================================
    # DRIVING LICENSE
    # =====================================================

    with col3:

        with st.container(border=True):

            st.markdown(
                f"### 🪪 {t('driving_license')}"
            )

            st.metric(
                t("license_status"),
                t("active")
            )

            st.caption(
                t("license_status")
            )

    # =====================================================
    # QUICK ACCESS
    # =====================================================

    st.markdown(
        f"### ⚡ {t('quick_access')}"
    )

    st.caption(
        t("quick_access_subtitle")
    )

    # =====================================================
    # QUICK ACCESS BUTTONS
    # =====================================================

    col1, col2, col3 = st.columns(3)

    # -----------------------------------------------------
    # APPOINTMENTS
    # -----------------------------------------------------

    with col1:

        if st.button(
            f"🏥 {t('view_appointments')}",
            use_container_width=True,
            key="dashboard_view_appointments",
        ):

            st.session_state["ui_action"] = {
                "action": "VIEW_APPOINTMENTS"
            }

            st.rerun()

    # -----------------------------------------------------
    # VEHICLES
    # -----------------------------------------------------

    with col2:

        if st.button(
            f"🚗 {t('view_vehicles')}",
            use_container_width=True,
            key="dashboard_view_vehicles",
        ):

            st.session_state["ui_action"] = {
                "action": "VIEW_VEHICLES"
            }

            st.rerun()

    # -----------------------------------------------------
    # BUSINESSES
    # -----------------------------------------------------

    with col3:

        if st.button(
            f"🏢 {t('view_businesses')}",
            use_container_width=True,
            key="dashboard_view_businesses",
        ):

            st.session_state["ui_action"] = {
                "action": "VIEW_BUSINESSES"
            }

            st.rerun()

    # =====================================================
    # DIVIDER
    # =====================================================

    st.divider()

