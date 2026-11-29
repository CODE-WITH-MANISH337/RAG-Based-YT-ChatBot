from langchain_community.vectorstores import FAISS
from src.config import VECTOR_STORE_DIR

class Indexer:
    def __init__(self,embedding):
        self.embedding=embedding
    def build(self,chunks):
        store=FAISS.from_documents(chunks,self.embedding)
        store.save_local(VECTOR_STORE_DIR)
        return store    