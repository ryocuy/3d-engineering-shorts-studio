---
name: hardware-asset-pipeline
description: Wajib digunakan sebelum membuat scene 3D hardware di Blender. Mengatur pengambilan aset 3D asli (.glb/.fbx) dari Sketchfab/Poly Haven/BlenderKit atau CAD presisi (build123d), melarang keras pembuatan hero hardware dari kotak primitif polos.
---

# Hardware 3D Asset Pipeline (Anti-Primitive Rule)

## 1. Aturan Utama (DILARANG Bikin Hero Hardware dari Kubus Polos)
- **JANGAN PERNAH** membangun objek hero rumit (smartphone, baterai pouch Li-Ion, GPU RTX, motherboard, kipas laptop, kamera) hanya dari primitif `bpy` (`primitive_cube_add` / `primitive_cylinder_add`) — hasilnya terlihat seperti blok mainan saat *macro close-up*.
- Selalu gunakan **model 3D `.glb` / `.fbx` asli buatan 3D artist** (dari **Sketchfab** via `mcp-for-blender`, **Poly Haven**, atau folder `assets/`).

## 2. Alur Kerja Aset via Blender MCP
1. Cari aset hardware berlisensi gratis/CC di Sketchfab lewat tool MCP `blender`:
   - Contoh query: `"iphone 16 pro"`, `"smartphone battery"`, `"rtx gpu"`, `"nvme ssd"`, `"motherboard"`.
2. Impor `.glb` ke scene, rapikan skala dan orientasi, lalu pisahkan part (*separate by loose parts / hierarchy*) untuk animasi **exploded view**.
3. Gunakan **Poly Haven HDRI 2K** (`studio_small_08` / `studio_small_09`) dan material PBR realistis (atau **BlenderKit**) untuk refleksi logam/kaca.
4. **Kapan `bpy` prosedural boleh dipakai?**
   - Hanya untuk **efek visualisasi internal/ilmiah** di atas/dalam model asli (misal aliran partikel data, gelombang panas, layar HUD OLED, atau diagram 3D pendukung).

## 3. Alternatif CAD Teknik Presisi (`build123d`)
- Jika aset komponen mekanik spesifik tidak tersedia di Sketchfab (misal struktur mikro *cutaway* elektroda baterai atau sirip heatsink CNC khusus), gunakan Python **`build123d`** untuk membuat geometri solid CAD yang presisi (*fillet/chamfer* nyata) lalu ekspor ke `.glb` sebelum diimpor ke Blender.
