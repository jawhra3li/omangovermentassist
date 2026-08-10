
import time
import streamlit as st

from agent import run_agent
from ui.action_handler import handle_ui_action
from ui.dashboard import render_dashboard

from cards import (
    appointment_card,
    business_card,
    work_permit_card,
    property_card,
    vehicle_card,
    license_card,
)

from tools.login_tool import login
from user_session import session

from language import t


# =========================================================
# PROTECTED GOVERNMENT ACTIONS
# =========================================================

PROTECTED_ACTIONS = [
    # Appointments
    "BOOK_APPOINTMENT",
    "CANCEL_APPOINTMENT",
    "RESCHEDULE_APPOINTMENT",
    "VIEW_APPOINTMENTS",

    # Businesses
    "CREATE_BUSINESS",
    "RENEW_BUSINESS",
    "CANCEL_BUSINESS",
    "VIEW_BUSINESSES",

    # Work Permits
    "CREATE_WORK_PERMIT",
    "RENEW_WORK_PERMIT",
    "CANCEL_WORK_PERMIT",
    "VIEW_WORK_PERMITS",

    # Properties
    "VIEW_PROPERTIES",
    "TRANSFER_PROPERTY",
    "ISSUE_TITLE_DEED",
    "PROPERTY_DETAILS",

    # Vehicles
    "VIEW_VEHICLES",
    "REGISTER_VEHICLE",

    # License
    "VIEW_LICENSE",
    "RENEW_LICENSE",
]


# =========================================================
# GUEST PROTECTED INTENT
# =========================================================

def is_protected_guest_request(question):

    q = question.lower()

    keywords = [

        # =================================================
        # Arabic
        # =================================================

        "احجز لي موعد",
        "احجز موعد",
        "حجز موعد",
        "موعد لي",
        "الغ موعد",
        "الغى موعد",
        "إلغاء موعد",
        "الغ الموعد",
        "الغى الموعد",
        "إلغاء الموعد",
        "غير موعد",
        "تغيير موعد",
        "غير الموعد",
        "تغيير الموعد",
        "مواعيدي",
        "موعدي",

        "اعرض مركباتي",
        "سياراتي",
        "مركباتي",

        "اعرض ممتلكاتي",
        "ممتلكاتي",
        "عقاراتي",

        "رخصتي",
        "رخصة القيادة",

        "سجل تجاري",
        "سجلي التجاري",
        "تجديد السجل",

        "تصريح العمل",
        "تصاريح العمل",

        # =================================================
        # English
        # =================================================

        "book appointment",
        "cancel appointment",
        "reschedule appointment",
        "my appointments",

        "my vehicles",
        "my properties",

        "my business",
        "my businesses",

        "work permit",
        "driving license",
    ]

    return any(
        keyword in q
        for keyword in keywords
    )


# =========================================================
# LOGIN
# =========================================================

def render_login():

    st.title(
        f"🔐 {t('government_services')}"
    )

    st.info(
        t("login_message")
    )

    civil_id = st.text_input(

        t("civil_id"),

        max_chars=8,

        placeholder=t(
            "civil_id_placeholder"
        ),

        key="civil_id_input",
    )

    if st.button(

        f"🔐 {t('login')}",

        type="primary",

        use_container_width=True,
    ):

        # =================================================
        # Empty Civil ID
        # =================================================

        if not civil_id:

            st.error(
                t("enter_civil_id")
            )

            return

        # =================================================
        # Invalid Civil ID
        # =================================================

        if (
            not civil_id.isdigit()
            or len(civil_id) != 8
        ):

            st.error(
                t("invalid_civil_id")
            )

            return

        # =================================================
        # Login
        # =================================================

        result = login(
            civil_id
        )

        if result["success"]:

            session.login(
                result["citizen"]
            )

            st.session_state["messages"] = []

            st.success(
                t("login_success")
            )

            st.rerun()

        else:

            st.error(
                result["message"]
            )


# =========================================================
# MAIN CHAT
# =========================================================

