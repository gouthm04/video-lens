from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url):
    parsed = urlparse(url)

    if parsed.netloc == "youtu.be":
        return parsed.path[1:]
    else:
        query = parse_qs(parsed.query)
        return query['v'][0]





url = input("YouTube URL: ")

video_id = extract_video_id(url)

print("Video ID:", video_id)



# ytt_api = YouTubeTranscriptApi()
# transcript = ytt_api.fetch(video_id)
# print(transcript)
# print(type(transcript))



#url = "https://youtu.be/68laOeExSXk?si=l4KGyQdyWTO9xITr"
#url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"





