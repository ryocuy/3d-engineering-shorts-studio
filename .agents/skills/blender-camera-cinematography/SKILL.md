---
name: blender-camera-cinematography
description: Teknik sinematografi kamera produk 3D profesional di Blender (Bezier rig, speed ramp, whip pan, focal length 85-135mm, rack focus DoF, camera markers, dan handheld micro-noise) untuk retensi maksimal di YouTube Shorts.
---

# Blender Pro Product Camera Cinematography

Jangan pernah menggerakkan kamera hanya dengan keyframe linear atau bezier default yang lambat di awal/akhir ("cheap 3D look"). Terapkan 6 teknik animator produk komersial berikut di setiap scene Blender:

## 1. Rigging Kamera: Empty Target + Bezier Path
- Buat objek `Empty (Plain Axes)` tepat di titik fokus komponen hardware.
- Pasang constraint **`TRACK_TO`** (atau `DAMPED_TRACK`) pada kamera mengarah ke `Empty` tersebut (`track_axis = 'TRACK_NEGATIVE_Z'`, `up_axis = 'UP_Y'`) agar subjek selalu terkunci presisi di tengah Safe Zone.
- Untuk orbit atau gerakan melengkung, gunakan **Bezier Curve (`FOLLOW_PATH`)** alih-alih keyframe XYZ mentah.

## 2. Speed Ramping (Graph Editor F-Curve)
- Hindari kecepatan konstan. Gunakan kurva eksponensial/curam: **masuk cepat (snap-in) → melambat dramatis (slow-crawl) saat menyorot detail → keluar cepat (snap-out)**.
- Di `bpy`, ubah tipe handle keyframe (`keyframe.handle_left_type = 'FREE'` / `'ALIGNED'`) untuk membuat kemiringan curam pada fase transisi (3–6 frame) dan mendatar pada fase hero shot.

## 3. Whip Pan Transition + Motion Blur
- Untuk berpindah antar komponen dalam 1 kamera (tanpa cut kasar), buat perpindahan rotasi atau *path evaluation* ekstrem dalam **3–5 frame**.
- **Wajib aktifkan Motion Blur** di Eevee/Cycles dengan `shutter = 0.70 – 1.0` agar geseran cepat menghasilkan *smear* sinematik alami, bukan patah-patah digital.

## 4. Lensa Produk (85mm–135mm), Dolly Zoom & Rack Focus
- **Focal Length Standar Hero Shot:** Gunakan **`85mm` – `135mm`** untuk memipihkan perspektif dan menghilangkan distorsi lebar (membuat chip, heatsink, dan PCB terlihat mahal). Gunakan `35mm–50mm` hanya untuk *establishing wide shot*.
- **Dolly Zoom (Efek Vertigo):** Animasikan kamera mundur sambil menaikkan `lens` (misal `50mm → 85mm`) untuk memberi tekanan dramatis pada bagian komponen penting.
- **Rack Focus (DoF):** Aktifkan `cam.dof.use_dof = True`, `aperture_fstop = 2.8 – 4.0`, dan animasikan `cam.dof.focus_distance` (atau `focus_object` ke Empty sekunder) untuk memindahkan ketajaman dari bagian depan ke chip di belakang.

## 5. Multi-Camera Markers (Tanpa Timeline Berantakan)
- Untuk pergantian *angle* cepat setiap 1.5–2.5 detik (Wide Spin → Whip Pan → Macro Close-up → Top-Down Exploded), buat **beberapa kamera terpisah** (`Cam_Hook`, `Cam_Explode`, `Cam_Macro`) lalu ikat ke **Timeline Markers** (`scene.timeline_markers`) agar perpindahan *cut* presisi di frame yang tepat.

## 6. Subtle Handheld Micro-Noise
- Hilangkan kesan "terlalu robotik/CGI" dengan menambahkan **Noise Modifier** ringan pada F-Curve rotasi X/Y kamera (`strength = 0.002 – 0.005`, `scale = 25 – 40`). Cukup terasa organik seperti kamera studio di atas *slider/gimbal*, tidak berlebihan seperti gempa.