def render_chat():

    # =====================================================
    # Default Mode
    # =====================================================

    if "app_mode" not in st.session_state:

        st.session_state["app_mode"] = "guest"

    # =====================================================
    # GUEST MODE
    # =====================================================

    if (
        st.session_state["app_mode"]
        == "guest"
    ):

        render_guest_chat()

        return

    # =====================================================
    # GOVERNMENT SERVICES MODE
    # =====================================================

    if (
        st.session_state["app_mode"]
        == "services"
    ):

        # -------------------------------------------------
        # Login Required
        # -------------------------------------------------

        if not session.is_logged_in():

            render_login()

            return

        # -------------------------------------------------
        # Logged In
        # -------------------------------------------------

        render_services_chat()

        return


# =========================================================
# GUEST CHAT
# =========================================================

def render_guest_chat():

    st.title(
        f"💬 {t('assistant_title')}"
    )

    st.caption(
        t('guest_mode_description')
    )

    # =====================================================
    # Messages
    # =====================================================

    if "messages" not in st.session_state:

        st.session_state.messages = []

    # =====================================================
    # Display Previous Messages
    # =====================================================

    for message_index, msg in enumerate(
        st.session_state.messages
    ):

        with st.chat_message(
            msg["role"]
        ):

            if (
                msg["role"] == "assistant"
                and "result" in msg
            ):

                result = msg["result"]

                render_execution(

                    result.get(
                        "execution",
                        {}
                    ),

                    result["answer"],

                    result.get(
                        "sources",
                        []
                    ),

                    key_prefix=(
                        f"message_{message_index}"
                    )
                )

            else:

                st.markdown(
                    msg["content"]
                )

    # =====================================================
    # Chat Input
    # =====================================================

    question = st.chat_input(
        t("guest_chat_placeholder")
    )

    if not question:

        return

    # =====================================================
    # User Message
    # =====================================================

    st.session_state.messages.append({

        "role": "user",

        "content": question
    })

    with st.chat_message("user"):

        st.markdown(
            question
        )

    # =====================================================
    # Guest Protection
    # =====================================================

    if is_protected_guest_request(
        question
    ):

        with st.chat_message(
            "assistant"
        ):

            answer = (

                "🔐 هذه الخدمة تتطلب تسجيل الدخول.\n\n"
                "يرجى اختيار **الخدمات الحكومية** "
                "من القائمة الجانبية وتسجيل الدخول "
                "باستخدام الرقم المدني."

                if t("login") == "تسجيل الدخول"

                else

                "🔐 This service requires login.\n\n"
                "Please select **Government Services** "
                "from the sidebar and login with your Civil ID."
            )

            st.info(
                answer
            )

        st.session_state.messages.append({

            "role": "assistant",

            "content": answer,

            "result": {

                "answer": answer,

                "execution": {
                    "type": "NONE"
                },

                "sources": []
            }
        })

        return

    # =====================================================
    # Run AI Agent
    # =====================================================

    with st.chat_message(
        "assistant"
    ):

        placeholder = st.empty()

        with st.spinner(
            t("thinking")
        ):

            result = run_agent(
                question
            )

        execution = result.get(
            "execution",
            {}
        )

        action = execution.get(
            "type"
        )

        # =================================================
        # Extra Protection
        # =================================================

        if action in PROTECTED_ACTIONS:

            placeholder.empty()

            answer = (

                "🔐 هذه الخدمة الحكومية تتطلب تسجيل الدخول.\n\n"
                "يرجى اختيار **الخدمات الحكومية** "
                "من القائمة الجانبية وتسجيل الدخول "
                "باستخدام الرقم المدني."

                if t("login") == "تسجيل الدخول"

                else

                "🔐 This government service requires login.\n\n"
                "Please select **Government Services** "
                "from the sidebar and login with your Civil ID."
            )

            st.warning(
                answer
            )

            result["answer"] = answer

            result["execution"] = {
                "type": "NONE"
            }

        else:

            # =============================================
            # Streaming Response
            # =============================================

            text = ""

            for word in result[
                "answer"
            ].split():

                text += word + " "

                placeholder.markdown(
                    text + "▌"
                )

                time.sleep(
                    0.02
                )

            placeholder.markdown(
                result["answer"]
            )

            # =============================================
            # Sources
            # =============================================

            if result.get(
                "sources"
            ):

                render_sources(
                    result["sources"]
                )

    # =====================================================
    # Save Assistant Response
    # =====================================================

    st.session_state.messages.append({

        "role": "assistant",

        "content": result["answer"],

        "result": result
    })


