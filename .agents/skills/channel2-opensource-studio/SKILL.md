---
name: channel2-opensource-studio
description: End-to-end automated workflow for CHANNEL2 — researching trending GitHub open-source projects, controlling macOS to run live demos, recording polished screencasts via deskagent/MCP, generating global English voiceovers, and rendering final 16:9 or 9:16 videos.
---

# CHANNEL2 — Autonomous Open-Source Video Studio (Global)

Use this skill whenever the user asks to research, demo, record, or produce a video for **CHANNEL2** (`/Users/ryowoy/Documents/workspace/CHANNEL2`).

## Workspace Layout
- `CHANNEL2/research/` — GitHub Trending JSON & Markdown snapshots
- `CHANNEL2/demos/` — Temporary cloned open-source projects for live demos (clean up old repos to save disk space on M1 8GB)
- `CHANNEL2/recordings/` — Raw screen recordings from `deskagent` or `macos-screencap` MCP
- `CHANNEL2/hyperframes/` — HyperFrames HTML/CSS/JS video compositions (intros, motion-graphic overlays, full Shorts edits)
- `CHANNEL2/audio/` — Generated English voiceovers (`.mp3`) and synced subtitles (`.srt`)
- `CHANNEL2/scripts/` — Automation scripts (`fetch_trending.py`, `generate_vo.py`, `post_process.py`)
- `CHANNEL2/out/` — Final rendered MP4 videos and YouTube metadata (`title`, `description`, `chapters`)

## Installed Tools & MCP Servers
1. **`deskagent` + `desktop-recorder` skill** (`.agents/skills/desktop-recorder/SKILL.md`):
   - Preferred for reproducible, polished screencasts with click ripples, cursor sprites, smooth zoom, speedups, and captions.
   - Follow the golden rule: `explore -> screenplay.json -> dry-run -> record -> edit -> export`.
2. **`hyperframes` CLI + HyperFrames Core Skills**:
   - Open-source HTML/CSS/JS video editor for AI agents (`hyperframes init`, `hyperframes preview`, `hyperframes render`).
   - Use it to turn raw screen recordings into high-retention global videos with animated GitHub repo cards, star counters, kinetic captions, lower-thirds, and transitions.
3. **`macos-screencap` MCP** (`npx -y macos-screencap-mcp`):
   - Native ScreenCaptureKit MCP for quick window/display recording directly into `CHANNEL2/recordings/`.
4. **`munim-computer-use` MCP** (`npx -y munim-computer-use`):
   - Accessibility-first macOS desktop control MCP (clicking, typing, window management, Chrome control).
5. **Python (`uv`) + FFmpeg (`h264_videotoolbox`)**:
   - Fast hardware-accelerated rendering on Apple Silicon M1.

## Standard 5-Step Production Pipeline

### Step 1 — Discover Trending Open-Source Projects
```bash
cd /Users/ryowoy/Documents/workspace/CHANNEL2
uv run python scripts/fetch_trending.py --since daily --limit 15
```
Review the generated Markdown report in `CHANNEL2/research/`, pick a high-appeal repo for a global developer audience, and read its README.

### Step 2 — Prepare Live Demo Environment
- Clone the chosen repo into `CHANNEL2/demos/<repo-name>`.
- Install dependencies and verify it actually runs cleanly before recording.
- Normalize window sizes/themes (dark mode, large readable terminal font, clean browser window).

### Step 3 — Script & Screenplay (Global English)
- Write a concise, high-retention English script (hook in first 3–5 seconds, clear problem → live demo → verdict).
- Draft a `screenplay.json` (using `desktop-recorder` skill) OR orchestrate live demo steps via `munim-computer-use` + `macos-screencap`.

### Step 4 — Record & Generate Voiceover
- Record the live demo (`deskagent record` or `macos-screencap`).
- Generate global English voiceover + `.srt`:
```bash
cd /Users/ryowoy/Documents/workspace/CHANNEL2
uv run python scripts/generate_vo.py \
  --script-file research/<slug>_script.txt \
  --out audio/<slug>.mp3 \
  --voice en-US-AndrewMultilingualNeural \
  --rate "+8%"
```

