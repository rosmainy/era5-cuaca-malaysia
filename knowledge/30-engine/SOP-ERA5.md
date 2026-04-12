---
title: SOP — ERA5 Data Processing & Aggregation
tags: [sop, era5, aggregation, ensemble]
version: 1.0.0
---

# SOP — ERA5 Data Processing & Aggregation

Dokumen ini merincikan standard pemprosesan data mentah ERA5 (NetCDF) ke dalam bentuk agregasi yang berguna untuk analisis cuaca.

## 1. Strategi Agregasi Pintar (Smart Reduction)
- **Pengendalian Ensemble:** Jika dimensi `number` (ensemble members) dikesan, ia MESTI dikurangkan menggunakan `mean()` terlebih dahulu untuk mengelakkan ralat gandaan (*multiplier error*).
- **Pengumpulan Masa (Time Accumulation):** Untuk pembolehubah hujan (`tp`), gunakan `sum()` pada dimensi masa untuk mendapatkan jumlah harian. Untuk pembolehubah suhu (`t2m`), gunakan `mean()`.
- **Dynamic Dispatcher:** Sistem harus mengesan kaedah agregasi daripada atribut `cell_methods` dalam fail NetCDF. Jika tiada, gunakan fallback berasaskan nama pembolehubah.

## 2. Pengurusan Dimensi (Dimensionality)
- **Spatial Consistency:** Kekalkan dimensi `latitude` dan `longitude` sehingga fasa agregasi spatial grid-ke-negeri.
- **Traceability:** Rekodkan setiap langkah agregasi dalam metadata (cth: `ensemble:mean -> time:sum`) untuk tujuan audit.

## 3. Integrasi Masa Nyata (Real-time Pipeline)
- **Asynchronous Data:** Kendalikan ketersediaan data yang tidak menentu daripada CDS API dengan mekanisme retry dan polling.
- **Notification Hook:** Hubungkan `RadarProcessor` dengan `NotificationOrchestrator` untuk menghantar amaran proaktif sebaik sahaja pemprosesan selesai jika ambang bahaya dilampaui.

---
*Didistilasi daripada Lessons #250, #266.*
