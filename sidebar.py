
import streamlit as st

from user_session import session
from language import (
    t,
    get_language,
    set_language,
)


def render_sidebar():

    with st.sidebar:

        # =================================================
        # HEADER
        # =================================================

        st.markdown(
            """
            <div style="
                font-size: 1.45rem;
                font-weight: 750;
                margin-bottom: 4px;
            ">
                🇴🇲 Oman Government AI
            </div>
            """,
            unsafe_allow_html=True
        )

        st.caption(
            t("app_subtitle")
        )

        st.divider()

        # =================================================
        # LANGUAGE
        # =================================================

        current_language = get_language()

        if current_language == "ar":

            language_label = "🌐 English"

        else:

            language_label = "🌐 العربية"

        if st.button(
            language_label,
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
            f"### 🏛️ {t('government_ministries')}"
        )

        st.write(f"🏥 {t('health')}")
        st.write(f"🏢 {t('commerce')}")
        st.write(f"👷 {t('labour')}")
        st.write(f"🏠 {t('housing')}")
        st.write(f"🚓 {t('rop')}")
        st.write(f"🌐 {t('transport')}")

        st.divider()

        # =================================================
        # LOGGED-IN USER
        # =================================================

        if session.is_logged_in():

            citizen = session.get_user()

            st.success(
                f"🔐 {t('government_services')}"
            )

            if citizen:

                st.caption(
                    f"👤 {t('name')}: "
                    f"{citizen.get('full_name', '')}"
                )

                st.caption(
                    f"🪪 {t('civil_id')}: "
                    f"{citizen.get('civil_id', '')}"
                )

                st.caption(
                    f"📍 {t('governorate')}: "
                    f"{citizen.get('governorate', '')}"
                )

                st.markdown(
                    f"""
                    <div style="
                        margin-top: 10px;
                        padding: 8px 12px;
                        border-radius: 10px;
                        background: rgba(78,159,117,0.18);
                        color: #9FE0B7;
                        font-weight: 600;
                        font-size: 0.85rem;
                    ">
                        🟢 {t('account_active')}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.divider()

            # =================================================
            # CURRENT MODE
            # =================================================

            st.caption(
                t("current_mode")
            )

            st.success(
                f"🔐 {t('government_services')}"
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

        # =================================================
        # GUEST USER
        # =================================================

        else:

            st.success(
                f"👤 {t('guest_mode')}"
            )

            st.caption(
                "General government information only"
                if get_language() == "en"
                else "معلومات حكومية عامة فقط"
            )

            if st.button(
                f"🔐 {t('government_services')}",
                use_container_width=True,
                key="government_services_button",
            ):

                st.session_state["app_mode"] = "services"

                st.session_state["messages"] = []

                st.rerun()

            st.caption(
                "Login with your Civil ID to access personal services."
                if get_language() == "en"
                else "سجّل الدخول باستخدام الرقم المدني للوصول إلى خدماتك الشخصية."
            )
