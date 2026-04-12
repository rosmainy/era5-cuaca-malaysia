---
title: SOP — Geospatial Information Systems (GIS) Standard
tags: [sop, gis, era5, geospatial]
version: 1.0.0
---

# SOP — Geospatial Information Systems (GIS) Standard

Dokumen ini merangkum standard industri dan peraturan FalakTech bagi pemprosesan data geospatial, visualisasi, dan integriti data.

## 1. Integrasi Data Hibrid (Triple-Hybrid Fusion)
- **Prinsip:** Jangan bergantung kepada satu sensor sahaja (cth: Satelit sahaja).
- **Standard:** Gunakan gabungan data ERA5 (Meteorologi), Sentinel-SAR (Satelit), dan OSINT (Berita/Media Sosial).
- **Logik Override:** Jika isyarat SAR dalam kawasan urban padat (Urban Double-Scattering) adalah tidak konklusif (N/A), gunakan isyarat OSINT dengan skor keyakinan > 0.7 sebagai penentu (*Ground Truth*).

## 2. Integriti Data Spasial (SICA Phase 3)
- **Pengesanan Anomali:** Sentiasa jalankan pengesanan outlier untuk data hujan grid-ke-negeri.
- **Ambang (Thresholds):**
    - Hujan Ekstrim: > 500mm/hari.
    - Anomali Spasial: Perbezaan > 2x purata kawasan jiran.
- **Metadata Fingerprinting:** Setiap larian pemprosesan MESTI menyertakan `sica_score` dan status integriti dalam metadata output.

## 3. Visualisasi dan Paparan (Layer 7)
- **Overlay Data:** Gunakan `folium.raster_layers.ImageOverlay` untuk menggabungkan lapisan TIFF ERA5 dengan sempadan GeoJSON.
- **Normalisasi Pixel:** Tukar data TIFF (float) kepada PNG (RGBA) dengan normalisasi pixel untuk memastikan ketepatan visual pada paparan web.
- **Interaktiviti:** Gunakan Streamlit Tabs untuk mengasingkan domain Radar (Data), Verifikasi (OSINT), dan Analisis B2B.

## 4. Pengendalian Fail ERA5 (.nc)
- **Pemuatan Dinamik:** Fail NetCDF MESTI dimuat secara dinamik berasaskan tarikh pilihan pengguna.
- **Fallback:** Sediakan fungsi fallback yang lancar jika fail untuk tarikh tertentu tidak dijumpai.
- **Unit Standard:** Sentiasa tukar unit hujan daripada meter (ERA5 default) kepada milimeter (mm) menggunakan faktor x1000.

---
*Didistilasi daripada Lessons #243, #244, #253, #256.*
