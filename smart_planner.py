
from google import genai

MODEL = "gemini-3-flash-preview"


class SmartPlanner:

    def __init__(self, client: genai.Client):
        self.client = client

    def decide(
        self,
        question,
        selected_tools,
        current_answer=""
    ):

        prompt = f"""
You are an AI Planner.

Question:
{question}

Current Answer:
{current_answer}

Available Tools:
{selected_tools}

Choose ONLY the tools that are still necessary.

Rules:

- If the answer is already complete,
return []

- If more information is needed,
return only the missing tools.

Return ONLY a Python list.

Examples:

[]

["source_lookup"]

["procedure_generator"]

["comparison"]

["eligibility_checker"]
"""

        response = self.client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        text = (response.text or "").strip()

        text = (
            text.replace("```python", "")
                .replace("```", "")
                .strip()
        )

        try:

            result = eval(text)

            if isinstance(result, list):
                return result

        except Exception:
            pass

        return []