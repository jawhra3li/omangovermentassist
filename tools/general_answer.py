"""
general_answer.py

General Knowledge Tool

Answers questions that do not require
government documents.
"""

from typing import Dict
from google import genai

MODEL = "gemini-3-flash-preview"


class GeneralAnswer:

    def __init__(self, client: genai.Client):

        self.client = client

    # =====================================================
    # Run
    # =====================================================

    def run(
        self,
        question: str
    ) -> Dict:

        prompt = f"""
You are a helpful AI assistant.

Answer the user's question clearly.

Rules:

- Use your general knowledge.
- Do NOT use Oman government documents.
- If the question is outside government scope,
  answer normally.
- Answer in the same language as the user.

Question:

{question}
"""

        try:

            response = self.client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            answer = response.text or "No answer generated."

            return {

                "tool": "general_answer",

                "answer": answer,

                "sources": [],

                "confidence": 100,

                "confidence_level": "Very High"

            }

        except Exception as e:

            return {

                "tool": "general_answer",

                "answer": f"Error: {e}",

                "sources": [],

                "confidence": 0,

                "confidence_level": "Very Low"

            }

    # =====================================================
    # Debug
    # =====================================================

    def debug(
        self,
        question: str
    ):

        result = self.run(question)

        print("\n============================")
        print("GENERAL ANSWER TOOL")
        print("============================")

        print("\nQuestion:")
        print(question)

        print("\nAnswer:")
        print(result["answer"])

        print("\nConfidence:")
        print(result["confidence"])