---
title: "Gold Nuggets: Agentic Design Patterns (Antonio Gulli)"
tags: [agentic-design, self-improvement, architecture, sica, learning]
status: published
session: 74
date: 2026-04-08
---

# 💎 Gold Nuggets: Agentic Design Patterns (Antonio Gulli)

Analisis mendalam mengenai buku Antonio Gulli (2025) "Agentic Design Patterns: A Hands-On Guide to Building Intelligent Systems" berkaitan **Layer 6: Self-Improvement** FalakTech AI OS.

## 1. SICA (Self-Improving Coding Agent)
Corak paling berkuasa untuk **Layer 6**. SICA mencadangkan ejen AI bukan sahaja menulis kod aplikasi (Layer 7), tetapi mempunyai autoriti untuk mengedit kod orkestrasinya sendiri (Layer 4 & 1).

### AAAK Penemuan:
- **Atomic:** Ejen mengedit prompt dan orkestra Python sendiri melalui loop benchmarking.
- **Associative:** Menghubungkan hasil penanda aras (benchmarks) dengan kitaran pembaikan kod secara automatik.
- **Archive:** Menyimpan arkib versi ejen terdahulu untuk analisis "Meta-Reasoning" dan mengelakkan *regression*.
- **Knowledge:** FalakTech boleh menggunakan `distill_memory.py` untuk mencadangkan perubahan kepada `proxy_v3.py` atau `hybrid_search.py` bagi meningkatkan ROI (kos vs kualiti).

## 2. Context Engineering Refinement
Gulli menekankan bahawa ejen yang bijak bukan hanya menggunakan konteks yang banyak, tetapi bijak dalam **"packaging"** maklumat (Context Engineering).

### AAAK Penemuan:
- **Atomic:** Pengoptimuman saiz prompt secara dinamik untuk mengurangkan token waste.
- **Associative:** Mengurangkan "Context Rot" dengan membuang maklumat basi atau tidak relevan secara automatik berdasarkan maklum balas sesi.
- **Archive:** Log keberkesanan setiap prompt dalam sesi (Prompt Tracing).
- **Knowledge:** Kita memerlukan **Layer 6 Trigger** untuk membersihkan `lessons.md` yang bertindih atau tidak lagi relevan secara berkala.

## 3. Benchmark-Driven Adaptation
Adaptasi ejen mestilah berasaskan data empirikal (Utility Score), bukan sekadar intuisi LLM.

### AAAK Penemuan:
- **Atomic:** Skor utiliti (Formula: Bobot Ketepatan + Bobot Kos + Bobot Masa).
- **Associative:** Menghubungkan `evaluate_junie.py` sebagai pintu pagar (*gate*) sebelum kemas kini `guidelines.md`.
- **Archive:** Pangkalan data prestasi ejen rentas sesi untuk melihat trajektori pembelajaran.
- **Knowledge:** FalakTech perlu mengintegrasikan skor utiliti ke dalam `TASK_BOARD.md` untuk mengukur peningkatan keupayaan sistem secara nyata dan objektif.

## 4. Perbandingan Arsitektur: FalakTech vs. Gulli (Chapter 9)

| Corak Gulli (Ch 9) | Layer FalakTech | Analisis / Corak Terlepas |
| :--- | :--- | :--- |
| **Context Engineering Loop** | **Layer 6 (Self-Improvement)** | **Terlepas:** Gulli menekankan "Self-refinement of packaging information". Kita perlu satu SOP di mana ejen menilai keberkesanan konteks yang dipasang. |
| **Benchmark-driven Adaptation** | **Layer 6 (Self-Improvement)** | **Padanan:** `evaluate_junie.py` kita selaras, tetapi belum menjadi *pencetus* (trigger) automatik. |
| **SICA Orchestration Edit** | **Layer 4 (Driver) & L1 (Kernel)** | **Padanan:** Kita sudah melakukan ini secara manual melalui instruksi Tuan, tetapi boleh diotomasikan. |
| **Standard Protocol (MCP)** | **Layer 4 (Driver Layer)** | **Padanan:** Kita sudah menggunakan MCP (GitHub, Tavily), selaras dengan Chapter 10 Gulli. |

---
*Analisis oleh Junie (Acting Lead) | Sesi 74*
