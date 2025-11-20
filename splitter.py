import subprocess
import json

def transcribe_audio(video_path):
    command = [
        "whisper",
        video_path,
        "--model", "medium",
        "--output_format", "json"
    ]
    subprocess.run(command)

    with open(video_path.replace(".mp4", ".json"), "r", encoding="utf-8") as f:
        data = json.load(f)

    # Combine all text
    return data["text"]

from config import API_KEY