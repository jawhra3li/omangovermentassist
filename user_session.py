"""
user_session.py

Stores the logged-in citizen
during the current session.
"""


class UserSession:

    def __init__(self):

        self.logged_in = False
        self.citizen = None

    # =========================

    def login(self, citizen):

        self.logged_in = True
        self.citizen = citizen

    # =========================

    def logout(self):

        self.logged_in = False
        self.citizen = None

    # =========================

    def is_logged_in(self):

        return self.logged_in

    # =========================

    def get_user(self):

        return self.citizen


session = UserSession()
