from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled



def extract_video_id(url):
    parsed = urlparse(url)

    if parsed.netloc == "youtu.be":
        video_id = parsed.path[1:]
        if video_id:
            return video_id
        else:
            return None
        
    elif parsed.netloc == "www.youtube.com" or parsed.netloc == "youtube.com":
        query = parse_qs(parsed.query)
        

        if "v" in query:
            return query['v'][0]
        else:
            return None
        
    else:
        return None
        


# https://youtu.be/68laOeExSXk?si=l4KGyQdyWTO9xIT
# https://www.youtube.com/watch?v=dQw4w9WgXcQ
# https://youtu.be/WlLKtdEXpqc?si=jrcZkBB577LAgVcq
# https://www.youtube.com/watch?v=oubaCnALXbs&list=PLkzRvHUjsnZQGm3rWS9JlVkzNTuoSlGCq  that has no transcript 





def get_transcript_text(video_id):
    try:
        ytt_api = YouTubeTranscriptApi()
        transcript_list = ytt_api.list(video_id)

        fallback_language = None
        lan_code = None

        for transcript in transcript_list:
            
            if fallback_language is None:
                fallback_language = transcript.language_code

            if transcript.language_code == 'en' and not transcript.is_generated:
                lan_code = transcript.language_code
                break

        if lan_code is None:
            lan_code = fallback_language
            

        print("Selected language:", lan_code)
        transcript = ytt_api.fetch(video_id,languages=[lan_code])


        texts = []

        for snippet in transcript:

            texts.append(snippet.text)


        combined_text = " ".join(texts)

        return combined_text
    except TranscriptsDisabled:
        combined_text = "This video doesn't have a transcript available."
        return combined_text





if __name__ == "__main__":
    url = input("YouTube URL: ")

    video_id = extract_video_id(url)

    if video_id:
        combined_text = get_transcript_text(video_id)
    else:
        print("Error")
        exit()

    print(combined_text)




