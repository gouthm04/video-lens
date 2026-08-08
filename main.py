from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled


def extract_video_id(url):
    parsed = urlparse(url)

    if parsed.netloc == "youtu.be":
        video_id = parsed.path[1:]
        return video_id if video_id else None

    elif parsed.netloc in ("www.youtube.com", "youtube.com"):
        query = parse_qs(parsed.query)

        if "v" in query:
            return query["v"][0]
        return None

    return None


def get_transcript(video_id):
    try:
        ytt_api = YouTubeTranscriptApi()
        transcript_list = ytt_api.list(video_id)

        fallback_transcript = None
        selected_transcript = None

        for transcript in transcript_list:

            if fallback_transcript is None:
                fallback_transcript = transcript

            if transcript.language_code == "en" and not transcript.is_generated:
                selected_transcript = transcript
                break

        if selected_transcript is None:
            selected_transcript = fallback_transcript

        metadata = {
            "language": selected_transcript.language,
            "language_code": selected_transcript.language_code,
            "is_generated": selected_transcript.is_generated,
        }

        transcript = ytt_api.fetch(
            video_id,
            languages=[selected_transcript.language_code]
        )

        transcript_entries = []

        for snippet in transcript:
            transcript_entries.append({
                "text": snippet.text,
                "start": snippet.start,
                "duration": snippet.duration
            })

        result = {
            "transcript": transcript_entries,
            "error": None,
            "metadata": metadata
        }

        return result

    except TranscriptsDisabled:
        return {
            "transcript": None,
            "error": "This video doesn't have a transcript available."
        }


if __name__ == "__main__":
    url = input("YouTube URL: ")

    video_id = extract_video_id(url)

    if video_id:
        transcript = get_transcript(video_id)
        print(transcript)
    else:
        print("Error")