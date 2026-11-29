from src.config import K

class Retrieval:
    def __init__(self,vector_store):
        self.vector_store=vector_store
        self.retriever=vector_store.as_retriever(
            search_type="mmr",
            search_kwargs={"k":K,"lambda_multi":0.5}
        )    
    def retrive(self,query):
        result=self.retriever.invoke(query)
        return result

