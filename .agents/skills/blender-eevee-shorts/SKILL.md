---
name: blender-eevee-shorts
description: Panduan teknis mengatur Blender (Eevee Next, HDRI, kamera sinematik, exploded view, render 1080x1920) dan Blender MCP di Apple M1 8GB RAM.
---

# Blender Eevee Shorts Production Guide

Gunakan panduan ini saat mengontrol Blender lewat **Blender MCP** atau skrip Python `bpy` headless.

## 1. Setup Scene Standar Shorts (1080×1920)
- `scene.render.resolution_x = 1080`
- `scene.render.resolution_y = 1920`
- `scene.render.fps = 30`
- `scene.render.engine = 'BLENDER_EEVEE_NEXT'` (atau `'BLENDER_EEVEE'` tergantung versi Blender)
- **Color Management:** `View Transform = 'AgX'` (atau `'Filmic'`), `Look = 'Medium High Contrast'` untuk nuansa iklan produk profesional.

## 2. Pencahayaan Studio Anti-Generic
1. Muat **World HDRI** (`.hdr`/`.exr` studio) dengan rotasi yang pas agar pantulan logam heatsink dan PCB terlihat hidup.
2. Tambahkan **3-Point / Rim Light**: Area Light utama di depan-atas, dan Rim Light berwarna aksen (biru `#38BDF8` atau oranye `#F97316`) dari belakang-samping untuk memisahkan siluet hardware dari latar gelap (`#05070B`).
3. Aktifkan **Depth of Field** pada kamera dengan `F-Stop = 2.8 – 4.0` dan fokus diarahkan ke objek Empty target agar transisi fokus mulus.

## 3. Teknik Animasi Hardware
- **Exploded View:** Kelompokkan bagian model (Heatsink, Fan, PCB, Die) dan beri keyframe lokasi Z dengan kurva **Bezier (Ease In-Out)**.
- **Kamera Dinamis:** Hindari kamera diam. Buat gerakan orbit perlahan atau *macro push-in* dengan pemotongan adegan (*camera cut*) setiap 1.5 – 2.5 detik.
- **VLM Visual Check:** Sebelum render final, selalu render 1 frame preview (`viewport` atau frame tunggal) untuk memastikan objek tidak terpotong di tepi layar 9:16 dan berada di dalam YouTube Shorts Safe Zone.

## 4. Optimasi Render Cepat M1 8GB & Anti-Collision Checklist
- **Mode Render Cepat Tanpa Turun Kualitas:** Render Blender di `720×1280`, `30fps`, `taa_render_samples = 8`, `use_raytracing = False` (andalkan refleksi specular HDRI 2K + `AgX - Medium High Contrast` + `exposure = -0.35`), lalu upscale tajam ke `1080×1920` via `Lanczos` + `unsharp=5:5:0.45:5:5:0.0` di `ffmpeg`. Kecepatan di M1 8GB mencapai **~0.35–0.45 detik/frame**.
- **Anti-Tabrakan Kamera & Objek:**
  - Semua komponen yang terangkat (*exploded view*) wajib digeser ke satu kuadran bersih (misal `+X / +Z`), sedangkan seluruh jalur kamera berada di kuadran berlawanan (`-X / -Y`).
  - Jika ada shot dari sisi depan/bawah (`-Z`), posisikan lantai studio jauh di bawah kamera (misal `z = -18.0`) agar tidak menghalangi lensa.
  - Partikel/efek yang sedang tidak aktif wajib disembunyikan dengan `scale = (0.0001, 0.0001, 0.0001)` di dalam objek agar tidak bocor ke frame hook.
- **Auto-Clean Storage:** Segera setelah MP4 final terverifikasi berhasil dibuat, **selalu otomatis hapus** folder `out/frames_<slug>/` dan `previews/` agar storage Mac tetap bersih.

## 5. Render Headless Cepat via Terminal
```bash
blender -b scenes/<project>.blend -o out/frames_<slug>/frame_#### -a
```
