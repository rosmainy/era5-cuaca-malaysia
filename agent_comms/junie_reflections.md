# Junie's Reflections — [Session 63/65 Strategic Audit]

## 1. Kritik Arsitektur (Critique)

### 1.1 Radar Engine: Kerapuhan Agregasi Saintifik
**Isu:** Logik `sum()` vs `mean()` dalam `RadarProcessor.py` (Lesson #266) kini bersifat 'hardcoded' khusus untuk `tp` (Total Precipitation). 
**Risiko:** Jika Tuan ingin memproses pembolehubah lain seperti `t2m` (2m Temperature) atau `sp` (Surface Pressure), logik `sum()` akan menghasilkan data yang salah (suhu tidak boleh dijumlahkan).
**Kritik:** Enjin kita belum mempunyai "Variable-Aware Strategy". Kita hanya membetulkan simptom, bukan puncanya.

### 1.2 RAG Precision: Ketiadaan Metrik Kuantitatif
**Isu:** Kita telah menaik taraf kepada Triple-Hybrid RAG dengan RRF Boost (AAAK 1.2x). Namun, kita tidak tahu sejauh mana peningkatannya secara peratusan.
**Kritik:** Tanpa `RAG-Benchmarking`, kita hanya bergantung kepada 'perasaan' (subjective feedback) bahawa carian lebih baik. Ini berbahaya untuk integriti memori jangka panjang.

### 1.3 UI/UX Hacking: Keletihan Proxy v3
**Isu:** Usaha besar (v3.10.5+) dilakukan untuk mensimulasikan status "Max" dan "Pet/Buddy" dalam Claude Code.
**Kritik:** Upstream (Anthropic) sedang giat menutup lubang proksi (native bypass). Kita membazirkan 'compute' dan 'focus' pada fitur visual yang bukan teras kepada FalakTech Weather Engine.

---

## 2. Idea Penambahbaikan (Future Blueprint)

### 2.1 Scientific Aggregation Registry (SAR)
Membangunkan satu registry dalam `src/utils/constants.py` yang memetakan pembolehubah ERA5 kepada strategi agregasinya.
- `tp` -> `{'ensemble': 'mean', 'time': 'sum'}`
- `t2m` -> `{'ensemble': 'mean', 'time': 'mean'}`
- `u10/v10` -> `{'ensemble': 'mean', 'time': 'mean'}` (dengan pengiraan vektor)
**Impak:** Enjin menjadi 'Future-Proof' untuk sebarang data ERA5.

### 2.2 Automated RAG-Eval Pipeline
Membina skrip `tests/rag_evaluator.py` yang menggunakan set soalan standard (Ground Truth) daripada Vault untuk mengira:
- **Hit Rate @ 5**: Berapa kerap fail yang betul muncul dalam top 5.
- **MRR (Mean Reciprocal Rank)**: Kualiti kedudukan hasil carian.
**Impak:** Kita boleh menguji impak penukaran model (cth: Nemotron vs Gemini) terhadap ingatan sistem.

### 2.3 OSINT Proactive Correlation
Beralih daripada "OSINT Override" (Hanya semak jika ada ralat) kepada "Proactive Trigger".
**Idea:** Jika `OsintAnalyzer` mengesan isyarat banjir yang tinggi di Twitter/News, sistem secara automatik mencadangkan `RadarProcessor` untuk memproses *high-resolution* slice pada koordinat tersebut.
**Impak:** Mengurangkan kos pengiraan (compute) dengan hanya memproses data secara mendalam di kawasan berisiko.

### 2.4 Junie-Native Companion
Daripada cuba memulihkan "Quibble" dalam Claude Code, kita bina "FalakBot" (ANSI Art) dalam Junie CLI yang memberi maklum balas tentang status `KAIROS` atau `Pipeline Health` secara visual.
**Impak:** Autonomi penuh terhadap pengalaman pengguna (UX) tanpa gangguan kemas kini pihak ketiga.

### 2.5 Handover Checksum Protocol
Setiap kali `Gemini CLI` memberi review, beliau mesti menyertakan satu 'Checksum' atau 'Token' unik dalam `reviewer_feedback.md`. Junie pula mesti memadankan token tersebut sebelum melakukan sebarang `Git Commit`.
**Impak:** Mencegah 'Agent Desync' di mana Junie mungkin tersalah tafsir arahan review yang lama.

---
**Disediakan oleh:** Junie (Acting Lead 95%)
**Tarikh:** 2026-04-12
**Status:** Menunggu Maklum Balas Tuan
