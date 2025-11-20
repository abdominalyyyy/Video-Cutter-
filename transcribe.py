def split_text(text, max_chars=180):
    words = text.split()
    clips = []
    current = []

    start_time = 0
    fake_time_per_word = 0.35

    for w in words:
        current.append(w)
        if len(" ".join(current)) >= max_chars:
            end_time = start_time + len(current) * fake_time_per_word

            clips.append({
                "start": start_time,
                "end": end_time,
                "text": " ".join(current)
            })

            start_time = end_time
            current = []

    return clips