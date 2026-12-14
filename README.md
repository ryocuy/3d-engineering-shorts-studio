# 3D Engineering Cutaway Shorts Studio (Local Free Edition)

Workflow produksi video vertikal **YouTube Shorts (1080×1920, 30fps)** bertema **3D Engineering Cutaway Explainer** yang berjalan **100% GRATIS di lokal Apple Silicon M1 (8 GB RAM)** menggunakan **Blender 5.3.1 + `edge-tts` + `ffmpeg`** dan **Antigravity Skills**.

Mengadaptasi [`davidalfasunarna/3d-engineering-video-claude-skills`](https://github.com/davidalfasunarna/3d-engineering-video-claude-skills) tanpa memerlukan kredit berbayar Higgsfield.

## Fitur Utama
- **Urutan Produksi Ketat:** `Script (S01|...)` → `Fact-Check` → `Voice (edge-tts)` → `Word Timings (words.json)` → `Blender Cutaway Scene (explainer_kit.py)` → `Preview Check` → `Render Final + Clean Master` → `Auto-Clean`.
- **Optimasi Mac M1 8 GB:** Render Eevee cepat (`720×1280` 8 samples) → upscale `Lanczos + unsharp` ke `1080×1920` 30fps BT.709 via `ffmpeg`.
- **YouTube Shorts Safe Zone & Retention:** Word-by-word cards captions (`max_w = 820px`, margin kanan `180px`, bawah `420px`) + Open-Loop Subscribe Hook.
- **Anti-Nyasar Rules (`AGENTS.md`):** Mengunci engine ke Blender + `uvx --from edge-tts edge-tts` (mencegah agent memakai HTML-to-video atau `edge-tts` versi lama yang rawan `403`).

## Struktur Repo
- `AGENTS.md` — Aturan wajib workspace
- `.agents/skills/` — Skills agen (`3d-engineering-video`, `reference-short-teardown`, `blender-eevee-shorts`, `blender-camera-cinematography`, `tech-hardware-director`, `shorts-audio-voiceover`, `hardware-asset-pipeline`)
- `jobs/` — Contoh 3 episode lengkap (`video01-wifi-en`, `video02-youtube-en`, `video03-iphone-crash-en`) berisi `script.txt`, `keywords.txt`, `words.json`, skrip scene Blender, dan skrip finalizer.

## Cara Setup di Mesin Baru (macOS)
```bash
# 1. Install dependencies
brew install uv ffmpeg
brew install --cask blender

# 2. Clone engineering-kit
git clone --depth 1 https://github.com/davidalfasunarna/3d-engineering-video-claude-skills.git engineering-kit
```
