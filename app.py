from flask import Flask, render_template, request
from main import extract_video_id, get_transcript_text

app = Flask(__name__)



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
        print("error")
        return "Invalid YouTube URL"
    
    combined_text = get_transcript_text(video_id)

    
    return render_template("result.html", video_id = video_id , transcript = combined_text)

if __name__ == "__main__":
    app.run()