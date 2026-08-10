import streamlit as st


# =====================================================
# SET ACTION
# =====================================================

def _set_action(action):
    """
    Store the UI action and trigger a rerun.
    The action will be executed by chat.py.
    """

    st.session_state["ui_action"] = action

    st.rerun()


# =====================================================
# ACTION BUTTONS
# =====================================================

def action_buttons(
    action_type,
    item_id,
    key_prefix=""
):

    # =====================================================
    # APPOINTMENT
    # =====================================================

    if action_type == "appointment":

        col1, col2, col3 = st.columns(3)

        # -----------------------------------------------
        # View
        # -----------------------------------------------

        with col1:

            if st.button(
                "👁 View",

                key=(
                    f"{key_prefix}_"
                    f"view_{action_type}_{item_id}"
                ),

                use_container_width=True,
            ):

                _set_action({
                    "action": "VIEW",
                    "type": action_type,
                    "id": item_id,
                })

        # -----------------------------------------------
        # Cancel
        # -----------------------------------------------

        with col2:

            if st.button(
                "❌ Cancel",

                key=(
                    f"{key_prefix}_"
                    f"cancel_appointment_{item_id}"
                ),

                use_container_width=True,
            ):

                _set_action({
                    "action": "CANCEL_APPOINTMENT",
                    "id": item_id,
                })

        # -----------------------------------------------
        # Reschedule
        # -----------------------------------------------

        with col3:

            if st.button(
                "🔄 Reschedule",

                key=(
                    f"{key_prefix}_"
                    f"reschedule_appointment_{item_id}"
                ),

                use_container_width=True,
            ):

                _set_action({
                    "action": "RESCHEDULE_APPOINTMENT",
                    "id": item_id,
                })

        return

    # =====================================================
    # OTHER SERVICES
    # =====================================================

    col1, col2, col3 = st.columns(3)

    # =====================================================
    # VIEW
    # =====================================================

    with col1:

        if st.button(
            "👁 View",

            key=(
                f"{key_prefix}_"
                f"view_{action_type}_{item_id}"
            ),

            use_container_width=True,
        ):

            _set_action({
                "action": "VIEW",
                "type": action_type,
                "id": item_id,
            })

    # =====================================================
    # SECOND ACTION
    # =====================================================

    with col2:

        # -------------------------------------------------
        # Business
        # -------------------------------------------------

        if action_type == "business":

            if st.button(
                "🔄 Renew",

                key=(
                    f"{key_prefix}_"
                    f"renew_business_{item_id}"
                ),

                use_container_width=True,
            ):

                _set_action({
                    "action": "RENEW_BUSINESS",
                    "id": item_id,
                })

        # -------------------------------------------------
        # Work Permit
        # -------------------------------------------------

        elif action_type == "permit":

            if st.button(
                "🔄 Renew",

                key=(
                    f"{key_prefix}_"
                    f"renew_permit_{item_id}"
                ),

                use_container_width=True,
            ):

                _set_action({
                    "action": "RENEW_WORK_PERMIT",
                    "id": item_id,
                })

        # -------------------------------------------------
        # Vehicle
        # -------------------------------------------------

        elif action_type == "vehicle":

            if st.button(
                "📄 Details",

                key=(
                    f"{key_prefix}_"
                    f"vehicle_details_{item_id}"
                ),

                use_container_width=True,
            ):

                _set_action({
                    "action": "VIEW_VEHICLE",
                    "id": item_id,
                })

        # -------------------------------------------------
        # Property
        # -------------------------------------------------

        elif action_type == "property":

            if st.button(
                "📑 Title Deed",

                key=(
                    f"{key_prefix}_"
                    f"title_deed_{item_id}"
                ),

                use_container_width=True,
            ):

                _set_action({
                    "action": "DOWNLOAD_DEED",
                    "id": item_id,
                })

        # -------------------------------------------------
        # License
        # -------------------------------------------------

        elif action_type == "license":

            if st.button(
                "📄 Download",

                key=(
                    f"{key_prefix}_"
                    f"download_license_{item_id}"
                ),

                use_container_width=True,
            ):

                _set_action({
                    "action": "DOWNLOAD_LICENSE",
                    "id": item_id,
                })

    # =====================================================
    # SHARE
    # =====================================================

    with col3:

        if st.button(
            "📤 Share",

            key=(
                f"{key_prefix}_"
                f"share_{action_type}_{item_id}"
            ),

            use_container_width=True,
        ):

            _set_action({
                "action": "SHARE",
                "type": action_type,
                "id": item_id,
            })