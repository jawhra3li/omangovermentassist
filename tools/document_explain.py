
"""
document_explain.py

Government Document Explanation Tool

Retrieves official information using RAG,
then rewrites it into a simpler and more
user-friendly explanation.
"""

from typing import Dict

from google import genai

from rag import ask_rag
from confidence import build_confidence_result


MODEL = "gemini-3-flash-preview"


class DocumentExplain:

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

            # ---------------------------------------------
            # Retrieve official information
            # ---------------------------------------------

            rag_result = ask_rag(question)

            answer = rag_result.get(
                "answer",
                ""
            )

            sources = rag_result.get(
                "sources",
                []
            )

            if not answer:

                return {

                    "tool": "document_explain",

                    "answer":
                        "لم يتم العثور على معلومات كافية.",

                    "sources": [],

                    "confidence": 0,

                    "confidence_level": "Very Low"

                }

            # ---------------------------------------------
            # Simplify using Gemini
            # ---------------------------------------------

            prompt = f"""
You are an AI assistant.

Rewrite the following government information
into a simple explanation.

Rules:

- Keep ALL facts.

- Do NOT invent information.

- Use bullet points if needed.

- Keep the same language as the user.

Government Information:

{answer}

User Request:

{question}

Simple Explanation:
"""

            response = self.client.models.generate_content(

                model=MODEL,

                contents=prompt

            )

            simplified = (
                response.text or answer
            )

            confidence = build_confidence_result(

                sources,

                simplified

            )

            return {

                "tool": "document_explain",

                "answer": simplified,

                "sources": sources,

                "confidence":
                    confidence["confidence"],

                "confidence_level":
                    confidence["level"]

            }

        except Exception as e:

            return {

                "tool": "document_explain",

                "answer":
                    f"Error: {e}",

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

        print("\n==========================")
        print("DOCUMENT EXPLAIN TOOL")
        print("==========================")

        print("\nAnswer:\n")

        print(result["answer"])

        print("\nSources:")

        for s in result["sources"]:

            print(

                f"- {s['source']} "

                f"(Page {s['page']})"

            )

        print(

            "\nConfidence:",

            result["confidence"]

        )