# =========================================================
# SERVICES CHAT
# =========================================================

def render_services_chat():

    st.title(
        f"🇴🇲 {t('assistant_title')}"
    )

    # =====================================================
    # UI ACTION FEEDBACK
    # =====================================================

    if "action_feedback" in st.session_state:

        feedback = st.session_state.pop(
            "action_feedback"
        )

        feedback_type = feedback.get(
            "type",
            "success"
        )

        feedback_message = feedback.get(
            "message",
            ""
        )

        if feedback_type == "error":

            st.error(
                f"❌ {feedback_message}"
            )

        elif feedback_type == "info":

            st.info(
                feedback_message
            )

        else:

            st.success(
                feedback_message
            )

    # =====================================================
    # Dashboard
    # =====================================================

    render_dashboard()

    # =====================================================
    # Messages
    # =====================================================

    if "messages" not in st.session_state:

        st.session_state.messages = []

    # =====================================================
    # Execute UI Action
    # =====================================================

    if "ui_action" in st.session_state:

        action = st.session_state.pop(
            "ui_action"
        )

        result = handle_ui_action(
            action
        )

        if result:

            action_type = result.get(
                "type",
                "NONE"
            )

            # ---------------------------------------------
            # Error
            # ---------------------------------------------

            if action_type == "ERROR":

                st.session_state[
                    "action_feedback"
                ] = {

                    "type": "error",

                    "message": result.get(
                        "message",
                        t("action_error")
                    )
                }

                st.rerun()

                return

            # ---------------------------------------------
            # CANCEL APPOINTMENT
            # ---------------------------------------------

            if action_type == "CANCEL_APPOINTMENT":

                st.session_state[
                    "action_feedback"
                ] = {

                    "type": "success",

                    "message": (
                        "✅ تم إلغاء الموعد بنجاح."
                        if t("login") == "تسجيل الدخول"
                        else
                        "✅ Appointment cancelled successfully."
                    )
                }

                st.rerun()

                return

            # ---------------------------------------------
            # RESCHEDULE / CHANGE REQUEST
            # ---------------------------------------------

            if action_type == "CHANGE_REQUEST":

                st.session_state[
                    "action_feedback"
                ] = {

                    "type": "success",

                    "message": (
                        "🔄 تم إرسال طلب تغيير الموعد بنجاح."
                        if t("login") == "تسجيل الدخول"
                        else
                        "🔄 Appointment change request submitted successfully."
                    )
                }

                st.rerun()

                return

            # ---------------------------------------------
            # BOOK APPOINTMENT
            # ---------------------------------------------

            if action_type == "BOOK_APPOINTMENT":

                st.session_state[
                    "action_feedback"
                ] = {

                    "type": "success",

                    "message": (
                        "✅ تم حجز الموعد بنجاح."
                        if t("login") == "تسجيل الدخول"
                        else
                        "✅ Appointment booked successfully."
                    )
                }

                st.rerun()

                return

            # ---------------------------------------------
            # Other Successful Actions
            # ---------------------------------------------

            st.session_state[
                "action_feedback"
            ] = {

                "type": "success",

                "message": result.get(
                    "message",
                    "Action completed successfully."
                )
            }

            st.rerun()

            return

    # =====================================================
    # Display Previous Messages
    # =====================================================

    for message_index, msg in enumerate(
        st.session_state.messages
    ):

        with st.chat_message(
            msg["role"]
        ):

            if (
                msg["role"] == "assistant"
                and "result" in msg
            ):

                result = msg["result"]

                render_execution(

                    result.get(
                        "execution",
                        {}
                    ),

                    result["answer"],

                    result.get(
                        "sources",
                        []
                    ),

                    key_prefix=(
                        f"message_{message_index}"
                    )
                )

            else:

                st.markdown(
                    msg["content"]
                )

    # =====================================================
    # Chat Input
    # =====================================================

    question = st.chat_input(
        t("services_chat_placeholder")
    )

    if not question:

        return

    # =====================================================
    # User Message
    # =====================================================

    st.session_state.messages.append({

        "role": "user",

        "content": question
    })

    with st.chat_message("user"):

        st.markdown(
            question
        )

    # =====================================================
    # Assistant
    # =====================================================

    with st.chat_message(
        "assistant"
    ):

        placeholder = st.empty()

        with st.spinner(
            t("thinking")
        ):

            result = run_agent(
                question
            )

        execution = result.get(
            "execution",
            {}
        )

        action = execution.get(
            "type"
        )

        # =================================================
        # Card / Action Responses
        # =================================================

        if action in [

            "VIEW_APPOINTMENTS",

            "VIEW_BUSINESSES",

            "VIEW_WORK_PERMITS",

            "VIEW_PROPERTIES",

            "VIEW_VEHICLES",

            "VIEW_LICENSE",

            "CREATE_BUSINESS",

            "REGISTER_VEHICLE",

            "RENEW_WORK_PERMIT",

            "RENEW_LICENSE",

            "BOOK_APPOINTMENT",

            "CANCEL_APPOINTMENT",

            "RESCHEDULE_APPOINTMENT",

        ]:

            placeholder.empty()

            render_execution(

                execution,

                result["answer"],

                result.get(
                    "sources",
                    []
                ),

                key_prefix=(
                    f"message_{len(st.session_state.messages)}"
                )
            )

        # =================================================
        # CHANGE REQUEST
        # =================================================

        elif action == "CHANGE_REQUEST":

            placeholder.empty()

            st.success(
                "🔄 تم إرسال طلب تغيير الموعد بنجاح."
                if t("login") == "تسجيل الدخول"
                else
                "🔄 Appointment change request submitted successfully."
            )

            st.info(
                result["answer"]
            )

        # =================================================
        # Streaming Text
        # =================================================

        else:

            text = ""

            for word in result[
                "answer"
            ].split():

                text += word + " "

                placeholder.markdown(
                    text + "▌"
                )

                time.sleep(
                    0.02
                )

            placeholder.markdown(
                result["answer"]
            )

            # =============================================
            # Sources
            # =============================================

            if result.get(
                "sources"
            ):

                render_sources(
                    result["sources"]
                )

    # =====================================================
    # Save Conversation
    # =====================================================

    st.session_state.messages.append({

        "role": "assistant",

        "content": result["answer"],

        "result": result
    })


