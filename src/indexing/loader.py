from youtube_transcript_api import YouTubeTranscriptApi , TranscriptsDisabled
from langchain_core.documents import Document

class DocumentLoader:
    def __init__(self,video_id):
        self.video_id=video_id
    def load(self):
        try:
            transcript_list=YouTubeTranscriptApi().fetch(self.video_id,languages=['en','hi']) 
        except TranscriptsDisabled:
            raise ValueError("Unable to Load the transcript try with different video")
        transcript=" ".join(chunk.text for chunk in transcript_list)
        return Document(page_content=transcript,metadata={"video_id":self.video_id})


                   