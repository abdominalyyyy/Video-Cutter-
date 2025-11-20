import os
import yt_dlp
from transcribe import transcribe_audio
from splitter import split_text
from video_editor import cut_video

def download(url):
    print("Downloading video…")

    ydl_opts = {
        "outtmpl": "input.mp4",
        "format": "mp4"
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return "input.mp4"

def process_video(url):
    video_path = download(url)

    print("Transcribing…")
    text = transcribe_audio(video_path)

    print("Splitting…")
    clips = split_text(text)

    if not os.path.exists("output"):
        os.mkdir("output")

    output_files = []

    for i, c in enumerate(clips):
        out = f"clip_{i}.mp4"
        cut_video(video_path, c["start"], c["end"], f"output/{out}")
        output_files.append(out)

    return output_files

# تشغيل من سطر الأوامر
if __name__ == "__main__":
    import sys
    url = sys.argv[1]
    process_video(url)