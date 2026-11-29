from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.config import CHUNK_OVERLAP,CHUNK_SIZE
class Splitter:
    def __init__(self):
        # self.document_obj=document_obj
        self.splitter=RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )
    def split(self,document_obj):
        self.chunks=self.splitter.split_documents([document_obj])    
        return self.chunks
    def info(self):
        print(f'No of chunks {len(self.chunks)} Using recursive text splitter ')