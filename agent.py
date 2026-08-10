import os
import sys

from dotenv import load_dotenv
from google import genai

# =========================================================
# Core Components
# =========================================================

from memory import memory
from router import AIRouter
from planner import Planner
from smart_planner import SmartPlanner
from ministry_router import MinistryRouter
from context import context

# =========================================================
# Workflow
# =========================================================

from workflow_state import workflow_state
from tools.workflow_agent import WorkflowAgent

# =========================================================
# Action System
# =========================================================

from tools.action_agent import ActionAgent
from tools.action_executor import ActionExecutor
from user_session import session

# =========================================================
# AI Tools
# =========================================================

from tools.query_rewriter import QueryRewriter
from tools.government_search import GovernmentSearch
from tools.general_answer import GeneralAnswer
from tools.document_explain import DocumentExplain
from tools.source_lookup import SourceLookup
from tools.follow_up_memory import FollowUpMemory
from tools.comparison import GovernmentComparison
from tools.procedure_generator import ProcedureGenerator
from tools.eligibility_checker import EligibilityChecker

from final_answer import FinalAnswerGenerator

# =========================================================
# UTF-8 Support
# =========================================================

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

# =========================================================
# Environment
# =========================================================

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found.")

MODEL_NAME = "gemini-3-flash-preview"

client = genai.Client(api_key=GOOGLE_API_KEY)

# =========================================================
# AI Components
# =========================================================

router = AIRouter(client)
smart_planner = SmartPlanner(client)
rewriter = QueryRewriter(client)
final_answer = FinalAnswerGenerator(client)
ministry_router = MinistryRouter(client)
workflow_agent = WorkflowAgent(client)
action_agent = ActionAgent(client)
action_executor = ActionExecutor()

# =========================================================
# Tools
# =========================================================

government_search = GovernmentSearch()
general_answer = GeneralAnswer(client)
document_explain = DocumentExplain(client)
source_lookup = SourceLookup()
follow_up_memory = FollowUpMemory(client)
comparison = GovernmentComparison(client)
procedure_generator = ProcedureGenerator(client)
eligibility_checker = EligibilityChecker(client)

# =========================================================
# Tool Registry
# =========================================================

TOOLS = {
    "government_search": government_search.run,
    "general_answer": general_answer.run,
    "document_explain": document_explain.run,
    "source_lookup": source_lookup.run,
    "follow_up_memory": follow_up_memory.run,
    "comparison": comparison.run,
    "procedure_generator": procedure_generator.run,
    "eligibility_checker": eligibility_checker.run
}

planner = Planner(TOOLS)

# =========================================================
# Guest Mode Protection
# =========================================================

PROTECTED_ACTIONS = {
    # Appointments
    "VIEW_APPOINTMENTS",
    "BOOK_APPOINTMENT",
    "CANCEL_APPOINTMENT",
    "RESCHEDULE_APPOINTMENT",

    # Businesses
    "VIEW_BUSINESSES",
    "CREATE_BUSINESS",
    "RENEW_BUSINESS",
    "CANCEL_BUSINESS",

    # Work Permits
    "VIEW_WORK_PERMITS",
    "CREATE_WORK_PERMIT",
    "RENEW_WORK_PERMIT",
    "CANCEL_WORK_PERMIT",

    # Properties
    "VIEW_PROPERTIES",
    "TRANSFER_PROPERTY",
    "ISSUE_TITLE_DEED",
    "PROPERTY_DETAILS",

    # Vehicles / Traffic
    "VIEW_VEHICLES",
    "VIEW_TRAFFIC_FINES",

    # Driving License
    "VIEW_LICENSE",
    "RENEW_LICENSE",
}


