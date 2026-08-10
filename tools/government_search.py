

"""
government_search.py

Government Search Tool

Uses RAG to retrieve information
from Oman Government documents.
"""

from typing import Dict

from rag import ask_rag
from confidence import build_confidence_result


class GovernmentSearch:

    def __init__(self):
        pass

    # =====================================================
    # Search
    # =====================================================

    def run(
        self,
        question: str,
        ministry: str = "ministry_of_commerce"
    ) -> Dict:

        try:

            result = ask_rag(
                question,
                ministry
            )

            answer = result.get(
                "answer",
                "لم يتم العثور على معلومات."
            )

            sources = result.get(
                "sources",
                []
            )

            confidence = build_confidence_result(
                sources,
                answer
            )

            return {

                "tool": "government_search",

                "answer": answer,

                "sources": sources,

                "confidence":
                    confidence["confidence"],

                "confidence_level":
                    confidence["level"]

            }

        except Exception as e:

            return {

                "tool": "government_search",

                "answer":
                    f"حدث خطأ أثناء البحث: {e}",

                "sources": [],

                "confidence": 0,

                "confidence_level": "Very Low"

            }

    # =====================================================
    # Debug
    # =====================================================

    def debug(
        self,
        question,
        ministry="ministry_of_commerce"
    ):

        result = self.run(
            question,
            ministry
        )

        print("\nTool:")
        print(result["tool"])

        print("\nAnswer:")
        print(result["answer"])

        print("\nSources:")

        for s in result["sources"]:

            print(
                f"- {s['source']} | Page {s['page']}"
            )

        print(
            "\nConfidence:",
            result["confidence"]
        )