
from langchain_core.tools import tool

# نستورد نظام الـ RAG الذي جهزناه
from rag import ask_rag


@tool
def government_documents_search(question: str) -> str:
    """
    Search official Oman government documents.

    Use this tool when the user asks about:
    - Oman government services
    - Ministry of Labour
    - Ministry of Commerce
    - Royal Oman Police
    - Laws and regulations
    - Government procedures
    - Requirements and official documents
    """

    try:
        result = ask_rag(question)

        answer = result["answer"]
        sources = result["sources"]

        # Build readable source list
        source_text = ""

        if sources:
            source_text = "\n\nSources:\n"

            for source in sources:
                source_text += (
                    f"- {source['source']} "
                    f"(Page: {source['page']})\n"
                )

        return answer + source_text

    except Exception as e:
        return (
            "حدث خطأ أثناء البحث في الوثائق الحكومية.\n"
            f"Error: {str(e)}"
        )


# List of tools available for the AI Agent
TOOLS = [
    government_documents_search
]


# Simple test
if __name__ == "__main__":

    print("RAG Tool Test")
    print("-------------")

    question = input("اكتب سؤالك: ")

    result = government_documents_search.invoke(
        {"question": question}
    )

    print("\nRESULT:\n")
    print(result)
    