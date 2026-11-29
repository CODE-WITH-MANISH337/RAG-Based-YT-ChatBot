from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import Chat_model
from langchain_core.prompts import PromptTemplate
def format_docs(retrieved_docs):
    context_text= "\n\n".join(doc.page_content for doc in retrieved_docs)
    return context_text

class augmentated:
    def __init__(self,result):
        self.result=result
        self.prompt=PromptTemplate(
            template="""
You are a helpful assistant.
      Answer ONLY from the provided transcript context.
      If the context is insufficient, just say you don't know.

      {context}
      Question: {question}""",
      input_variables=['context','question']
        )
    def augment(self,query):
        final_result=format_docs(self.result)
        final_prompt=self.prompt.invoke({"context":final_result,"question":query})

        return final_prompt    

