---
name: reference-short-teardown
description: Membedah video Shorts/TikTok/Reels referensi menjadi angka gaya terukur (pace, caption style, camera cuts, struktur beat, audio) menggunakan engineering-kit/kit/ref_teardown.py tanpa menyalin karya orang lain.
---

# Reference Short Teardown (Local Mac Edition)

Gunakan `/Users/ryowoy/Documents/workspace/engineering-kit/kit/ref_teardown.py` untuk menganalisis format video referensi yang diberikan user:

```bash
T=/Users/ryowoy/Documents/workspace/engineering-kit/kit/ref_teardown.py
uv run --with numpy --with pillow --with scipy python3 "$T" probe  src.mp4
uv run --with numpy --with pillow --with scipy python3 "$T" sheets src.mp4 out/sheets 1 6 6
uv run --with numpy --with pillow --with scipy python3 "$T" motion src.mp4
uv run --with numpy --with pillow --with scipy python3 "$T" audio  src.mp4
```

## Aturan Ketat
- Hanya ambil **format grammar** (durasi, tempo kata/detik, gaya caption, pola kamera, fungsi tiap beat: hook → masalah-solusi → fakta mengejutkan → penutup).
- **DILARANG menyalin** kalimat, karakter, footage, atau audio dari video referensi. Semua fakta harus dicek ulang dari sumber independen dan ditulis ulang 100% orisinal.
