"""
login_tool.py

Handles citizen login.
"""

from tools.citizen_lookup import lookup
from user_session import session


def login(civil_id):

    citizen = lookup.find_by_civil_id(civil_id)

    if citizen is None:

        return {
            "success": False,
            "message": "Civil ID not found."
        }

    session.login(citizen)

    return {
        "success": True,
        "message": f"Welcome {citizen['full_name']}",
        "citizen": citizen
    }

