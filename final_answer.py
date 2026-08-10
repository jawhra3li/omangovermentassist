
"""
final_answer.py

Final Answer Generator

Combines outputs from multiple tools
into one professional response.
"""

from google import genai

MODEL = "gemini-3-flash-preview"


class FinalAnswerGenerator:

    def __init__(self, client: genai.Client):

        self.client = client

    def generate(

        self,

        question,

        planner_result

    ):

        prompt = f"""
You are Oman Government AI Assistant.

The following text is produced by multiple AI tools.

Rewrite it into ONE professional answer.

Rules:

- Never repeat information.

- Merge duplicated facts.

- Keep all important information.

- Keep references at the end.

- Use headings if needed.

- Answer in the user's language.

Question:

{question}

===================================

Tool Output:

{planner_result["answer"]}

===================================

Write the final response only.
"""

        response = self.client.models.generate_content(

            model=MODEL,

            contents=prompt

        )

        return response.text or planner_result["answer"]



