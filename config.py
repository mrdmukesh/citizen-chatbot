import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")

CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "database/chroma_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "citizen_docs")

DOCUMENTS_PATH = "data/documents"

TOP_K = 5
SIMILARITY_THRESHOLD = 0.55