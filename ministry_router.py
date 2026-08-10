

from google import genai

from ministry_rules import detect_ministry

MODEL = "gemini-3-flash-preview"


class MinistryRouter:

    def __init__(self, client):
        self.client = client

    def route(self, question):

        # =====================================
        # 1) Fast Rule Engine
        # =====================================

        rule_result = detect_ministry(question)

        if rule_result is not None:
            print(f"[Rule Router] -> {rule_result}")
            return rule_result

        # =====================================
        # 2) Gemini Classifier
        # =====================================

        prompt = f"""
You are an Oman Government AI classifier.

Classify the user's question into ONE ministry.

Return ONLY one word.

Choices:

commerce
labour
health
housing
transport
rop

Question:

{question}
"""

        response = self.client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        ministry = (
            response.text
            .strip()
            .lower()
        )

        # =====================================
        # 3) Normalize
        # =====================================

        mapping = {

            "commerce": "ministry_of_commerce",
            "labour": "ministry_of_labour",
            "health": "health",
            "housing": "housing",
            "transport": "transport",
            "rop": "rop"

        }

        ministry = mapping.get(
            ministry,
            "ministry_of_commerce"
        )

        print(f"[Gemini Router] -> {ministry}")

        return ministry