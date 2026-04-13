---
title: SOP — ERA5 Data Processing & Aggregation
tags: [sop, era5, aggregation, ensemble]
version: 1.1.0
---

# SOP — ERA5 Data Processing & Aggregation

Dokumen ini merincikan standard pemprosesan data mentah ERA5 (NetCDF) ke dalam bentuk agregasi yang berguna untuk analisis cuaca.

## 1. Strategi Agregasi Pintar (Smart Reduction)
- **Pengendalian Ensemble:** Jika dimensi `number` (ensemble members) dikesan, ia MESTI dikurangkan menggunakan `mean()` terlebih dahulu untuk mengelakkan ralat gandaan (*multiplier error*). (Lesson #268)
- **Pengumpulan Masa (Time Accumulation):** Untuk pembolehubah hujan (`tp`), gunakan `sum()` pada dimensi masa untuk mendapatkan jumlah harian. Untuk pembolehubah suhu (`t2m`), gunakan `mean()`.
- **Dynamic Dispatcher:** Sistem harus mengesan kaedah agregasi daripada atribut `cell_methods` dalam fail NetCDF. Jika tiada, gunakan fallback berasaskan nama pembolehubah. (Lesson #268)

## 2. Pengurusan Dimensi dan Data (Dimensionality)
- **Spatial Consistency:** Kekalkan dimensi `latitude` dan `longitude` sehingga fasa agregasi spatial grid-ke-negeri.
- **Traceability:** Rekodkan setiap langkah agregasi dalam metadata (cth: `ensemble:mean -> time:sum`) untuk tujuan audit.
- **Unit Conversion:** ERA5 `total_precipitation` adalah dalam METER. Sentiasa darab dengan 1000 untuk menukar ke milimeter (mm). (Lesson #239)
- **Consistent Naming:** Gunakan nama pembolehubah yang konsisten (cth: sentiasa gunakan `ds` untuk Dataset, bukan campur `dataset` dan `ds`) di seluruh fungsi. (Lesson #176)
- **Variable Initialization:** Sentiasa mulakan pembolehubah (initialize) sebelum blok bersyarat (if/else) untuk mengelakkan `UnboundLocalError`. (Lesson #137/39B)
- **API Purpose:** Sentiasa sahkan tujuan fail sebelum rujukan. `proxy_v3.py` adalah proksi AI API, BUKAN proksi data ERA5. (Lesson Sesi 24)

## 3. Integrasi Persekitaran (Environment & API)
- **WSL2 Credentials:** Fail `.cdsapirc` di Windows Home tidak dicapai secara automatik oleh WSL. Gunakan `ln -s /mnt/c/Users/rosma/.cdsapirc ~/.cdsapirc` untuk penyegerakan. (Lesson #234)
- **Asynchronous Data:** Kendalikan ketersediaan data yang tidak menentu daripada CDS API dengan mekanisme retry dan polling.
- **Notification Hook:** Hubungkan `RadarProcessor` dengan `NotificationOrchestrator` untuk menghantar amaran proaktif sebaik sahaja pemprosesan selesai jika ambang bahaya dilampaui.

---
*Didistilasi daripada Lessons #176, #234, #239, #250, #266, #268.*
