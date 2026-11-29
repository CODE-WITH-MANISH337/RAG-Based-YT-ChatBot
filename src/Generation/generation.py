from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import CHAT_MODEL

class Generation:
    def __init__(self):
        self.model=ChatGoogleGenerativeAI(model=CHAT_MODEL)
    