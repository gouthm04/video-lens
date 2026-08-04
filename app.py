from flask import Flask, render_template, request

app = Flask(__name__)



@app.route("/")
def home_page():
    return render_template('index.html')


@app.route("/about")
def about_us():
    return "<p>A YouTube Summarising Tool.</p>"


@app.route("/analyze", methods = ['POST'])
def analyze():
    url = request.form.get('url','')
    print(url)
    return "Recived🎉"

if __name__ == "__main__":
    app.run()