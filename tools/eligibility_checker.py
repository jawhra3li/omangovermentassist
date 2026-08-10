"""
eligibility_checker.py

Government Eligibility Checker

Checks whether the user appears to meet
government requirements based ONLY on
retrieved official documents.
"""

from typing import Dict
from context import context
from google import genai
from rag import ask_rag
from confidence import build_confidence_result

MODEL = "gemini-3-flash-preview"

class EligibilityChecker:

    def __init__(self, client: genai.Client):
        self.client = client

    # =====================================================
    # Run
    # =====================================================
    def run(self, question: str) -> Dict:
        try:
            ministry = context.get_ministry()

            if ministry is None:
                ministry = "ministry_of_commerce"

            rag_result = ask_rag(question, ministry)

            official_answer = rag_result.get("answer", "")
            sources = rag_result.get("sources", [])

            if not official_answer:
                return {
                    "tool": "eligibility_checker",
                    "answer": "لم أجد معلومات كافية للتحقق من الأهلية.",
                    "sources": [],
                    "confidence": 0,
                    "confidence_level": "Very Low"
                }

            prompt = f"""
You are an Oman Government AI Assistant.

The user wants to know whether
he/she appears to be eligible.

ONLY use the official information below.

Do NOT invent requirements.

If information is missing,
say what additional information is needed.

Answer format:

Eligibility:
Eligible / Not Eligible / Cannot Determine

Reason:

Required Missing Information:

Official Information:

{official_answer}

User Request:

{question}
"""

            response = self.client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            answer = response.text or official_answer

            confidence = build_confidence_result(
                sources,
                answer
            )

            return {
                "tool": "eligibility_checker",
                "answer": answer,
                "sources": sources,
                "confidence": confidence["confidence"],
                "confidence_level": confidence["level"]
            }

        except Exception as e:
            return {
                "tool": "eligibility_checker",
                "answer": f"حدث خطأ أثناء التحقق من الأهلية: {e}",
                "sources": [],
                "confidence": 0,
                "confidence_level": "Very Low"
            }

    # =====================================================
    # Debug
    # =====================================================
    def debug(self, question):
        result = self.run(question)

        print("\n==============================")
        print("ELIGIBILITY CHECKER")
        print("==============================")
        print("\nAnswer:\n")
        print(result["answer"])
        print("\nSources:")

        for source in result["sources"]:
            print(
                f"- {source['source']} "
                f"(Page {source['page']})"
            )

        print(
            "\nConfidence:",
            result["confidence"]
        )