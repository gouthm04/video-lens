from urllib.parse import urlparse, parse_qs



def extract_video_id(url):
    parsed = urlparse(url)
    query = parse_qs(parsed.query)
    return query['v'][0]





url = input("YouTube URL: ")

video_id = extract_video_id(url)
print("Video ID:", video_id)