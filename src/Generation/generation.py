from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import Chat_model

class generation:
    def __init__(self):
        # self.prompt=prompt
        self.model=ChatGoogleGenerativeAI(model=Chat_model)
    def generate(self,prompt):
        responses=self.model.invoke(prompt)    
        return responses