from dotenv import load_dotenv
from pathlib import Path
load_dotenv()

BASE_DIR=BASE_DIR = Path(__file__).resolve().parent.parent
VECTOR_STORE_DIR = BASE_DIR / "vector_store"
CHUNK_SIZE=1000
CHUNK_OVERLAP=200

# VECTOR_STORE_DIR="./vector_storage"


TOP_K=3
EMBEDDING_MODEL="models/gemini-embedding-001"
CHAT_MODEL="gemini-2.5-flash"