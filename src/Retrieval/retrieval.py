from src.config import TOP_K

class Retrieval:
    def __init__(self,vector_store):
        self.vector_store=vector_store
        self.retriever=vector_store.as_retriever(
            search_type="mmr",
            search_kwargs={"k":TOP_K,"lambda_multi":0.5}
        )    
    

