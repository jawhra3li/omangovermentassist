
"""
planner.py

Planner Agent

Executes multiple tools in sequence
and combines the final answer.
"""

from typing import Dict, Any


class Planner:

    def __init__(self, tools: dict):

        self.tools = tools

    # =====================================================
    # Execute Plan
    # =====================================================

    def execute(
        self,
        tool_list,
        question,
        ministry=None
    ) -> Dict[str, Any]:

        final_answer = ""

        final_sources = []

        executed_tools = []

        confidence = []

        for tool_name in tool_list:

            if tool_name not in self.tools:
                continue

            tool = self.tools[tool_name]

            # ==========================================
            # Government Search يحتاج الوزارة
            # ==========================================

            if tool_name == "government_search":

                result = tool(
                    question,
                    ministry
                )

            else:

                result = tool(question)

            executed_tools.append(tool_name)

            # ==========================================
            # Merge Answers
            # ==========================================

            if result.get("answer"):

                final_answer += (
                    "\n\n"
                    + result["answer"]
                )

            # ==========================================
            # Merge Sources
            # ==========================================

            for source in result.get(
                "sources",
                []
            ):

                if source not in final_sources:

                    final_sources.append(source)

            # ==========================================
            # Confidence
            # ==========================================

            if "confidence" in result:

                confidence.append(
                    result["confidence"]
                )

        if confidence:

            avg = round(
                sum(confidence) /
                len(confidence),
                1
            )

        else:

            avg = 0

        return {

            "answer": final_answer.strip(),

            "sources": final_sources,

            "executed_tools": executed_tools,

            "confidence": avg

        }
