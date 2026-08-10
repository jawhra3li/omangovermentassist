
"""
command_processor.py

Handles deterministic commands before
sending questions to the AI Router.
"""

import re


class CommandProcessor:

    def __init__(self):
        pass

    # =====================================
    # Detect Login
    # =====================================

    def detect_login(self, question):

        q = question.lower().strip()

        # English

        if "login" in q:
            match = re.search(r"\d{8}", q)
            if match:
                return match.group()

        # Arabic

        if "رقمي المدني" in question:
            match = re.search(r"\d{8}", question)
            if match:
                return match.group()

        if "سجل دخولي" in question:
            match = re.search(r"\d{8}", question)
            if match:
                return match.group()

        # Number only

        if re.fullmatch(r"\d{8}", question.strip()):
            return question.strip()

        return None


processor = CommandProcessor()
