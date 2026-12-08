---
title: RAG vs CAG Comparison (Retrieval vs Context Augmented Generation)
date: 2026-04-10
tags: [architecture, rag, cag, context-engineering]
status: published
---

# 🧠 RAG vs CAG: The Architectural Battle (2025/2026 Perspective)

Dalam pembangunan sistem AI moden (seperti FalakTech OS), terdapat dua pendekatan utama untuk memberikan konteks luaran kepada LLM: **RAG** (Retrieval-Augmented Generation) dan **CAG** (Context/Cache-Augmented Generation).

## 1. 🔴 RAG (Retrieval-Augmented Generation)
RAG adalah pendekatan standard di mana data diambil dari pangkalan data luaran (Vector DB, Knowledge Graph) hanya apabila diperlukan.

- **Mekanisme**: `Retrieve → Reason → Respond`.
- **Sesuai Untuk**: Data yang sangat besar (PB), data yang sentiasa berubah-ubah (live news, stock prices), atau data peribadi yang banyak.
- **Kelebihan**:
    - **Scalability**: Boleh mencari dalam berbilion dokumen.
    - **Freshness**: Boleh akses data terkini tanpa perlu memuatkan semula (reload) seluruh model.
    - **Cost per Prompt**: Mengurangkan penggunaan context window (hanya hantar Top-K chunk).
- **Kelemahan**:
    - **Latency**: Proses retrieval (pencarian) menambah masa respon.
    - **Complexity**: Perlu mengurus Vector DB (FAISS, Pinecone), Embedding models, dan Rerankers.
    - **Retrieval Error**: Jika sistem "retrieve" maklumat yang salah, LLM akan menghasilkan jawapan yang salah (Hallucination).

## 2. 🟢 CAG (Context/Cache-Augmented Generation)
CAG (juga dikenali sebagai Cache-Augmented Generation) adalah pendekatan "Long Context" di mana seluruh (atau sebahagian besar) pangkalan pengetahuan dimuatkan terus ke dalam context window LLM.

- **Mekanisme**: `Pre-load → Cache → Query → Respond`.
- **Sesuai Untuk**: Pengetahuan domain yang khusus (SOP, Dokumentasi teknikal, Kod sumber) yang tidak berubah setiap minit.
- **Kelebihan**:
    - **Speed**: Sangat pantas kerana tiada langkah "retrieval". LLM mencari maklumat dalam memori cache KV (KV Cache).
    - **Precision**: Tiada isu "missing context" kerana semua maklumat ada dalam prompt.
    - **Simplicity**: Tidak perlu Vector DB atau sistem indexing yang kompleks.
- **Kelemahan**:
    - **Context Window Limits**: Terhad kepada saiz context window (cth: 128k - 2M tokens).
    - **Expensive Initial Fill**: Kos permulaan tinggi untuk memuatkan (pre-fill) context yang panjang.
    - **Staleness**: Jika maklumat dalam cache berubah, cache tersebut perlu dikosongkan dan dimuatkan semula (invalidation).

## 3. 📊 Perbandingan Teknikal

| Ciri | RAG | CAG |
| :--- | :--- | :--- |
| **Pangkalan Data** | Dinamik (Vector DB) | Statik (Prompt Caching) |
| **Kependaman (Latency)** | Sederhana (Retrieval step) | Sangat Rendah (Sub-second) |
| **Ketepatan (Accuracy)** | Bergantung pada Retriever | Sangat Tinggi (Full context) |
| **Kos (Inference)** | Sederhana | Rendah (Jika guna Prompt Caching) |
| **Had Pengetahuan** | Tiada had (Scalable) | Terhad saiz Context Window |

## 4. 🚀 Strategi FalakTech: Hybrid Approach
Untuk sistem Cuaca/ERA5 Malaysia, kita menggunakan pendekatan **Hybrid**:

1. **CAG (Context-Augmented)**: Untuk **Garis Panduan (Guidelines)**, **Lessons Learnt**, dan **SOP Pembangunan**. Ini memastikan Junie sentiasa mengikut peraturan yang ketat tanpa ralat pencarian.
2. **RAG (Retrieval-Augmented)**: Untuk **Data Historis ERA5**, **Laporan Berita Banjir**, dan **Penyelidikan Saintifik** yang luas. Kita menggunakan `HybridVaultSearch` (FAISS + BM25 + Obsidian REST) untuk menarik data yang paling relevan.

---
*Laporan ini dihasilkan untuk rujukan arkitektur FalakTech Session 63.*
