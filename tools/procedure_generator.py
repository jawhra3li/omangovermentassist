"""
procedure_generator.py

Government Procedure Generator

Converts government regulations and
documents into clear step-by-step procedures.
"""

from typing import Dict
from context import context
from google import genai
from rag import ask_rag
from confidence import build_confidence_result

MODEL = "gemini-3-flash-preview"

class ProcedureGenerator:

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
                    "tool": "procedure_generator",
                    "answer": "لم يتم العثور على معلومات كافية.",
                    "sources": [],
                    "confidence": 0,
                    "confidence_level": "Very Low"
                }

            prompt = f"""
You are an Oman Government AI Assistant.

The user wants a procedure.

Using ONLY the official information below,
generate a step-by-step guide.

Rules:

- Do NOT invent information.

- Number every step.

- Mention required documents if available.

- Mention fees if available.

- Mention conditions if available.

- Answer in the same language as the user.

====================================
Official Information
====================================

{answer}

====================================
User Question
====================================

{question}

====================================
Step-by-Step Guide
====================================
"""

            response = self.client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            procedure = response.text or answer

            confidence = build_confidence_result(
                sources,
                procedure
            )

            return {
                "tool": "procedure_generator",
                "answer": procedure,
                "sources": sources,
                "confidence": confidence["confidence"],
                "confidence_level": confidence["level"]
            }

        except Exception as e:
            return {
                "tool": "procedure_generator",
                "answer": f"حدث خطأ أثناء إنشاء الخطوات: {e}",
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
        print("PROCEDURE GENERATOR TOOL")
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