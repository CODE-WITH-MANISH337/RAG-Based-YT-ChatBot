from langchain_google_genai import GoogleGenerativeAIEmbeddings
from src.config import EMBEDDING_MODEL


class Embedder:
    def __init__(self):
        self.embedding=GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL)