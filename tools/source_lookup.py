"""
source_lookup.py

Source Lookup Tool

Returns the most relevant official documents
and page numbers without generating a new answer.
"""

from typing import Dict
from rag import retrieve_documents
from context import context

class SourceLookup:

    def __init__(self):
        pass

    # =====================================================
    # Run
    # =====================================================
    def run(self, question: str) -> Dict:
        try:
            ministry = context.get_ministry()

            if ministry is None:
                ministry = "ministry_of_commerce"

            documents = retrieve_documents(
                question,
                ministry,
                k=5
            )

            if not documents:
                return {
                    "tool": "source_lookup",
                    "answer": "لم يتم العثور على مصادر مناسبة.",
                    "sources": [],
                    "confidence": 0,
                    "confidence_level": "Very Low"
                }

            sources = []
            for doc in documents:
                source = doc.metadata.get("source", "Unknown Source")
                page = doc.metadata.get("page", "Unknown Page")
                
                item = {
                    "source": source,
                    "page": page
                }

                if item not in sources:
                    sources.append(item)

            answer = "تم العثور على المصادر الرسمية المرتبطة بالسؤال."

            confidence = min(len(sources) * 20, 100)

            if confidence >= 90:
                level = "Very High"
            elif confidence >= 75:
                level = "High"
            elif confidence >= 60:
                level = "Medium"
            elif confidence >= 40:
                level = "Low"
            else:
                level = "Very Low"

            return {
                "tool": "source_lookup",
                "answer": answer,
                "sources": sources,
                "confidence": confidence,
                "confidence_level": level
            }

        except Exception as e:
            return {
                "tool": "source_lookup",
                "answer": f"Error: {e}",
                "sources": [],
                "confidence": 0,
                "confidence_level": "Very Low"
            }

    # =====================================================
    # Debug
    # =====================================================
    def debug(self, question):
        result = self.run(question)

        print("\n=========================")
        print("SOURCE LOOKUP TOOL")
        print("=========================")
        print("\nAnswer:\n")
        print(result["answer"])
        print("\nSources:\n")

        for source in result["sources"]:
            print(f"- {source['source']} (Page {source['page']})")

        print("\nConfidence:", result["confidence"])