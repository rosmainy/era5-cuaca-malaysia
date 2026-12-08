---
title: SOP — Geospatial Information Systems (GIS) Standard
tags: [sop, gis, era5, geospatial]
version: 1.1.0
---

# SOP — Geospatial Information Systems (GIS) Standard

Dokumen ini merangkum standard industri dan peraturan FalakTech bagi pemprosesan data geospatial, visualisasi, dan integriti data.

## 1. Integrasi Data Hibrid (Triple-Hybrid Fusion)
- **Prinsip:** Jangan bergantung kepada satu sensor sahaja (cth: Satelit sahaja).
- **Standard:** Gunakan gabungan data ERA5 (Meteorologi), Sentinel-SAR (Satelit), dan OSINT (Berita/Media Sosial).
- **Sentinel-SAR:** Gunakan Sentinel-1 SAR (Synthetic Aperture Radar) untuk pengesahan banjir semasa cuaca buruk (awan tebal). Gunakan polarisasi VV. (Lesson #226)
- **Logik Override:** Jika isyarat SAR dalam kawasan urban padat (Urban Double-Scattering) adalah tidak konklusif (N/A), gunakan isyarat OSINT dengan skor keyakinan > 0.7 sebagai penentu (*Ground Truth*).
- **Urban Dynamic Penalty:** Gunakan penalti (x0.2) untuk isyarat SAR di kawasan CBD bagi mengelakkan ralat *urban double-scattering*. (Lesson #269)

## 2. Pemprosesan Data Spasial
- **Coordinate Order:** Shapely `Point` mengambil urutan (longitude, latitude). Sentiasa gunakan `Point(lon, lat)`. Jangan gunakan `Point(lat, lon)`. (Lesson #178)
- **Polygon Enclaves:** Untuk penentuan negeri yang mempunyai wilayah persekutuan (cth: Selangor/KL), poligon MESTI disusun mengikut luas menaik sebelum carian point-in-polygon. (Lesson #135)
- **Precision:** Gunakan maksimum 4 tempat perpuluhan untuk koordinat GeoJSON (~11m ketepatan) untuk mengurangkan saiz fail. (Lesson #196)
- **Mutation Safety:** Sentiasa lakukan `deepcopy` pada objek GeoJSON sebelum melakukan sebarang pengubahsuaian properties. (Lesson #197)
- **Test Validation:** Gunakan `representative_point()` atau sahkan koordinat terhadap poligon GeoJSON sebenar sebelum menulis ujian unit. (Sesi 21)

## 3. Integriti dan Prestasi Data
- **Outlier Detection:** Sentiasa jalankan pengesanan outlier untuk data hujan grid-ke-negeri.
- **Ambang (Thresholds):**
    - Hujan Ekstrim: > 500mm/hari.
    - Anomali Spasial: Perbezaan > 2x purata kawasan jiran.
- **Performance:** Gunakan `shapely` + `json` untuk pemprosesan geometri ringan. Elakkan dependensi `geopandas` jika tidak perlu. (Lesson #241)
- **Constants:** Gunakan `MALAYSIA_BBOX` dan pembolehubah tetap daripada `src/utils/constants.py`. (Lesson #244)

## 4. Visualisasi dan Paparan (Layer 7)
- **Overlay Data:** Gunakan `folium.raster_layers.ImageOverlay` untuk menggabungkan lapisan TIFF ERA5 dengan sempadan GeoJSON.
- **Normalisasi Pixel:** Tukar data TIFF (float) kepada PNG (RGBA) dengan normalisasi pixel untuk memastikan ketepatan visual pada paparan web.
- **Interaktiviti:** Gunakan Streamlit Tabs untuk mengasingkan domain Radar (Data), Verifikasi (OSINT), dan Analisis B2B.

---
*Didistilasi daripada Lessons #135, #178, #196, #197, #226, #241, #243, #244, #253, #256, #269.*
