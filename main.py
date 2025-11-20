from transcribe import transcribe_audio
from splitter import split_text
from video_editor import cut_video

VIDEO_PATH = "input/video.mp4"

def main():
    print("Transcribing video...")
    transcript = transcribe_audio(VIDEO_PATH)

    print("Splitting transcript...")
    clips = split_text(transcript)

    print("Generating shorts...")
    for i, clip in enumerate(clips):
        cut_video(VIDEO_PATH, clip["start"], clip["end"], f"output/clip_{i}.mp4")

    print("Done! All shorts are saved.")

if __name__ == "__main__":
    main()