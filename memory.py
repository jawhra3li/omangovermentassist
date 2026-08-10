
"""
memory.py

Conversation Memory Manager
"""

from typing import List, Dict


class ConversationMemory:

    def __init__(self, max_history: int = 20):

        self.max_history = max_history
        self.history: List[Dict] = []

    # ----------------------------------------------------
    # Add new conversation
    # ----------------------------------------------------

    def add(
        self,
        user_question: str,
        assistant_answer: str,
        tool: str = ""
    ):

        self.history.append(
            {
                "user": user_question,
                "assistant": assistant_answer,
                "tool": tool
            }
        )

        if len(self.history) > self.max_history:
            self.history.pop(0)

    # ----------------------------------------------------
    # Get last N conversations
    # ----------------------------------------------------

    def get_recent(
        self,
        turns: int = 6
    ) -> List[Dict]:

        return self.history[-turns:]

    # ----------------------------------------------------
    # Build prompt for Gemini
    # ----------------------------------------------------

    def build_prompt(
        self,
        turns: int = 6
    ) -> str:

        recent = self.get_recent(turns)

        if not recent:
            return ""

        text = ""

        for item in recent:

            text += f"""
USER:
{item['user']}

ASSISTANT:
{item['assistant']}

TOOL:
{item['tool']}

--------------------------------------

"""

        return text

    # ----------------------------------------------------
    # Clear memory
    # ----------------------------------------------------

    def clear(self):

        self.history.clear()

    # ----------------------------------------------------
    # Count
    # ----------------------------------------------------

    def size(self):

        return len(self.history)

    # ----------------------------------------------------
    # Last Question
    # ----------------------------------------------------

    def last_question(self):

        if not self.history:
            return None

        return self.history[-1]["user"]

    # ----------------------------------------------------
    # Last Answer
    # ----------------------------------------------------

    def last_answer(self):

        if not self.history:
            return None

        return self.history[-1]["assistant"]

    # ----------------------------------------------------
    # Last Tool
    # ----------------------------------------------------

    def last_tool(self):

        if not self.history:
            return None

        return self.history[-1]["tool"]


# ==========================================================
# Global Memory Object
# ==========================================================

memory = ConversationMemory()












