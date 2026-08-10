import streamlit as st

from user_session import session
from language import (
    t,
    get_language,
    set_language,
)


def render_sidebar():

    # =====================================================
    # INITIALIZE MODE
    # =====================================================

    if "app_mode" not in st.session_state:
        st.session_state["app_mode"] = "guest"

    app_mode = st.session_state["app_mode"]
    current_language = get_language()

    with st.sidebar:

        # =================================================
        # HEADER
        # =================================================

        st.markdown("### 🇴🇲 Oman Government AI")

        st.caption(
            t("app_subtitle")
        )

        st.divider()

        # =================================================
        # LANGUAGE
        # =================================================

        st.caption(
            f"🌐 {t('language')}"
        )

        language_text = (
            "English"
            if current_language == "ar"
            else "العربية"
        )

        if st.button(
            language_text,
            use_container_width=True,
            key="language_switch",
        ):

            if current_language == "ar":
                set_language("en")
            else:
                set_language("ar")

            st.rerun()

        st.divider()

        # =================================================
        # GOVERNMENT MINISTRIES
        # =================================================

        st.markdown(
            f"**🏛️ {t('government_ministries')}**"
        )

        ministries = [
            ("🏥", t("health")),
            ("🏢", t("commerce")),
            ("👷", t("labour")),
            ("🏠", t("housing")),
            ("🚓", t("rop")),
            ("🌐", t("transport")),
        ]

        for icon, name in ministries:

            st.caption(
                f"{icon}  {name}"
            )

        st.divider()

        # =================================================
        # GUEST MODE
        # =================================================

        if app_mode == "guest":

            # ---------------------------------------------
            # Guest status
            # ---------------------------------------------

            st.success(
                f"👤 {t('guest_mode')}"
            )

            st.caption(
                "General government information only"
                if current_language == "en"
                else
                "معلومات حكومية عامة فقط"
            )

            # ---------------------------------------------
            # GO TO GOVERNMENT SERVICES
            # ---------------------------------------------

            if st.button(
                f"🔐 {t('government_services')}",
                type="primary",
                use_container_width=True,
                key="government_services_button",
            ):

                st.session_state["app_mode"] = "services"

                st.session_state["messages"] = []

                st.session_state.pop(
                    "ui_action",
                    None
                )

                st.session_state.pop(
                    "workflow",
                    None
                )

                st.rerun()

            st.caption(
                "Login with your Civil ID to access personal services."
                if current_language == "en"
                else
                "سجّل الدخول باستخدام الرقم المدني للوصول إلى خدماتك الشخصية."
            )

            # =================================================
            # END GUEST MODE
            # =================================================

            return

        # =================================================
        # GOVERNMENT SERVICES MODE
        # =================================================

        # IMPORTANT:
        # This section is controlled by app_mode,
        # NOT session.is_logged_in().
        # This fixes the Guest -> Services navigation.

        st.markdown(
            f"**🔐 {t('government_services')}**"
        )

        # =================================================
        # LOGGED-IN USER
        # =================================================

        if session.is_logged_in():

            citizen = session.get_user()

            if citizen:

                full_name = (
                    citizen.get("full_name", "")
                    or "N/A"
                )

                civil_id = (
                    citizen.get("civil_id", "")
                    or ""
                )

                governorate = (
                    citizen.get("governorate", "")
                    or ""
                )

                # -----------------------------------------
                # USER INFORMATION
                # -----------------------------------------

                st.info(
                    f"👤 **{full_name}**\n\n"
                    f"🪪 {civil_id}\n\n"
                    f"📍 {governorate}"
                )

                st.success(
                    f"🟢 {t('account_active')}"
                )

            # =================================================
            # CURRENT MODE
            # =================================================

            st.caption(
                f"🔐 {t('government_services')}"
            )

            st.caption(
                "Personal Services"
                if current_language == "en"
                else
                "الخدمات الشخصية"
            )

            # =================================================
            # SWITCH TO GUEST
            # =================================================

            if st.button(
                f"💬 {t('switch_guest')}",
                use_container_width=True,
                key="switch_guest_mode",
            ):

                st.session_state["app_mode"] = "guest"

                st.session_state["messages"] = []

                st.session_state.pop(
                    "ui_action",
                    None
                )

                st.session_state.pop(
                    "workflow",
                    None
                )

                st.rerun()

            # =================================================
            # LOGOUT
            # =================================================

            if st.button(
                f"🚪 {t('logout')}",
                use_container_width=True,
                key="logout_button",
            ):

                session.logout()

                st.session_state["messages"] = []

                st.session_state["app_mode"] = "guest"

                st.session_state.pop(
                    "ui_action",
                    None
                )

                st.session_state.pop(
                    "workflow",
                    None
                )

                st.rerun()

        else:

            # =================================================
            # NOT LOGGED IN
            # =================================================

            st.info(
                "🔐 "
                + (
                    "Please login to access personal services."
                    if current_language == "en"
                    else
                    "يرجى تسجيل الدخول للوصول إلى الخدمات الشخصية."
                )
            )

            # Login screen is handled by chat.py


