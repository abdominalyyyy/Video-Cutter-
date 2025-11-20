from flask import Flask, render_template, request, send_from_directory
import os
from clipper import process_video

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    url = request.form.get("video_url")
    if not url:
        return "Please enter a link."

    output_files = process_video(url)

    return render_template("index.html", done=True, files=output_files)

@app.route("/download/<filename>")
def download(filename):
    return send_from_directory("output", filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)