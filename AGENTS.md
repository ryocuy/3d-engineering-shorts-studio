# 3D Engineering Cutaway Shorts Studio (Local Free Edition)

Workspace ini menggunakan **`engineering-kit/`** (dari `davidalfasunarna/3d-engineering-video-claude-skills`) yang diadaptasi untuk berjalan **100% GRATIS di lokal Apple Silicon M1 (8 GB RAM)** menggunakan **Blender 5.3.1 + `edge-tts` + `ffmpeg`**.

## Struktur Direktori
- `engineering-kit/` — Kit utama (`kit/explainer_kit.py`, `kit/scene_extras.py`, `kit/scene_check.py`, `kit/captions.py`, `kit/GUIDE.md`, `kit/API.md`, dan 3 contoh lengkap di `examples/`)
- `jobs/` — Folder kerja per episode (`jobs/video01/`, `jobs/video02/`, dst.)
- `assets/` — File HDRI & aset pendukung sementara
- `out/` — Hasil render MP4 final siap upload

## Aturan Produksi Wajib
1. Ikuti skill **`3d-engineering-video`** untuk urutan kerja ketat: *Script (`S01|...`) → Fact-Check → Voice (`edge-tts`) → Word Timings → Blender Cutaway Scene (`explainer_kit.py`) → Render-Free QA (`scene_check.py`) → Preview Contact Sheet → Render Final*.
2. Gunakan **Eevee cepat M1 8GB** (`720×1280` 8 samples → upscale `Lanczos + unsharp` ke `1080×1920` 30fps via `ffmpeg`).
3. Terapkan **YouTube Shorts Safe Zone** (subtitle auto word-wrap `max_w = 820px`, margin kanan `180px`, bawah `420px`) dan **Open-Loop Subscribe Hook** di 3–4 detik terakhir.
4. **Auto-Clean Wajib:** Segera setelah MP4 final berhasil dibuat dan terverifikasi (`FINAL_MP4_OK`), **selalu otomatis hapus** folder frame mentah (`frames/`, `previews/`) agar storage tetap lega.
5. **Pengunci Engine & TTS (Anti-Nyasar):** **DILARANG** memakai HyperFrames, Remotion, atau HTML-to-video di workspace ini — seluruh visual wajib dibuat di **Blender 5.3.1** menggunakan `engineering-kit/kit/explainer_kit.py`. Untuk voiceover wajib jalankan **`uvx --from edge-tts edge-tts`** (jangan memakai `edge-tts` global versi lama yang rawan `403`).
