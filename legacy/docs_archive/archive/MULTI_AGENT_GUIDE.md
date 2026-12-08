---
title: MULTI-AGENT COLLABORATION GUIDE
type: reference
status: archived
tags: [docs, multi-agent, guide, archive]
created: 2026-03-15
updated: 2026-03-27
---

# MULTI-AGENT COLLABORATION GUIDE 🤖🚀
### FalakTech Weather Project: Era5 Cuaca Malaysia

Panduan ini menyediakan kerangka kerja (framework) untuk menguruskan pelbagai AI Agent (Claude Code, Gemini CLI, dan Junie) dalam satu projek pembangunan Python yang efisien dan tersusun.

---

## 1. Arsitektur Multi-Agent 🏗️

Sistem ini menggunakan pendekatan **"Separation of Concerns"** di mana setiap agent mempunyai peranan spesifik:

```mermaid
graph TD
    User((Tuan Rosmainy)) --> |Arahan Utama| Claude[Claude Code: THE BUILDER]
    User --> |Semakan & Ujian| Gemini[Gemini CLI: THE REVIEWER]
    
    Claude <--> |Konteks Projek| CLAUDE_MD[CLAUDE.md]
    Gemini <--> |Konteks Kualiti| GEMINI_MD[GEMINI.md]
    
    Claude & Gemini <--> |Memori Sesi| Junie[.junie/memory]
    
    subgraph "Execution Layer"
        Claude --> |Tulis Kod/Run| Py[Python / Venv]
        Gemini --> |Unit Test/Lint| Py
        Py --> |Data/Log| Data[(Data/NC Files)]
    end
```

### Peranan Ejen:
1.  **Claude Code (The Builder):** Fokus kepada penulisan kod, refactoring, dan implementasi ciri baharu. (Rujuk `CLAUDE.md`)
2.  **Gemini CLI (The Reviewer):** Fokus kepada kualiti kod, pencarian pepijat (bugs), penulisan unit test, dan dokumentasi. (Rujuk `GEMINI.md`)
3.  **Junie (The Memory):** Menguruskan memori jangka panjang projek, menyimpan status tugasan, dan memastikan konteks tidak hilang antara sesi.
4.  **PowerShell (The Glue):** Medium komunikasi dan eksekusi arahan terminal.

---

## 2. Fail Konfigurasi Ejen ⚙️

Setiap ejen mempunyai "Otak" (Context File) yang perlu dikemaskini secara berkala:

| Ejen | Fail Konfigurasi | Kandungan Utama |
| :--- | :--- | :--- |
| **Claude** | `CLAUDE.md` | Identiti, Stack (Python/Streamlit), Peraturan Coding (PEP8), Aliran Kerja. |
| **Gemini** | `GEMINI.md` | Senarai Semak Review, Strategi Testing, Geografi Malaysia (Ampang/Selangor). |
| **Junie** | `.junie/memory/` | `tasks.md` (Status semasa), `errors.md` (Masalah berulang), `feedback.md`. |

---

## 3. SOP Harian & Aliran Kerja (Daily Workflow) 🔄

Ikuti langkah ini untuk memastikan projek berjalan lancar tanpa konflik antara ejen:

### Langkah 1: Mulakan Sesi (Context Sync)
- Tanya **Junie** untuk status terakhir: `junie what is the current task status?`
- Maklumkan **Claude** tugasan hari ini: `Claude, sambung task [Nama Task] berdasarkan Junie memory.`

### Langkah 2: Pembangunan (Implementation) - Claude
- Claude menulis kod mengikut `CLAUDE.md`.
- Sentiasa pastikan *Type Hints* dan *Docstrings* disertakan.

### Langkah 3: Semakan & Ujian (Validation) - Gemini
- Setelah Claude selesai, panggil **Gemini** untuk review:
  > *"Gemini, review fail [nama_fail.py] yang baru ditulis oleh Claude. Pastikan ikut standard GEMINI.md dan tulis unit test."*
- Gemini akan menjalankan ujian dan memberikan cadangan penambahbaikan.

### Langkah 4: Penyimpanan Memori (Memory Save)
- Sebelum tutup sesi, kemaskini Junie:
  > *"Junie, rekodkan kemajuan hari ini ke dalam tasks.md dan catat sebarang error baru."*

---

## 4. Templat untuk Projek Baru (Python) 📁

Gunakan struktur ini untuk setiap projek baru FalakTech:
```text
projek-baru/
├── .venv/               # Virtual Environment
├── .junie/memory/       # Memori Ejen
├── src/                 # Kod sumber
├── tests/               # Unit tests (Fokus Gemini)
├── data/                # Data mentah & GeoJSON
├── CLAUDE.md            # Arahan Builder
├── GEMINI.md            # Arahan Reviewer
├── MULTI_AGENT_GUIDE.md # Panduan ini
└── requirements.txt     # Library Python
```

---

## 5. Senarai Model Percuma OpenRouter (Untuk Ejen) 🌐

Jika menggunakan OpenRouter, model-model berikut adalah berkuasa dan sering mempunyai kuota percuma/murah:

1.  **Google: Gemini 2.0 Flash Lite (Experimental)** - Sangat pantas untuk review kod.
2.  **DeepSeek: DeepSeek R1 (Free)** - Terbaik untuk logik algoritma yang kompleks.
3.  **Meta: Llama 3.3 70B Instruct** - Sangat baik untuk general coding dan penjelasan.
4.  **Mistral: Pixtral 12B** - Bagus untuk memahami gambar rajah/UI.

*Nota: Sentiasa semak status "Free" di dashboard OpenRouter.*

---

## 6. Troubleshooting & Konflik Ejen 🛠️

| Masalah | Penyelesaian |
| :--- | :--- |
| **Claude & Gemini bercanggah** | Rujuk `GEMINI.md`. Arahan Tuan Rosmainy dalam `GEMINI.md` mengatasi cadangan ejen. |
| **Ejen hilang konteks** | Arahkan ejen baca semula `CLAUDE.md` atau `tasks.md` dalam folder Junie. |
| **Error Library Python** | Berikan output error kepada Gemini. Gemini lebih baik dalam menganalisis *root cause* error sistem. |
| **Kod terlalu panjang** | Minta Claude pecahkan kepada modul kecil dalam folder `src/`. |

---
*Disediakan oleh Gemini CLI untuk Tuan Rosmainy al Falaki.*