### Step 5 — Edit, Motion Graphics & Export (HyperFrames + FFmpeg)
Choose the rendering strategy based on video length (optimized for Apple M1 8 GB RAM):
- **YouTube Shorts (30–60s, 9:16):** Compose and render the full video inside `CHANNEL2/hyperframes/<slug>/` (`hyperframes init` → embed `recordings/<slug>.mp4` + `audio/<slug>.mp3` + kinetic captions/repo card → `hyperframes render` → copy final MP4 to `CHANNEL2/out/`).
- **YouTube Long-Form (5–10m, 16:9) — Hybrid M1-Safe Mode:**
  1. Render short high-impact motion graphic segments (5–20s Intro repo card, animated architecture/star charts, Outro) in `CHANNEL2/hyperframes/<slug>/`.
  2. Assemble the main screen recording + VO + BGM + HyperFrames clips using FFmpeg (`h264_videotoolbox`):
```bash
cd /Users/ryowoy/Documents/workspace/CHANNEL2
uv run python scripts/post_process.py \
  --video recordings/<slug>.mp4 \
  --audio audio/<slug>.mp3 \
  --srt audio/<slug>.srt \
  --format 16:9 \
  --out out/<slug>_final.mp4
```
Use `--format 9:16` for fast FFmpeg-only Shorts fallback (blurred background + Safe Zone caption margin).

## Approved Visual Design Standard (Super-Clean Editorial — ZERO AI Slop)
ALWAYS enforce this exact visual design system on every HyperFrames scene and video overlay:
- **Palette:** Pure matte obsidian ground (`#0A0A0B`), architectural surface (`#121215`), `1px solid #26262A` hairline dividers, primary ink `#F5F5F7`, secondary silver `#8E8E93`, muted `#52525B`. Use at most **ONE** disciplined accent (`#3B82F6`) sparingly for a winning metric or callout bar.
- **Strictly Banned:** NO rainbow gradients, NO neon glows or purple/cyan radial blobs, NO emojis (`⭐`, `⚡`, `✗`, `✓`) inside slides/cards, NO bouncy cartoon animations (`back.out`).
- **Typography & Layout:** Left-aligned Swiss/editorial hierarchy using `Inter` + `JetBrains Mono` with tabular numerals (`font-variant-numeric: tabular-nums`), minimum body/label font size `28px`, top chapter header bar (`01 / SECTION`), and thin `2px` bottom progress line.
- **Motion:** Understated precision (`expo.out`, `power3.out`, masked line reveals).
- **Reusable Templates:** Copy and adapt from `.agents/skills/channel2-opensource-studio/templates/`:
  - `intro_repo_card.html` (Cold open + GitHub repo spec card)
  - `architecture_spec.html` (Two-column spec table + 3-step pipeline)
  - `benchmark_bars.html` (Horizontal telemetry bars + callout note)
  - `outro_verdict.html` (Clean verdict + subscribe end slate)

## Full Host Mode (Autonomous Presenter + Cursor Control)
When the user asks AGY IDE to act as **Full Host**:
1. **Narrator Persona:** First-person global English tech host explaining what is happening live on screen (*"Look right here at..."*, *"Watch what happens when I run..."*).
2. **Cursor & UI Choreography:** Drive the live macOS screen using `munim-computer-use` MCP (visual agent pointer, click, scroll, type, zoom) or `deskagent control` / `desktop-recorder` (deterministic `screenplay.json` with click ripples, cursor sprites, and auto-zoom).
3. **Screen Capture:** Record the live hosted demo using native macOS `screencapture -v -x -V <sec>` (rock-solid Retina 60fps on macOS 27+) or `macos-screencap` MCP.
4. **Sync & Polish:** Align host voiceover (`edge-tts`) to every cursor movement/demo beat, wrap with Super-Clean HyperFrames chapter cards, and render final 1080p MP4 via FFmpeg `h264_videotoolbox` + merged `.srt` for YouTube CC.

## M1 8 GB Hygiene Rules
- Always use `h264_videotoolbox` (hardware encoder) in FFmpeg.
- Keep HyperFrames renders short (≤60s per composition) on 8 GB RAM; concat multiple segments with FFmpeg for long videos.
- Delete temporary repos in `CHANNEL2/demos/` and raw multi-GB captures after final export is verified.
