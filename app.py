from flask import Flask, render_template, request
from main import extract_video_id, get_transcript

app = Flask(__name__)

@app.template_filter("timestamp")
def format_timestamp(seconds):

    minutes = int(seconds // 60)
    sec = int(seconds % 60)
    
    return f"{minutes:02}:{sec:02}"

@app.route("/")
def home_page():
    return render_template('index.html', name="Alice")


@app.route("/about")
def about_us():
    return "<p>A YouTube Summarising Tool.</p>"


@app.route("/analyze", methods = ['POST'])
def analyze():
    url = request.form.get('url','')
    video_id = extract_video_id(url)
    
    if not video_id:
        return "Invalid YouTube URL"
    
    transcript_result = get_transcript(video_id)

    if transcript_result["error"]:
        return transcript_result["error"]
    
    return render_template("result.html", video_id = video_id , transcript = transcript_result["transcript"])

if __name__ == "__main__":
    app.run()