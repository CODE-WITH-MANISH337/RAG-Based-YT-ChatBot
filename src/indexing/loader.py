from youtube_transcript_api import YouTubeTranscriptApi , TranscriptsDisabled


class DocumentLoader:
    def __init__(self,video_id):
        self.video_id=video_id
    def load(self):
        try:
            transcript_list=YouTubeTranscriptApi(self.video_id,language=['en','hi']) 
            transcript=" ".join(chunk.text for chunk in transcript_list)
        except TranscriptsDisabled:
            print("Unable to Load the transcript try with different video")
                   