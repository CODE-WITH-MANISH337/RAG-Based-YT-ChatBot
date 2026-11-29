from langchain_core.prompts import PromptTemplate


class PromptBuilder:
    def __init__(self):
        self.prompt=PromptTemplate(
            template="""
You are a helpful assistant.
      Answer ONLY from the provided transcript context.
      If the context is insufficient, just say you don't know.

      {context}
      Question: {question}""",  
      input_variables=['context','question']
        )
    @staticmethod    
    def format_docs(retrieved_docs):
        context_text= "\n\n".join(doc.page_content for doc in retrieved_docs)
        return context_text

