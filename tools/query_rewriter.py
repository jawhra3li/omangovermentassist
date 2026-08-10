"""
query_rewriter.py

Rewrite user questions into optimized
government-document search queries.
"""

from google import genai

MODEL = "gemini-3-flash-preview"


class QueryRewriter:

    def __init__(self, client: genai.Client):
        self.client = client

    # =====================================================
    # Rewrite Query
    # =====================================================

    def rewrite(
        self,
        question: str,
        memory: str = ""
    ) -> str:

        prompt = f"""
You are an AI Query Rewriter.

Your job is to rewrite the user's question
into the best search query for retrieving
official Oman government documents.

Rules:

1. Keep the same meaning.

2. Expand abbreviations.

3. Replace slang with formal wording.

4. Include important keywords.

5. If the user refers to previous conversation,
use the conversation context.

6. Return ONLY the rewritten query.

==================================================
Conversation
==================================================

{memory}

==================================================
User Question
==================================================

{question}

==================================================
Optimized Search Query
==================================================
"""

        try:

            response = self.client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            rewritten = (
                response.text or ""
            ).strip()

            if rewritten:
                return rewritten

            return question

        except Exception:

            return question

    # =====================================================
    # Optional Debug
    # =====================================================

    def debug(
        self,
        question,
        memory=""
    ):

        rewritten = self.rewrite(
            question,
            memory
        )

        print("\nOriginal:")
        print(question)

        print("\nRewritten:")
        print(rewritten)