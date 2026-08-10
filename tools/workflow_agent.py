
"""
workflow_agent.py

Workflow Agent

Determines whether more user information
is required before continuing.
"""

import json

from google import genai


MODEL = "gemini-3-flash-preview"


class WorkflowAgent:

    def __init__(self, client: genai.Client):

        self.client = client

    # ==================================================
    # Decide Workflow
    # ==================================================

    def decide(

        self,

        question: str,

        answer: str

    ):

        prompt = f"""
You are an AI Workflow Planner.

Your task is to determine whether
additional information is required
from the user.

Rules:

If enough information exists:

Return ONLY

{{
    "need_information": false
}}

If information is missing:

Return ONLY

{{
    "need_information": true,

    "questions":[
        "...",
        "...",
        "..."
    ]
}}

====================
Question
====================

{question}

====================
Current Answer
====================

{answer}

====================
JSON
====================
"""

        response = self.client.models.generate_content(

            model=MODEL,

            contents=prompt

        )

        text = (

            response.text

            .replace("```json", "")

            .replace("```", "")

            .strip()

        )

        try:

            return json.loads(text)

        except:

            return {

                "need_information": False

            }

