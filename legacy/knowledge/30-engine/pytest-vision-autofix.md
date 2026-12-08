---
title: Auto-Fix Bergambar Pytest Workflow
tags: [pytest, vision, automation, quality]
date: 2026-04-03
status: production
---

# Auto-Fix Bergambar Pytest Workflow

Dokumentasi ini menerangkan aliran kerja automatik untuk membaiki ralat ujian Pytest menggunakan keupayaan Vision ejen.

## Workflow

1. **Trigger**
   - Fail imej *screenshot* (cth: `.png`, `.jpg`) diletakkan di dalam direktori `tests/screenshots/`.
   - Imej ini biasanya mengandungi paparan ralat dari terminal atau IDE (PyCharm inspection).

2. **Parse**
   - Ejen akan mengesan fail imej baru.
   - Menggunakan keupayaan Vision, ejen menganalisis gambar untuk mengekstrak:
     - Stacktrace ralat.
     - Mesej ralat yang spesifik.
     - Nama fail dan nombor barisan kod yang bermasalah.

3. **Root Cause & Fix**
   - Ejen mengenal pasti punca ralat berdasarkan analisis imej.
   - Ejen mencari kod yang sepadan di dalam direktori `src/` atau `tests/`.
   - Ejen melakukan pembetulan kod secara automatik.

4. **Validate**
   - Jalankan `pytest` untuk mengesahkan pembetulan.
   - Pastikan ujian yang gagal sebelum ini kini lulus (GREEN).

5. **Cleanup**
   - Setelah ujian lulus, ejen memadam fail imej dari `tests/screenshots/` untuk mengekalkan kebersihan repositori.

## Peraturan Penting
- Jangan meminta salinan teks daripada Tuan jika imej telah disediakan.
- Gunakan Lesson #207 sebagai rujukan utama.
