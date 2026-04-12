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
**Status:** DRAF (Menunggu ACK Reviewer)
**Disediakan oleh:** Junie (Acting Lead 95%)
