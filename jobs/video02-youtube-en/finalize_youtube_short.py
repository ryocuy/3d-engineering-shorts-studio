import json
import os
import re
import shutil
import subprocess
from PIL import Image, ImageDraw, ImageFont

JOB = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = "/Users/ryowoy/Documents/workspace"
FRAMES_DIR = os.path.join(JOB, "frames")
PREVIEWS_DIR = os.path.join(JOB, "previews")
WORDS_JSON = os.path.join(JOB, "words.json")
KEYWORDS_TXT = os.path.join(JOB, "keywords.txt")
VO_WAV = os.path.join(JOB, "vo_proc.wav")
FINAL_MP4 = os.path.join(WORKSPACE, "out", "how_youtube_streams_en_v1.mp4")
CLEAN_MP4 = os.path.join(WORKSPACE, "out", "how_youtube_streams_en_v1_clean_master.mp4")
FPS = 30
OFFSET = 0.25


def get_font(size=78):
    for p in (
        "/System/Library/Fonts/Supplemental/Arial Black.ttf",
        "/System/Library/Fonts/Supplemental/Impact.ttf",
    ):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def load_keywords():
    kws = set()
    if os.path.exists(KEYWORDS_TXT):
        with open(KEYWORDS_TXT, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) >= 2:
                    kws.add(parts[1].lower())
    return kws


def build_cards():
    with open(WORDS_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)
    words = data["words"]
    cards = []
    i = 0
    while i < len(words):
        sid, w1, s1, e1 = words[i]
        if i + 1 < len(words) and words[i + 1][0] == sid and len(w1) + len(words[i + 1][1]) <= 13:
            _, w2, s2, e2 = words[i + 1]
            cards.append((s1 + OFFSET, e2 + OFFSET, f"{w1} {w2}"))
            i += 2
        else:
            cards.append((s1 + OFFSET, e1 + OFFSET, w1))
            i += 1
    return cards


def draw_card_caption(img, text, font, kws):
    draw = ImageDraw.Draw(img)
    max_w = 820
    center_x = 80 + max_w / 2
    words = text.upper().split()
    space_w = draw.textlength(" ", font=font)

    lines, cur, cur_w = [], [], 0.0
    for w in words:
        ww = draw.textlength(w, font=font)
        add = ww if not cur else space_w + ww
        if cur and cur_w + add > max_w:
            lines.append(cur); cur = [w]; cur_w = ww
        else:
            cur.append(w); cur_w += add
    if cur:
        lines.append(cur)

    line_h = 88
    start_y = 1305 - ((len(lines) - 1) * line_h) // 2
    for li, lwords in enumerate(lines):
        widths = [draw.textlength(w, font=font) for w in lwords]
        total_w = sum(widths) + space_w * max(0, len(lwords) - 1)
        x = max(80, center_x - total_w / 2)
        y = start_y + li * line_h
        for w, ww in zip(lwords, widths):
            clean = re.sub(r"[^a-z0-9]", "", w.lower())
            col = (255, 224, 40) if clean in kws else (255, 255, 255)
            draw.text((x + 5, y + 5), w, font=font, fill=(0, 0, 0))
            draw.text((x, y), w, font=font, fill=col, stroke_width=9, stroke_fill=(0, 0, 0))
            x += ww + space_w


def draw_subscribe_badge(img, font_small):
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    d.rounded_rectangle([(240, 210), (760, 290)], radius=20, fill=(235, 35, 35, 235), outline=(255, 255, 255, 255), width=4)
    d.text((285, 232), "SUBSCRIBE FOR MORE 3D!", font=font_small, fill=(255, 255, 255, 255))
    return Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")


def run():
    os.makedirs(os.path.join(WORKSPACE, "out"), exist_ok=True)
    frames = sorted(f for f in os.listdir(FRAMES_DIR) if f.endswith(".jpg"))
    total = len(frames)
    cards = build_cards()
    kws = load_keywords()
    font_cap = get_font(78)
    font_sub = get_font(32)

    # 1. Clean Master
    subprocess.check_call([
        "ffmpeg", "-y", "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "f_%05d.jpg"),
        "-vf", "scale=1080:1920:flags=lanczos,unsharp=5:5:0.4:5:5:0.0,scale=out_color_matrix=bt709",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "fast",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-movflags", "+faststart", CLEAN_MP4
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("CLEAN_MASTER_OK:", CLEAN_MP4)

    # 2. Final MP4 with word-by-word cards + audio
    delay_ms = int(OFFSET * 1000)
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-s", "1080x1920", "-pix_fmt", "rgb24", "-r", str(FPS), "-i", "-",
        "-i", VO_WAV,
        "-filter_complex", f"[1:a]adelay={delay_ms}|{delay_ms},loudnorm=I=-14:TP=-1.0:LRA=7[aout]",
        "-map", "0:v", "-map", "[aout]",
        "-vf", "unsharp=5:5:0.4:5:5:0.0,scale=out_color_matrix=bt709",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "fast",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        FINAL_MP4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    ci = 0
    for fi, fname in enumerate(frames):
        t = fi / float(FPS)
        while ci < len(cards) and cards[ci][1] < t:
            ci += 1
        txt = cards[ci][2] if (ci < len(cards) and cards[ci][0] <= t <= cards[ci][1]) else ""
        img = Image.open(os.path.join(FRAMES_DIR, fname)).convert("RGB")
        if img.size != (1080, 1920):
            img = img.resize((1080, 1920), Image.Resampling.LANCZOS)
        if txt:
            draw_card_caption(img, txt, font_cap, kws)
        if fi >= int(total * 0.91):
            img = draw_subscribe_badge(img, font_sub)
        proc.stdin.write(img.tobytes())

    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("FFmpeg final encode failed")
    print("FINAL_MP4_OK:", FINAL_MP4)

    # 3. Auto-Clean raw frames & previews per AGENTS.md rule
    shutil.rmtree(FRAMES_DIR, ignore_errors=True)
    shutil.rmtree(PREVIEWS_DIR, ignore_errors=True)
    print("AUTO_CLEAN_OK")


if __name__ == "__main__":
    run()
