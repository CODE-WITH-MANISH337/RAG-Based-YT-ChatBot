from pipeline import RAGPipeline
from dotenv import load_dotenv
load_dotenv()
pipeline=RAGPipeline(video_id="hZ4a4NgM3u0")

pipeline.build()

while True:
    question=input("\nAsk the question :")
    if question.lower()=="exit":
        break
    print(pipeline.ask(question))
    