
"""
follow_up_memory.py

Follow-up Conversation Tool

Uses previous conversation history
to answer follow-up questions.
"""

from typing import Dict

from google import genai

from memory import memory

MODEL = "gemini-3-flash-preview"


class FollowUpMemory:

    def __init__(self, client: genai.Client):

        self.client = client

    # =====================================================
    # Run
    # =====================================================

    def run(
        self,
        question: str
    ) -> Dict:

        try:

            history = memory.build_prompt()

            if not history:

                return {

                    "tool": "follow_up_memory",

                    "answer":
                        "لا توجد محادثة سابقة يمكن الرجوع إليها.",

                    "sources": [],

                    "confidence": 0,

                    "confidence_level": "Very Low"

                }

            prompt = f"""
You are an intelligent Oman Government AI Assistant.

The user asked a follow-up question.

Use ONLY the previous conversation below.

Do NOT invent information.

If the previous conversation is insufficient,
say clearly that more information is required.

====================================
Conversation
====================================

{history}

====================================
Current Question
====================================

{question}

====================================
Answer
====================================
"""

            response = self.client.models.generate_content(

                model=MODEL,

                contents=prompt

            )

            answer = response.text or (
                "لم أتمكن من إنشاء إجابة."
            )

            confidence = 90

            return {

                "tool": "follow_up_memory",

                "answer": answer,

                "sources": [],

                "confidence": confidence,

                "confidence_level": "High"

            }

        except Exception as e:

            return {

                "tool": "follow_up_memory",

                "answer":
                    f"حدث خطأ أثناء استخدام الذاكرة: {e}",

                "sources": [],

                "confidence": 0,

                "confidence_level": "Very Low"

            }

    # =====================================================
    # Debug
    # =====================================================

    def debug(
        self,
        question
    ):

        result = self.run(question)

        print("\n==============================")
        print("FOLLOW UP MEMORY TOOL")
        print("==============================")

        print("\nAnswer:\n")

        print(result["answer"])

        print("\nConfidence:")

        print(result["confidence"])