# =========================================================
# SOURCES
# =========================================================

def render_sources(
    sources
):

    st.divider()

    st.markdown(
        f"### 📄 {t('sources')}"
    )

    for source in sources:

        st.caption(
            f"📄 {source['source']} "
            f"({t('page')} {source['page']})"
        )


# =========================================================
# RENDER CARDS
# =========================================================

def render_execution(
    execution,
    default_answer,
    sources=None,
    key_prefix=""
):

    action = execution.get(
        "type"
    )

    # =====================================================
    # Appointments
    # =====================================================

    if action == "VIEW_APPOINTMENTS":

        for appointment_index, appt in enumerate(
            execution.get(
                "appointments",
                []
            )
        ):

            appointment_card(
                appt,
                key_prefix=(
                    f"{key_prefix}_appointment_{appointment_index}"
                )
            )

        return

    # =====================================================
    # CANCEL APPOINTMENT
    # =====================================================

    if action == "CANCEL_APPOINTMENT":

        st.success(
            "✅ تم إلغاء الموعد بنجاح."
            if t("login") == "تسجيل الدخول"
            else
            "✅ Appointment cancelled successfully."
        )

        return

    # =====================================================
    # RESCHEDULE APPOINTMENT
    # =====================================================

    if action == "RESCHEDULE_APPOINTMENT":

        st.info(
            default_answer
        )

        return

    # =====================================================
    # CHANGE REQUEST
    # =====================================================

    if action == "CHANGE_REQUEST":

        st.success(
            "🔄 تم إرسال طلب تغيير الموعد بنجاح."
            if t("login") == "تسجيل الدخول"
            else
            "🔄 Appointment change request submitted successfully."
        )

        st.info(
            default_answer
        )

        return

    # =====================================================
    # Businesses
    # =====================================================

    if action == "VIEW_BUSINESSES":

        for business in execution.get(
            "businesses",
            []
        ):

            business_card(
                business
            )

        return

    # =====================================================
    # Work Permits
    # =====================================================

    if action == "VIEW_WORK_PERMITS":

        for permit in execution.get(
            "permits",
            []
        ):

            work_permit_card(
                permit
            )

        return

    # =====================================================
    # Properties
    # =====================================================

    if action == "VIEW_PROPERTIES":

        for prop in execution.get(
            "properties",
            []
        ):

            property_card(
                prop
            )

        return

    # =====================================================
    # Vehicles
    # =====================================================

    if action == "VIEW_VEHICLES":

        for vehicle in execution.get(
            "vehicles",
            []
        ):

            vehicle_card(
                vehicle
            )

        return

    # =====================================================
    # Driving License
    # =====================================================

    if action == "VIEW_LICENSE":

        for lic in execution.get(
            "licenses",
            []
        ):

            license_card(
                lic
            )

        return

    # =====================================================
    # Create Business
    # =====================================================

    if action == "CREATE_BUSINESS":

        business = execution.get(
            "business"
        )

        if business:

            business_card(
                business
            )

            st.success(
                "✅ تم إنشاء السجل التجاري بنجاح."
                if t("login") == "تسجيل الدخول"
                else
                "✅ Business created successfully."
            )

            return

    # =====================================================
    # Register Vehicle
    # =====================================================

    if action == "REGISTER_VEHICLE":

        vehicle = execution.get(
            "vehicle"
        )

        if vehicle:

            vehicle_card(
                vehicle
            )

            st.success(
                "✅ تم تسجيل المركبة بنجاح."
                if t("login") == "تسجيل الدخول"
                else
                "✅ Vehicle registered successfully."
            )

            return

    # =====================================================
    # Renew Work Permit
    # =====================================================

    if action == "RENEW_WORK_PERMIT":

        permit = execution.get(
            "permit"
        )

        if permit:

            work_permit_card(
                permit
            )

            st.success(
                "✅ تم تجديد تصريح العمل بنجاح."
                if t("login") == "تسجيل الدخول"
                else
                "✅ Work permit renewed."
            )

            return

    # =====================================================
    # Renew License
    # =====================================================

    if action == "RENEW_LICENSE":

        license_data = execution.get(
            "license"
        )

        if license_data:

            license_card(
                license_data
            )

            st.success(
                "✅ تم تجديد رخصة القيادة بنجاح."
                if t("login") == "تسجيل الدخول"
                else
                "✅ Driving license renewed."
            )

            return

    # =====================================================
    # Book Appointment
    # =====================================================

    if action == "BOOK_APPOINTMENT":

        appointment = execution.get(
            "appointment"
        )

        if appointment:

            appointment_card(
                appointment,
                key_prefix=key_prefix
            )

            st.success(
                "✅ تم حجز الموعد بنجاح."
                if t("login") == "تسجيل الدخول"
                else
                "✅ Appointment booked successfully."
            )

            return

    # =====================================================
    # Default Text
    # =====================================================

    st.markdown(
        default_answer
    )

    # =====================================================
    # Sources
    # =====================================================

    if sources:

        render_sources(
            sources
        )
