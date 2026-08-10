"""
action_agent.py

Decides whether the AI should perform
an action after answering the user.
"""

import json

from google import genai

from service_catalog import SERVICES
from tools.action_rules import check_rules

MODEL = "gemini-3-flash-preview"

# Valid targets that are handled by specialized tool routers rather than external URLs in SERVICES
VALID_NON_SERVICE_TARGETS = {
    "citizen",
    "housing_services",
    "labour_services",
    "health_services",
    "business_platform",
    "rop_services",
}


class ActionAgent:

    def __init__(self, client: genai.Client):
        self.client = client

    # ====================================================
    # Decide Action
    # ====================================================

    def decide(self, question: str, answer: str):

        # ==========================================
        # 1) Rule Engine (Fast)
        # ==========================================

        rule = check_rules(question)

        if rule:
            rule["reason"] = "Matched predefined rule."
            rule["question"] = question
            return rule

        # ==========================================
        # 2) Available Services
        # ==========================================

        services = "\n".join(
            f"- {key}: {value['name']}" for key, value in SERVICES.items()
        )

        # ==========================================
        # 3) Prompt
        # ==========================================

        prompt = f"""
You are an AI Government Action Planner.

Your task is to decide whether the assistant
should perform an action AFTER answering.

Available Actions:

LOGIN
OPEN_URL
DOWNLOAD_FORM

BOOK_APPOINTMENT
VIEW_APPOINTMENTS
CANCEL_APPOINTMENT
RESCHEDULE_APPOINTMENT

CREATE_BUSINESS
VIEW_BUSINESSES
RENEW_BUSINESS
CANCEL_BUSINESS

VIEW_WORK_PERMITS
CREATE_WORK_PERMIT
RENEW_WORK_PERMIT
CANCEL_WORK_PERMIT

VIEW_PROPERTIES
TRANSFER_PROPERTY
ISSUE_TITLE_DEED
PROPERTY_DETAILS

VIEW_VEHICLES
VIEW_TRAFFIC_FINES

VIEW_INTERNET_SERVICES
CHECK_NETWORK_COVERAGE
VIEW_PROVIDERS
REQUEST_INTERNET_SERVICE

START_SERVICE
NONE

Available Government Services:

{services}

Rules:

- Choose ONLY ONE action.
- Choose ONLY ONE target.
- Never invent new IDs.

Special Rule:

If the user is trying to log in using a Civil ID,
return:

{{
    "action":"LOGIN",
    "target":"citizen"
}}

Examples:

{{
    "action":"OPEN_URL",
    "target":"business_platform"
}}

{{
    "action":"BOOK_APPOINTMENT",
    "target":"health_services"
}}

{{
    "action":"LOGIN",
    "target":"citizen"
}}

{{
    "action":"VIEW_APPOINTMENTS",
    "target":"health_services"
}}

{{
    "action":"CANCEL_APPOINTMENT",
    "target":"health_services"
}}

{{
    "action":"RESCHEDULE_APPOINTMENT",
    "target":"health_services"
}}

{{
    "action":"CREATE_BUSINESS",
    "target":"business_platform"
}}

{{
    "action":"VIEW_BUSINESSES",
    "target":"business_platform"
}}

{{
    "action":"RENEW_BUSINESS",
    "target":"business_platform"
}}

{{
    "action":"CANCEL_BUSINESS",
    "target":"business_platform"
}}

{{
    "action":"VIEW_PROPERTIES",
    "target":"housing_services"
}}

{{
    "action":"TRANSFER_PROPERTY",
    "target":"housing_services"
}}

{{
    "action":"ISSUE_TITLE_DEED",
    "target":"housing_services"
}}

{{
    "action":"PROPERTY_DETAILS",
    "target":"housing_services"
}}

{{
    "action":"VIEW_VEHICLES",
    "target":"rop_services"
}}

{{
    "action":"VIEW_TRAFFIC_FINES",
    "target":"rop_services"
}}

{{
    "action":"VIEW_INTERNET_SERVICES",
    "target":"transport_services"
}}

{{
    "action":"CHECK_NETWORK_COVERAGE",
    "target":"transport_services"
}}

{{
    "action":"VIEW_PROVIDERS",
    "target":"transport_services"
}}

{{
    "action":"REQUEST_INTERNET_SERVICE",
    "target":"transport_services"
}}


If no action is appropriate:

{{
    "action":"NONE"
}}

=========================
User Question
=========================

{question}

=========================
Assistant Answer
=========================

{answer}
"""

        # ==========================================
        # 4) Gemini
        # ==========================================

        try:
            response = self.client.models.generate_content(
                model=MODEL, contents=prompt
            )

            text = response.text or ""
            text = text.replace("```json", "").replace("```", "").strip()

            data = json.loads(text)

        except Exception:
            return {"action": "NONE"}

        # ==========================================
        # 5) Validate
        # ==========================================

        if data.get("action") == "NONE":
            return {"action": "NONE"}

        # LOGIN does not require service validation
        if data.get("action") == "LOGIN":
            data["question"] = question
            return data

        target = data.get("target")

        if not target:
            return {"action": "NONE"}

        # Validate against SERVICES or recognized internal domain targets
        if target not in SERVICES and target not in VALID_NON_SERVICE_TARGETS:
            return {"action": "NONE"}

        data["question"] = question

        return data