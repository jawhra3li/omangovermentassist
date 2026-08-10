
"""
router.py

AI Router
"""

from google import genai

AGENT_MODEL = "gemini-3-flash-preview"


class AIRouter:

    def __init__(self, client: genai.Client):
        self.client = client

    def route(
        self,
        question: str,
        memory: str = ""
    ):

        prompt = f"""
You are the AI Router for an Oman Government AI Assistant.

Your ONLY task is selecting which tools should be executed.

You may return ONE tool or MULTIPLE tools.

==================================================
Available Tools
==================================================

1. government_search

Use for:
- Government services
- Government regulations
- Laws
- Licenses
- Fees
- Official information
- Requirements

--------------------------------------------------

2. general_answer

Use for:
- Greetings
- Casual conversation
- General knowledge
- Questions unrelated to Oman Government

--------------------------------------------------

3. document_explain

Use for:
- Explain
- Simplify
- Clarify
- Summarize
- Translate legal language

--------------------------------------------------

4. source_lookup

Use for:
- Source
- Reference
- Official document
- Page number
- Where is this information?

--------------------------------------------------

5. follow_up_memory

Use ONLY if the question depends on previous conversation.

Examples:

- What about companies?
- Explain that.
- And the fees?
- What if I am a student?

--------------------------------------------------

6. comparison

Use when the user asks to compare.

Examples:

- Compare
- Difference
- VS
- Which is better?
- المؤسسة أم الشركة؟
- الفرق بين ...

--------------------------------------------------

7. procedure_generator

Use when the user asks for:

- Step-by-step guide
- Procedure
- Workflow
- How to apply
- Application process
- خطوات

--------------------------------------------------

8. eligibility_checker

Use when the user asks:

- Am I eligible?
- Can I apply?
- Do I qualify?
- شروطي تسمح؟
- هل أستحق؟

==================================================
Conversation Memory
==================================================

{memory}

==================================================
Current Question
==================================================

{question}

==================================================
Rules
==================================================

Return ONLY a Python list.

Examples:

["government_search"]

["general_answer"]

["comparison"]

["procedure_generator"]

["eligibility_checker"]

["government_search","document_explain"]

["government_search","source_lookup"]

["government_search","follow_up_memory"]

["government_search","comparison"]

["government_search","document_explain","source_lookup"]

Do NOT explain.

Return ONLY the list.
"""

        response = self.client.models.generate_content(
            model=AGENT_MODEL,
            contents=prompt
        )

        text = (response.text or "").strip()

        text = (
            text.replace("```python", "")
                .replace("```", "")
                .replace("\n", "")
                .replace("\r", "")
                .strip()
        )

        try:

            tools = eval(text)

            allowed = {

                "government_search",

                "general_answer",

                "document_explain",

                "source_lookup",

                "follow_up_memory",

                "comparison",

                "procedure_generator",

                "eligibility_checker"

            }

            if isinstance(tools, list):

                cleaned = []

                for tool in tools:

                    if tool in allowed:

                        cleaned.append(tool)

                if cleaned:

                    return cleaned

        except Exception as e:

            print("\nRouter Error:", e)
            print("Gemini Returned:", text)

        return ["government_search"]

