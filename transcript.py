from youtube_transcript_api import YouTubeTranscriptApi
video_id="oHg5SJYRHA0" 
yt_api=YouTubeTranscriptApi()

#fetch the transcript
transcript=yt_api.fetch(video_id)
#convert the transcript into plain text
text=" ".join(
    snippet.text for snippet in transcript
)
print(text)