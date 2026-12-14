---
name: shorts-audio-voiceover
description: Panduan penulisan naskah bergaya American high-energy (ala IShowSpeed / streamer US), generasi voiceover TTS US energik, sound design, dan mixing + subtitle FFmpeg untuk YouTube Shorts Tech Hardware.
---

# Shorts Audio, Voiceover & Sound Design (American High-Energy Style)

Gunakan skill ini saat membuat naskah suara, voiceover, efek suara (SFX), dan mixing audio untuk YouTube Shorts agar terasa hidup, cepat, dan adiktif — bukan seperti narasi robotik atau dokumenter membosankan.

## 1. Gaya Naskah: "American High-Energy Streamer"
Terinspirasi energi bicara ekspresif ala **IShowSpeed / kreator tech US Gen-Z**:
- **Bahasa & Logat:** American English kasual, ekspresif, ritme cepat (~160–185 kata/menit).
- **Kosa Kata & Hook:** Mulai dengan reaksi spontan atau pertanyaan mendadak:
  - *"Yo, hold up! Why is your SSD slowing down like crazy right now?!"*
  - *"Bro, look inside this chip—no way you didn't know this!"*
  - *"Wait, wait, wait... THAT'S why your PC is overheating?!"*
- **Struktur Kalimat:** Kalimat pendek (4–9 kata), ganti intonasi setiap 2 detik (naik → kaget → jelaskan cepat → punchline). Hindari kalimat formal seperti *"In this video, we will discuss..."*.
- **Tanda Baca untuk TTS:** Gunakan tanda seru (`!`), elipsis singkat (`...`), dan huruf kapital pada kata penekanan agar mesin TTS menaikkan dinamika nada secara alami.

## 2. Engine Voiceover (TTS) Logat Amerika Energik
- **Opsi Gratis (Rekomendasi Lokal):** **`edge-tts`** (Python) memakai voice neural US:
  - `en-US-AndrewMultilingualNeural` atau `en-US-GuyNeural` (atau `en-US-BrianNeural`).
  - Setelan wajib agar berenergi tinggi (tidak datar): `--rate=+18%` sampai `+25%`, `--pitch=+4Hz` sampai `+8Hz`.
  - Otomatis menghasilkan file `.vtt`/`.srt` per kata (*word boundary*) untuk sinkronisasi subtitle tanpa perlu transkrip ulang.
- **Opsi Studio/Freemium:** **ElevenLabs** (pilih voice pria Amerika muda yang ekspresif, set `Stability` di kisaran `0.25–0.35` dan `Style Exaggeration` agak tinggi agar emosinya meledak).

## 3. Mastering Audio & Sound Design (`ffmpeg`)
Jangan pernah upload suara TTS mentah tanpa diproses:
1. **Streamer Mic Processing (Vokal Punchy):**
   - Potong frekuensi rendah di bawah `80Hz` (`highpass=f=80`), tambah kompresor (`acompressor`) agar suara terdengar dekat, tebal, dan konsisten kerasnya.
   - Potong semua jeda hening antar kalimat (`silenceremove`) agar tempo rapat tanpa napas panjang.
2. **Layering SFX (Wajib):**
   - **Detik 0.0 (Hook):** *Sub-bass impact* / *glitch hit* bersamaan dengan teks hook pertama.
   - **Setiap Transisi Kamera / Whip Pan:** *Fast whoosh* (`-10dB` di bawah vokal).
   - **Saat Muncul Angka/HUD:** *Tech click / UI beep* singkat.
3. **Musik Latar (BGM) & Ducking:**
   - Gunakan beat ringan (phonk halus / dark synth / trap tech) dengan volume `-20dB` sampai `-24dB` di bawah vokal.
4. **Loudness Final:**
   - Normalisasi dengan `loudnorm=I=-14:TP=-1.0:LRA=7` agar suara maksimal dan jernih di speaker HP.

## 4. Subtitle Dinamis Anti-Potong di Safe Zone (Wajib Auto Word-Wrap)
- Tampilkan **2–3 kata per chunk** tepat di atas area deskripsi Shorts (`y ~ 1350px` pada resolusi `1080×1920`) dengan font tebal (`Arial Black` / `Impact`), warna putih dengan *outline* hitam tebal (`stroke_width=8`) + highlight Cyan/Merah/Emerald pada kata kunci.
- **Aturan Anti-Potong Kanan (WAJIB):** Batasi lebar teks maksimum **`820px`** (margin kiri `80px`, margin kanan `180px` agar tidak pernah menabrak tombol Like/Comment/Share Shorts). Wajib gunakan **auto word-wrap** ke 2–3 baris dan pusatkan setiap baris di `center_x = 490px` — jangan pernah merender satu baris tanpa mengecek lebar pikselnya.
