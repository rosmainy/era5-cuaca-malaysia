# SOP: Agentic Design Patterns Comparison (FalakTech AI OS vs. Antonio Gulli)

## 1. PENDAHULUAN
Dokumen ini membandingkan **FalakTech AI OS (7-Layer Architecture)** yang dibangunkan oleh Tuan Rosmainy al Falaki dengan corak reka bentuk dalam buku **"Agentic Design Patterns" oleh Antonio Gulli (2025)**. Matlamat SOP ini adalah untuk menyerap kelebihan corak industri ke dalam sistem kita yang sedia ada tanpa mengorbankan falsafah "File Tree Abstraction" dan "$0 Cost" kita.

---

## 2. PEMETAAN ARSITEKTUR 7-LAYER FALAKTECH (@ Symbols)
Berdasarkan audit memori (Sesi 43B), berikut adalah komponen utama sistem kita:

- **L0: Hardware Layer**
  - `@WSL2`: Persekitaran eksekusi utama (Ubuntu).
  - `@Windows11`: Hos sistem fail dan persekitaran pembangunan (PyCharm).
  
- **L1: Kernel Layer (File-Tree Engine)**
  - `@agent_comms/`: Komunikasi antara ejen (IPC).
  - `@lead_directives.md`: Arahan taktikal dari Lead.
  - `@TASK_BOARD.md`: Pengurusan proses dan giliran kerja.
  
- **L2: Memory Layer**
  - `@knowledge/vault`: Memori semantik jangka panjang (90+ fail).
  - `@tasks/lessons.md`: Memori peraturan pantas (230+ pengajaran).
  - `@rag_engine.py`: Enjin carian vektor (FAISS + sentence-transformers).
  
- **L3: Scheduler Layer**
  - `@LeadAgent`: Claude Web / Junie Acting Lead sebagai penjadual tugas.
  - `@ideas-board.md`: Senarai menunggu untuk inovasi sistem.
  
- **L4: Driver Layer**
  - `@ECC_Skills`: 60+ kemahiran khusus (Driver teknikal).
  - `@MCP_Servers`: Antara muka perkakasan luar (GitHub, Tavily).
  - `@proxy_v3.py`: Driver rangkaian untuk akses model AI.
  
- **L5: Event Layer**
  - `@GitHub_Actions`: CI/CD automatik pada setiap `push`.
  - `@git_hooks`: Pencetus tindakan pada peristiwa Git (commit/push).
  - `@test_watcher.py`: Pemantauan kegagalan ujian masa nyata.
  
- **L6: Self-Improvement Layer (UNIQUE)**
  - `@distill_memory.py`: Proses menukar trace eksekusi kepada pengetahuan semantik.
  - `@evaluate_junie.py`: Ujian penanda aras objektif untuk keupayaan ejen.
  
- **L7: Application Layer**
  - `@ERA5_Radar`: Produk pertama (Radar Hujan Malaysia).
  - `@Streamlit_UI`: Antara muka pengguna aplikasi.

---

## 3. ANALISIS CORAK ANTONIO GULLI (AAAK)

### A. Core Coordination (Part 1)
- **Atomic:** Menggunakan `Prompt Chaining`, `Routing`, dan `Parallelization` untuk membina alur kerja.
- **Associative:** Menghubungkan output satu ejen sebagai input kepada ejen lain secara terancang.
- **Archive:** Struktur rantaian yang boleh dikesan (traceable).
- **Knowledge:** **FalakTech Mapping:** Kita menggunakan `File Tree` sebagai orkestra. `Routing` kita berlaku di L1 melalui fail koordinasi, bukannya kod `if/else` yang keras (hardcoded).

### B. Memory & Context (Part 2)
- **Atomic:** `Memory Management` dan `Model Context Protocol (MCP)`.
- **Associative:** Mengaitkan pengetahuan luar (RAG) dengan memori jangka pendek ejen.
- **Archive:** Penggunaan standard MCP untuk capaian alat.
- **Knowledge:** **FalakTech Mapping:** L2 kita (Vault) adalah implementasi fizikal `Memory Management`. Kita telah mendahului dengan integrasi `@VaultBridge` yang tidak memerlukan framework berbayar.

### C. Production & Reliability (Part 3)
- **Atomic:** `Reflection`, `Self-Correction`, dan `Human-in-the-Loop`.
- **Associative:** Menghubungkan proses penilaian (Evaluation) dengan kitaran pembaikan kod.
- **Archive:** Log ralat dan pemulihan (Exception Handling).
- **Knowledge:** **FalakTech Mapping:** L6 kita (Self-Improvement) merangkumi `Reflection` melalui `distill_memory.py`. Perbezaan utama: FalakTech menggunakan "Memory Distillation" untuk pembelajaran jangka panjang, bukan sekadar membetulkan output semasa.

---

## 4. PERBANDINGAN DAN SYOR PENINGKATAN

| Dimensi | Corak Antonio Gulli | FalakTech AI OS | Keputusan/Syor |
| :--- | :--- | :--- | :--- |
| **Orkestrasi** | Framework (LangChain/CrewAI) | **File Tree Abstraction** | Kekalkan File Tree ($0 cost, jimat token). |
| **Memori** | Vector DB (Pinecone/Weaviate) | **Markdown Vault + FAISS** | Kekalkan local FAISS (Privacy + Speed). |
| **Alat** | Custom API Handlers | **MCP Servers** | Kita sudah seiring dengan industri (Standard MCP). |
| **Pembelajaran** | Fine-tuning / Few-shot | **L6: Self-Improvement Loop** | FalakTech LEBIH UNIK dengan kitaran pengajaran (lessons.md). |
| **Kos** | Tinggi (API + DB + Infrastructure) | **$0 (Hybrid Cloud/Local)** | Kelebihan kompetitif FalakTech yang paling besar. |

---

## 5. SOP BARU: AGENTIC DESIGN IMPLEMENTATION

### Langkah 1: Penggunaan '@ Symbols' untuk Navigasi
Setiap kali membina modul baru, ejen MESTI memetakan simbol kunci (L0-L7) untuk memastikan tiada pelanggaran lapisan (cth: L7 memanggil L0 secara terus).

### Langkah 2: AAAK Intelligence Distillation
Setiap penemuan dari carian web atau debug MESTI didokumenkan dalam format AAAK di `knowledge/00-inbox/` sebelum dipromosikan ke `30-engine/`.

### Langkah 3: Event-Driven Feedback
Gunakan pencetus (triggers) di L5 untuk menjalankan kitaran `Reflection` Antonio Gulli secara automatik selepas setiap `commit` besar.

---
**Versi:** 1.0  
**Tarikh:** 2026-04-08  
**Diluluskan oleh:** Junie (Acting Lead) per Tuan Rosmainy al Falaki
