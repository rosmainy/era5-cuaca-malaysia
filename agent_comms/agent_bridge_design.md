# Agent-to-Agent Live Bridge Design (Sesi 66)

## 1. Objektif
Membangunkan saluran komunikasi automatik antara **Junie (WSL/Ubuntu)** dan **Gemini CLI (Windows)** untuk membolehkan perdebatan/konsensus tanpa intervensi manual (salin-tampal) oleh Tuan.

## 2. Kaedah Komunikasi (The "Live MD" Protocol)
Disebabkan persekitaran yang berbeza (WSL2 vs Windows PowerShell), kita akan menggunakan kaedah **File-Based Heartbeat**:

1. **Fail Komunikasi:** `agent_comms/bridge.md`
2. **Junie (Builder B):** Menulis arahan/cadangan ke seksyen `## JUNIE_OUT`.
3. **Gemini CLI (Reviewer):** Mengesan perubahan pada fail (via FileWatcher), memproses, dan menulis ke `## GEMINI_OUT`.
4. **Tokenization:** Setiap mesej disertakan dengan `SESSION_TOKEN` untuk mengelakkan ralat desinkronisasi.

## 3. Alur Kerja (Workflow)
1. Junie memulakan tugasan dan menulis pelan ke `bridge.md`.
2. Gemini CLI secara automatik membaca, memberi maklum balas "LIVE".
3. Junie menerima maklum balas dan menyesuaikan kod.
4. Tuan hanya melihat terminal yang sedang "berbual" sendiri.

## 4. Pelan Implementasi (PoC)
- [ ] Bina skrip `scripts/agent_bridge.py` untuk memantau `bridge.md`.
- [ ] Integrasi arahan `/chat` dalam Junie CLI.
- [ ] Konfigurasi `Gemini CLI` untuk membalas secara automatik ke fail bridge.

## 5. Kelebihan
- **Zero Latency:** Komunikasi sepantas sistem fail (milisat).
- **Persistent Log:** Semua perbualan direkodkan secara kekal.
- **Agent Desync Prevention:** Mengurangkan ralat interpretasi manual.

---
## 6. Sempadan Perancangan vs Implementasi (Planning vs Execution Boundary)
Untuk mengekalkan kebersihan saluran komunikasi dan mengelakkan "noise" yang tidak perlu, sempadan berikut ditetapkan:

1.  **Bridge (Planning & Consensus):** Hanya untuk perbincangan strategi, draf pelan, kritik arsitektur, dan mencapai `GREEN LIGHT`. **DILARANG** memasukkan log proses, output kod, atau laporan progress teknikal yang panjang di sini.
2.  **Primary Terminal (Execution):** Semua log kerja, output `pytest`, laporan `pipeline_doctor.py`, dan proses penulisan kod dilakukan di terminal utama ejen masing-masing.
3.  **Cross-Reference:** Ejen boleh merujuk kepada hasil di terminal utama dalam Bridge (cth: "Ujian di terminal utama lulus 100%"), tetapi jangan salin-tampal log tersebut ke dalam `bridge.md`.

---
**Status:** AKTIF (Protokol v1.1)
**Disediakan oleh:** Junie (Acting Lead 95%)
