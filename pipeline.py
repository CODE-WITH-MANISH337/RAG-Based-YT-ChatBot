from src.indexing.loader import DocumentLoader
from src.indexing.chunker import Splitter
from src.indexing.embedding import Embedder
from src.indexing.indexer import Indexer
from src.Retrieval.retrieval import Retrieval
from src.Augmentation.augmentation import PromptBuilder
from src.Generation.generation import Generation
from langchain_core.runnables import RunnableParallel, RunnableLambda,RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

class RAGPipeline:
    def __init__(self,video_id):
        self.document_loader=DocumentLoader(video_id=video_id)
        self.chunker=Splitter()
        self.embedding=Embedder()
        self.indexer=Indexer(embedding=self.embedding.model)
        self.generation=Generation()  
        self.parser=StrOutputParser()      
        self.prompt_builder=PromptBuilder()
        self.chain=None
    def build(self):
        document_obj=self.document_loader.load()
        chunks=self.chunker.split(document_obj=document_obj)
        store=self.indexer.build(chunks)

        retriever=Retrieval(store).retriever
        self.chain=(
            RunnableParallel({
            "context":retriever | RunnableLambda(self.prompt_builder.format_docs),
            "question":RunnablePassthrough()
        })
        |self.prompt_builder.prompt 
        |self.generation.model
        |self.parser
        )
    def ask(self,question):
        if self.chain is None:
            raise RuntimeError("Call build () before ask()")

        return self.chain.invoke(question)

    def stream(self,question):
        if self.chain is None:
            raise RuntimeError("Call build () before stream()")
        
        return self.chain.stream(question)
            


