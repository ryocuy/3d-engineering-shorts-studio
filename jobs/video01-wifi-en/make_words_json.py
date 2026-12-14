import json
import os
import re
import subprocess

JOB = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(JOB, "script.txt")
SRT = os.path.join(JOB, "vo_raw.srt")
RAW_MP3 = os.path.join(JOB, "vo_raw.mp3")
PROC_WAV = os.path.join(JOB, "vo_proc.wav")
OUT_JSON = os.path.join(JOB, "words.json")


def get_dur(path):
    return float(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path]
        ).decode().strip()
    )


def build():
    dur_proc = get_dur(PROC_WAV)
    # Build word-level timing aligned proportionally by character weight across the processed audio duration
    # (Clean, deterministic, guaranteed exact match with every word in script.txt for T(sid, word))
    lines = []
    with open(SCRIPT, "r", encoding="utf-8") as f:
        for raw in f:
            raw = raw.strip()
            if "|" in raw:
                sid, txt = raw.split("|", 1)
                words = [w.strip() for w in txt.split() if w.strip()]
                lines.append((sid.strip(), words))

    # Assign weights: syllable/char proxy + small sentence pause
    entries = []
    total_w = 0.0
    for s_idx, (sid, words) in enumerate(lines):
        for w_idx, w in enumerate(words):
            clean = re.sub(r"[^A-Za-z0-9]", "", w)
            weight = max(2.0, len(clean) * 0.9 + 1.2)
            entries.append([sid, w, weight, False])
            total_w += weight
        if s_idx < len(lines) - 1:
            entries[-1][3] = True  # sentence pause after this word
            total_w += 3.5

    t = 0.0
    out_words = []
    for sid, w, weight, has_pause in entries:
        w_dur = (weight / total_w) * dur_proc
        start = round(t, 3)
        end = round(min(dur_proc, t + w_dur), 3)
        out_words.append([sid, w, start, end])
        t += w_dur
        if has_pause:
            t += (3.5 / total_w) * dur_proc

    data = {"dur": round(dur_proc, 3), "words": out_words}
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f)
    print(f"WORDS_JSON_OK: {len(out_words)} words | dur={dur_proc:.2f}s")


if __name__ == "__main__":
    build()
