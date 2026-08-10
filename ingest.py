import os
import shutil
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY was not found in .env")

DATA_PATH = "data"
VECTOR_DB_ROOT = "vector_db"

EMBEDDING_MODEL = "models/gemini-embedding-2"

embeddings = GoogleGenerativeAIEmbeddings(
    model=EMBEDDING_MODEL,
    google_api_key=GOOGLE_API_KEY
)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

print("=" * 60)
print("Building Ministry Vector Databases")
print("=" * 60)

ministries = [
    folder
    for folder in os.listdir(DATA_PATH)
    if os.path.isdir(os.path.join(DATA_PATH, folder))
]

if len(ministries) == 0:
    raise ValueError("No ministry folders found inside data/")

for ministry in ministries:

    print(f"\nProcessing: {ministry}")

    ministry_path = os.path.join(DATA_PATH, ministry)

    loader = PyPDFDirectoryLoader(
        ministry_path,
        recursive=True
    )

    documents = loader.load()

    if len(documents) == 0:
        print("No PDF files found.")
        continue

    print(f"Loaded {len(documents)} pages")

    chunks = text_splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    vector_path = os.path.join(
        VECTOR_DB_ROOT,
        ministry
    )

    if os.path.exists(vector_path):
        shutil.rmtree(vector_path)

    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=vector_path
    )

    print(f"Saved -> {vector_path}")

print("\n")
print("=" * 60)
print("All ministry databases created successfully.")
print("=" * 60)