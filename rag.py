
import os
import time

from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from google import genai

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY was not found in the .env file")

VECTOR_DB_ROOT = "vector_db"

EMBEDDING_MODEL = "models/gemini-embedding-2"
LLM_MODEL = "gemini-3-flash-preview"

client = genai.Client(api_key=GOOGLE_API_KEY)

embeddings = GoogleGenerativeAIEmbeddings(
    model=EMBEDDING_MODEL,
    google_api_key=GOOGLE_API_KEY
)

# ===========================================
# Cache loaded vector databases
# ===========================================

_vector_cache = {}


def get_vector_db(ministry: str):

    if ministry in _vector_cache:
        return _vector_cache[ministry]

    db_path = os.path.join(
        VECTOR_DB_ROOT,
        ministry
    )

    if not os.path.exists(db_path):
        return None

    db = Chroma(
        persist_directory=db_path,
        embedding_function=embeddings
    )

    _vector_cache[ministry] = db

    return db


# ===========================================
# Retrieve Documents
# ===========================================

def retrieve_documents(
    question: str,
    ministry: str,
    k: int = 5
):

    vector_db = get_vector_db(ministry)

    if vector_db is None:
        return []

    return vector_db.similarity_search(
        question,
        k=k
    )


# ===========================================
# Build Context
# ===========================================

def build_context(documents):

    context_parts = []

    for i, doc in enumerate(documents, start=1):

        source = doc.metadata.get(
            "source",
            "Unknown source"
        )

        page = doc.metadata.get(
            "page",
            "Unknown page"
        )

        context_parts.append(
            f"""
SOURCE {i}
File: {source}
Page: {page}

{doc.page_content}
"""
        )

    return "\n\n".join(context_parts)


# ===========================================
# Ask RAG
# ===========================================

def ask_rag(
    question: str,
    ministry: str
):

    documents = retrieve_documents(
        question,
        ministry
    )

    if not documents:

        return {

            "answer":
            "لم أجد معلومات في وثائق هذه الوزارة.",

            "sources": []

        }

    context = build_context(documents)

    prompt = f"""
أنت مساعد ذكي متخصص في الخدمات الحكومية في سلطنة عمان.

اعتمد فقط على المعلومات التالية.

إذا لم تجد الإجابة فلا تخترع أي معلومة.

أجب بنفس لغة المستخدم.

======================
DOCUMENTS
======================

{context}

======================
QUESTION
======================

{question}

======================
ANSWER
======================
"""

    # ===========================================
    # Retry Gemini Request
    # ===========================================

    response = None
    last_error = None

    for attempt in range(3):

        try:

            response = client.models.generate_content(

                model=LLM_MODEL,

                contents=prompt

            )

            break

        except Exception as e:

            last_error = e

            print(
                f"[Gemini Retry {attempt + 1}/3] {e}"
            )

            time.sleep(2)

    if response is None:

        return {

            "answer":
            "⚠️ خدمة الذكاء الاصطناعي غير متاحة حالياً.\n\n"
            "يرجى المحاولة مرة أخرى بعد قليل.",

            "sources": [],

            "error": str(last_error)

        }

    # ===========================================
    # Sources
    # ===========================================

    sources = []

    for doc in documents:

        info = {

            "source": doc.metadata.get(
                "source",
                "Unknown"
            ),

            "page": doc.metadata.get(
                "page",
                0
            )

        }

        if info not in sources:
            sources.append(info)

    return {

        "answer": response.text,

        "sources": sources

    }


# ===========================================
# Test
# ===========================================

if __name__ == "__main__":

    print("\n🇴🇲 Oman Government RAG")

    ministry = input(
        "\nMinistry: "
    )

    question = input(
        "\nQuestion: "
    )

    result = ask_rag(
        question,
        ministry
    )

    print("\nAnswer:\n")

    print(result["answer"])

    print("\nSources:\n")

    for source in result["sources"]:

        print(
            f"{source['source']} (Page {source['page']})"
        )

    if "error" in result:

        print("\nError:")

        print(result["error"])
