from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import Chat_model

class Generation:
    def __init__(self):
        self.model=ChatGoogleGenerativeAI(model=Chat_model)
    