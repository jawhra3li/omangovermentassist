

"""
user_session.py

Stores the logged-in citizen
during the current Streamlit session.
"""

import streamlit as st


class UserSession:

    LOGGED_IN_KEY = "user_logged_in"
    CITIZEN_KEY = "logged_in_citizen"

    # =========================

    def login(self, citizen):

        st.session_state[self.LOGGED_IN_KEY] = True
        st.session_state[self.CITIZEN_KEY] = citizen

    # =========================

    def logout(self):

        st.session_state[self.LOGGED_IN_KEY] = False
        st.session_state[self.CITIZEN_KEY] = None

    # =========================

    def is_logged_in(self):

        return st.session_state.get(
            self.LOGGED_IN_KEY,
            False
        )

    # =========================

    def get_user(self):

        return st.session_state.get(
            self.CITIZEN_KEY,
            None
        )


session = UserSession()