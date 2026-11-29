from indexing.loader import DocumentLoader
from indexing.chunker import Splitter
from indexing.embedding import Embedding
from Retrieval.retrieval import Retrieval
from Generation.generation import generation
from dotenv import load_dotenv

load_dotenv()

class RAG:
    def __init__(self,DocumentLoader,Splitter,Embedding,Retrieval,generation):
        self.DocumentLoader=DocumentLoader()
        self.Splitter=Splitter()
        self.Embedding=Embedding()
        self.Retrieval=Retrieval()
        self.Generation=generation()