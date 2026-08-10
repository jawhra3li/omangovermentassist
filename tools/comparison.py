"""
comparison.py

Government Comparison Tool

Compare two government services,
laws or procedures using RAG.
"""

from typing import Dict
from google import genai

from rag import ask_rag
from confidence import build_confidence_result
from context import context

MODEL = "gemini-3-flash-preview"

class GovernmentComparison:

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

            answer = rag_result.get("answer", "")
            sources = rag_result.get("sources", [])

            if not answer:
                return {
                    "tool": "comparison",
                    "answer": "لم أجد معلومات كافية لإجراء المقارنة.",
                    "sources": [],
                    "confidence": 0,
                    "confidence_level": "Very Low"
                }

            prompt = f"""
You are an Oman Government AI Assistant.

The user wants a comparison.

Using ONLY the following official information,
create a comparison table.

Rules:

- Do NOT invent information.

- If one side is missing,
state that clearly.

- Use markdown table.

- Answer in the user's language.

========================
Official Information
========================

{answer}

========================
User Question
========================

{question}

========================
Comparison
========================
"""

            response = self.client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            comparison = response.text or answer

            confidence = build_confidence_result(
                sources,
                comparison
            )

            return {
                "tool": "comparison",
                "answer": comparison,
                "sources": sources,
                "confidence": confidence["confidence"],
                "confidence_level": confidence["level"]
            }

        except Exception as e:
            return {
                "tool": "comparison",
                "answer": f"حدث خطأ أثناء المقارنة: {e}",
                "sources": [],
                "confidence": 0,
                "confidence_level": "Very Low"
            }

    # =====================================================
    # Debug
    # =====================================================
    def debug(self, question):
        result = self.run(question)

        print("\n==========================")
        print("COMPARISON TOOL")
        print("==========================")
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