def guest_requires_login(question: str):
    """
    Detect requests that attempt to perform a
    personal/government transaction while the
    user is in Guest Mode.

    General informational questions are allowed.
    """
    q = question.lower().strip()

    protected_requests = [
        # Appointments
        "احجز لي موعد", "احجز لي موعدا", "احجزلي موعد", "احجزلي موعدا",
        "احجز موعد لي", "احجز موعداً لي", "حجز موعد لي",
        "احجز لي", "حجز لي", "موعد لي", "موعدي", "مواعيدي",
        "غير لي الموعد", "غير الموعد لي", "غير موعدي",
        "تغيير موعدي", "تغيير الموعد",
        "الغ الموعد", "الغي الموعد", "ألغي الموعد", "إلغاء الموعد", "الغاء الموعد",
        "reschedule appointment", "reschedule my appointment",
        "cancel appointment", "cancel my appointment",
        "book appointment", "book me an appointment",

        # Personal Businesses
        "سجلي شركة", "سجل لي شركة", "أنشئ لي شركة", "انشئ لي شركة",
        "جدد لي السجل التجاري", "جدد سجلي التجاري", "جدد السجل التجاري",
        "الغ السجل التجاري", "ألغي السجل التجاري",
        "سجلي التجاري", "سجلاتي التجارية",

        # Work Permits
        "تصريحي", "تصاريحي", "تصريح العمل الخاص بي", "تصاريح العمل الخاصة بي",
        "سجل لي تصريح عمل", "اصدر لي تصريح عمل", "أصدر لي تصريح عمل",
        "جدد لي تصريح العمل", "جدد تصريح العمل الخاص بي",
        "الغ تصريح العمل", "ألغي تصريح العمل",

        # Properties
        "ممتلكاتي", "عقاراتي", "انقل ملكية", "انقل لي الملكية", "نقل الملكية",
        "اصدر صك", "أصدر صك", "اصدر لي صك", "أصدر لي صك",
        "بيانات عقاري", "تفاصيل عقاري",

        # Vehicles
        "سياراتي", "مركباتي", "مخالفاتي", "مخالفات المرور الخاصة بي",
        "مركبتي", "سيارتي",

        # Driving License
        "رخصتي", "رخصة القيادة الخاصة بي",
        "جدد لي الرخصة", "جدد رخصتي", "تجديد رخصتي",

        # English
        "my appointments", "my appointment",
        "my businesses", "my business",
        "my work permit", "my work permits",
        "my properties", "my property",
        "my vehicles", "my vehicle",
        "my fines", "my driving license", "my license",
        "renew my license", "renew my permit",
        "register my vehicle", "transfer my property",
    ]

    return any(phrase in q for phrase in protected_requests)


def login_required_response():
    """
    Standard response shown when a Guest attempts
    to access a protected government service.
    """
    return {
        "route": "LOGIN_REQUIRED",
        "tools": [],
        "answer": (
            "🔐 هذه الخدمة تتطلب تسجيل الدخول.\n\n"
            "يرجى الانتقال إلى Government Services "
            "وتسجيل الدخول باستخدام الرقم المدني "
            "للوصول إلى الخدمات الحكومية الشخصية."
        ),
        "sources": [],
        "confidence": 100,
        "action": {
            "action": "LOGIN_REQUIRED"
        },
        "execution": {
            "type": "LOGIN_REQUIRED"
        }
    }


# =========================================================
# Main Agent
# =========================================================

