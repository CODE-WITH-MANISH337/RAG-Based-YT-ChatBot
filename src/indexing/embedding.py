from langchain_google_genai import GoogleGenerativeAIEmbeddings
from src.config import Embedding_model
from langchain_core.vectorstores import FAISS
class Embedding:
    def __init__(self):
        self.embedding=GoogleGenerativeAIEmbeddings(model=Embedding_model)
    def embedd(self,chunks):
        vector_store=FAISS.from_documents(
            chunks,
            self.embedding
        )
        vector_store.save_local("./yt-chatbot")
        return vector_store

