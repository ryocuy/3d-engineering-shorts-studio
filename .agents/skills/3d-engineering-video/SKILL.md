---
name: 3d-engineering-video
description: Membuat video vertikal 9:16 (60–75 detik) 3D Engineering Cutaway Explainer menggunakan Blender explainer_kit.py (dari davidalfasunarna/3d-engineering-video-claude-skills), narasi AI sinkron per kata, render-free scene_check.py, dan word-by-word captions 100% GRATIS di lokal Mac M1.
---

# 3D Engineering Video (Local Free Edition — Mac M1)

Adaptasi lokal gratis dari `davidalfasunarna/3d-engineering-video-claude-skills` menggunakan **Blender 5.3.1 lokal + `edge-tts` + `ffmpeg`** tanpa memerlukan akun berbayar Higgsfield.

- **Lokasi Kit:** `/Users/ryowoy/Documents/workspace/engineering-kit/kit/`
- **Referensi Wajib Sebelum Membuat Scene:** Baca `engineering-kit/kit/GUIDE.md` dan `engineering-kit/kit/API.md` (terutama aturan fungsi `explainer_kit.py`, `scene_extras.py`, dan `scene_template.py`).
- **Contoh Nyata:** Lihat 3 produksi asli di `engineering-kit/examples/` (`video01-septic-system-en`, `video02-swimming-pool-id`, `video03-crv-engine-id`).

## Alur Kerja Wajib (Urutan Ketat: Script → Voice → Word Timings → Scene & QA → Render)

### 1. Naskah & Fact-Check (`script.txt`)
- Tulis/rapikan naskah dalam format `S01|teks` (1 baris = 1 perubahan visual di layar).
- Tulis angka sebagai kata (*"fifty tons"*, *"six gigahertz"*) agar sinkronisasi per kata (*word timings*) akurat.
- Durasi ideal: **60–75 detik** (Inggris ~`kata / 2.7` detik, Indonesia ~`suku kata / 6.3` detik).
- Cek fakta teknis/angka lewat web search sebelum masuk ke scene.

### 2. Voiceover & Word Timings (100% Gratis Lokal)
- Generate narasi memakai `uvx --from edge-tts edge-tts` (Inggris US: `en-US-AndrewMultilingualNeural` rate `+18%` pitch `+4Hz`; Indonesia: `id-ID-ArdiNeural` atau `id-ID-GadisNeural`).
- Master audio dengan `ffmpeg` (`highpass=f=80`, `silenceremove`, `acompressor`, `loudnorm=I=-14:TP=-1.0:LRA=7`).
- Bangun `words.json` dari timing kata (`--write-subtitles` / alignment) agar setiap gerakan 3D dan transisi kamera dipicu tepat pada kata yang diucapkan.

### 3. Build Scene 3D Cutaway & Render-Free QA (`explainer_kit.py` + `scene_check.py`)
- Mulai dari `engineering-kit/kit/scene_template.py` menggunakan helper `explainer_kit.py` & `scene_extras.py` (satu set lokasi konsisten dengan sisi potongan/*cutaway* menghadap kamera).
- **Wajib jalankan scene checker tanpa render:**
  ```bash
  blender -b --python engineering-kit/kit/scene_check.py -- <scene>.py
  ```
  (atau `python3` jika dijalankan dalam environment `bpy`) untuk mendeteksi *camera jumps*, objek bocor, dan *flash* sebelum merender penuh.
- Render **contact sheet / keyframe preview** dan inspeksi langsung dengan `read_file` sebelum render penuh.

### 4. Render Lokal Hemat RAM & Disk (Mac M1 8GB)
- Gunakan **Blender 5.3.1 Eevee** (`720×1280` 8 samples, `use_raytracing = False` + HDRI/studio lights, lalu upscale tajam `Lanczos` + `unsharp` ke `1080×1920` 30fps via `ffmpeg`).
- Gabungkan audio master + **word-by-word captions** (`cards` 1–2 kata atau `phrases`, dengan batas aman `max_w = 820px` di Safe Zone Shorts).
- Simpan **Clean Master** (tanpa subtitle/suara) dan **Final MP4** di `out/`. **Wajib otomatis hapus** folder frame mentah (`frames/`, `previews/`) segera setelah MP4 final berhasil dibuat dan terverifikasi agar storage tetap bersih.
