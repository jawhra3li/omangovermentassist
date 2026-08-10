
"""
workflow_state.py

Stores active workflow sessions.
"""


class WorkflowState:

    def __init__(self):

        self.active = False

        self.questions = []

        self.answers = {}

        self.original_question = ""

    # =========================================

    def start(

        self,

        question,

        questions

    ):

        self.active = True

        self.original_question = question

        self.questions = questions

        self.answers = {}

    # =========================================

    def stop(self):

        self.active = False

        self.questions = []

        self.answers = {}

        self.original_question = ""

    # =========================================

    def is_active(self):

        return self.active

    # =========================================

    def next_question(self):

        if len(self.answers) >= len(self.questions):

            return None

        return self.questions[len(self.answers)]

    # =========================================

    def add_answer(

        self,

        answer

    ):

        q = self.next_question()

        if q:

            self.answers[q] = answer

    # =========================================

    def completed(self):

        return len(self.answers) == len(self.questions)


workflow_state = WorkflowState()