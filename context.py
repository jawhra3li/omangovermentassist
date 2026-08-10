
"""
context.py

Global Agent Context

Stores runtime information
shared across all tools.
"""


class AgentContext:

    def __init__(self):

        self.selected_ministry = None

        self.user_question = None

    # ===============================

    def set_ministry(
        self,
        ministry
    ):

        self.selected_ministry = ministry

    # ===============================

    def get_ministry(self):

        return self.selected_ministry

    # ===============================

    def set_question(
        self,
        question
    ):

        self.user_question = question

    # ===============================

    def get_question(self):

        return self.user_question


context = AgentContext()