def run_agent(question: str):
    question = question.strip()

    if not question:
        return {
            "route": "NONE",
            "tools": [],
            "answer": "الرجاء كتابة سؤال.",
            "sources": [],
            "confidence": 0
        }

    # Guest Mode Protection
    if not session.is_logged_in():
        if guest_requires_login(question):
            return login_required_response()

    # Continue Existing Workflow
    if workflow_state.is_active():
        workflow_state.add_answer(question)

        if not workflow_state.completed():
            return {
                "route": "WORKFLOW",
                "tools": [],
                "answer": workflow_state.next_question(),
                "sources": [],
                "confidence": 100
            }

        collected = workflow_state.answers
        original = workflow_state.original_question

        workflow_state.stop()

        question = f"""
Original Question:
{original}

Collected Information:
{collected}
"""

    # Memory + Rewrite
    memory_context = memory.build_prompt()

    optimized_question = rewriter.rewrite(
        question,
        memory_context
    )

    # Ministry Router
    selected_ministry = context.get_ministry()

    if selected_ministry is None:
        selected_ministry = ministry_router.route(
            optimized_question
        )

        context.set_ministry(selected_ministry)
        context.set_question(optimized_question)

    print("\nSelected Ministry:", selected_ministry)
    print("\n==============================")
    print("Original Question:", question)
    print("Optimized Question:", optimized_question)

    # Check Health Ministry Request Status
    if session.is_logged_in():
        if (
            "وش صار" in question
            or "حالة طلبي" in question
            or "حالة الطلب" in question
            or "status" in question.lower()
        ):
            citizen = session.get_user()

            status = action_executor.appointment_tool.check_status(
                citizen["civil_id"]
            )

            if status.get("success"):
                if status["status"] == "Pending":
                    return {
                        "route": "STATUS",
                        "tools": [],
                        "answer": (
                            "🟡 طلب تغيير الموعد ما زال قيد المراجعة "
                            "من وزارة الصحة."
                        ),
                        "sources": [],
                        "confidence": 100
                    }

                elif status["status"] == "Approved":
                    return {
                        "route": "STATUS",
                        "tools": [],
                        "answer": (
                            "✅ تمت الموافقة على طلب تغيير الموعد "
                            "من وزارة الصحة."
                        ),
                        "sources": [],
                        "confidence": 100
                    }
            else:
                return {
                    "route": "STATUS",
                    "tools": [],
                    "answer": "لا يوجد أي طلب تغيير موعد مسجل.",
                    "sources": [],
                    "confidence": 100
                }

    # Check Appointment Approval Notification
    if session.is_logged_in():
        citizen = session.get_user()

        status = action_executor.appointment_tool.check_status(
            citizen["civil_id"]
        )

        if (
            status.get("success")
            and status.get("status") == "Approved"
        ):
            action_executor.appointment_tool.clear_status(
                status["request_id"]
            )

            return {
                "route": "NOTIFICATION",
                "tools": [],
                "answer": (
                    "✅ Your appointment change request "
                    "has been approved."
                ),
                "sources": [],
                "confidence": 100,
                "action": {
                    "action": "NONE"
                },
                "execution": {
                    "type": "NONE"
                }
            }

    # Fast Actions
    action = {
        "action": "NONE"
    }

    if session.is_logged_in():
        action = action_agent.decide(
            question,
            ""
        )

        if action.get("action") != "NONE":
            execution = action_executor.execute(
                action
            )

            if execution.get("type") != "ERROR":
                memory.add(
                    user_question=question,
                    assistant_answer=execution["message"],
                    tool=action["action"]
                )

                return {
                    "route": action["action"],
                    "tools": [action["action"]],
                    "answer": execution["message"],
                    "sources": [],
                    "confidence": 100,
                    "action": action,
                    "execution": execution
                }

    # AI Router
    selected_tools = router.route(
        optimized_question,
        memory_context
    )

    print("\nSelected Tools:", selected_tools)

    # First Execution
    result = planner.execute(
        selected_tools,
        optimized_question,
        selected_ministry
    )

    if "executed_tools" not in result:
        result["executed_tools"] = selected_tools

    # Smart Planner
    remaining_tools = smart_planner.decide(
        optimized_question,
        selected_tools,
        result["answer"]
    )

    remaining_tools = [
        tool
        for tool in remaining_tools
        if tool not in result["executed_tools"]
    ]

    print("\nSmart Planner:", remaining_tools)

    # Execute Remaining Tools
    if remaining_tools:
        extra = planner.execute(
            remaining_tools,
            optimized_question,
            selected_ministry
        )

        if extra.get("answer"):
            result["answer"] += (
                "\n\n" + extra["answer"]
            )

        result["sources"].extend(
            [
                s
                for s in extra.get("sources", [])
                if s not in result["sources"]
            ]
        )

        result["confidence"] = max(
            result["confidence"],
            extra.get("confidence", 0)
        )

        result["executed_tools"] += extra.get(
            "executed_tools",
            remaining_tools
        )

    # Final Answer
    result["answer"] = final_answer.generate(
        optimized_question,
        result
    )

    # Workflow Agent
    workflow = workflow_agent.decide(
        optimized_question,
        result["answer"]
    )

    result["workflow"] = workflow

    if workflow.get("need_information"):
        workflow_state.start(
            optimized_question,
            workflow.get("questions", [])
        )

        result["answer"] = workflow_state.next_question()

        result["action"] = {
            "action": "NONE"
        }

        result["execution"] = {
            "type": "NONE"
        }
    else:
        result.setdefault(
            "action",
            {
                "action": "NONE"
            }
        )

        result.setdefault(
            "execution",
            {
                "type": "NONE"
            }
        )

    # Save Conversation
    memory.add(
        user_question=question,
        assistant_answer=result["answer"],
        tool=", ".join(
            result.get(
                "executed_tools",
                selected_tools
            )
        )
    )

    return {
        "route": "MULTI_TOOL",
        "tools": result.get(
            "executed_tools",
            selected_tools
        ),
        "answer": result["answer"],
        "sources": result["sources"],
        "confidence": result["confidence"],
        "action": result.get("action"),
        "execution": result.get("execution")
    }


# =========================================================
# Terminal Test
# =========================================================

if __name__ == "__main__":
    print("=" * 70)
    print("🇴🇲 Oman Government AI Agent v2")
    print("=" * 70)

    while True:
        question = input("\nUser: ").strip()

        if question.lower() in [
            "exit",
            "quit",
            "خروج"
        ]:
            print("\nGoodbye 👋")
            break

        try:
            result = run_agent(question)

            print("\nAI AGENT RESULT")
            print(
                "Answer:",
                result["answer"]
            )
            print(
                "Confidence:",
                f"{result['confidence']}%"
            )
            print(
                "Sources:",
                result["sources"]
                if result["sources"]
                else "No Sources"
            )
            print(
                "Action:",
                result.get("action")
            )
            print(
                "Execution:",
                result.get("execution")
            )
            print(
                "Memory Size:",
                memory.size()
            )
            print("=" * 70)

        except Exception as e:
            print("\nERROR:", e)