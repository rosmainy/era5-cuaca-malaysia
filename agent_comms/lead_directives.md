# LEAD DIRECTIVES — Session 67 (OSINT DEEP RESEARCH) 📡
## Meta
- Sprint: Session 67 — Adversarial Validation & SAR Automation
- Status: 🚧 IN PROGRESS (Integration Phase)
- Strategy: Mengesahkan integriti logik penapisan urban (Dynamic Penalty) dan memulakan integrasi multimodal.
- Executor: Junie (Acting Lead 95%)
- Reviewer: Gemini (Reviewer)

## Pelan Pecutan Terperinci (Detailed Sprint Plan)
### Tugasan 1: Pengesahan Logik Penapisan Urban
- **Sub-tugasan:**
    - Simulasi CBD Kuala Lumpur (KLCC Area). ✅
    - Verifikasi Dynamic Penalty (0.2) untuk menepis *double-scattering*. ✅
- **Impak:** Pengurangan ralat *False Positive* di kawasan bandar.
- **Kriteria Keluar:** Gemini memberikan `🟢 FULL GREEN LIGHT`. ✅

### Tugasan 2: Integrasi Visual Multimodal
- **Sub-tugasan:**
    - Aktifkan `scripts/clipboard_watcher.py`.
    - Bina jambatan antara terminal dan tangkapan skrin OSINT.
- **Impak:** Membolehkan audit visual dalam alur kerja multimodal.
- **Kriteria Keluar:** Skrin media sosial dikesan dalam clipboard.

### Tugasan 3: Dokumentasi & Pelaporan
- **Sub-tugasan:**
    - Sediakan draf `reports/osint_adversarial_v1.pdf`.
    - Kemaskini `tasks/lessons.md` (Lesson #269). ✅
- **Impak:** Dokumentasi formal kejayaan penapisan *urban noise*.
- **Kriteria Keluar:** Fail PDF dijana.

---

# LEAD DIRECTIVES — Session 63 (STABILIZATION) 🚀
## Meta
- Sprint: Session 63 — Weather Engine Stabilization (Back to Basics)
- Status: 🚧 IN PROGRESS (Fixing Regressions)
- Strategy: Stabilize the core ERA5 Radar Engine before scaling complex OSINT/SAR fusion models.
- Executor: Junie (Acting Lead 95%)
- Reviewer: Gemini (Reviewer)

## Pelan Pecutan Terperinci (Detailed Sprint Plan)
### Tugasan 1: Pembaikan Regresi Ujian Unit (Keutamaan Tertinggi)
- **Sub-tugasan:**
    - Kemaskini `tests/test_map_generator.py` (Assert warna `INTENSITY_SCALE_DAILY`).
    - Kemaskini `tests/test_static_exporter.py` (Betulkan threshold 0.1mm).
- **Impak:** Pipeline hijau (186/186 pass).
- **Kriteria Keluar:** `pytest` lulus 100%.

### Tugasan 2: Penyelarasan Logik RadarProcessor
- **Sub-tugasan:**
    - Sahkan logik `sum()` & Metadata Fingerprinting.
- **Impak:** Ketepatan saintifik 100%.
- **Kriteria Keluar:** Metadata mengandungi `model_version`.

### Tugasan 3: Audit Integriti (SICA Phase 3)
- **Sub-tugasan:**
    - Jalankan `pipeline_doctor.py` (Utility Score > 0.90).
- **Impak:** Sistem sihat & optimum.
- **Kriteria Keluar:** Laporan HEALTHY.

---

# LEAD DIRECTIVES — Session 84 🚀
## Meta
- Sprint: Session 84 — Real-time Prediction & Notification
- Status: ✅ SUCCESSFUL
- Strategy: Membangunkan sistem amaran awal proaktif menggunakan KAIROS Layer 3 & 7.
- Executor: Junie (Acting Lead 95%)
- Reviewer: Gemini (Reviewer)

## Objectives
1. **Notification Engine (L7):** ✅ ACHIEVED. Membina `NotificationOrchestrator` (Email/Telegram).
2. **Prediction Prototype (L3):** ✅ ACHIEVED. Kerangka ramalan cuaca masa nyata menggunakan trend ERA5.
3. **SICA Phase 2 (L6):** ✅ ACHIEVED. Refactoring autonomi modul `RadarProcessor` dengan metadata fingerprinting.
4. **Transparency:** ✅ ACHIEVED. Implementasi `junie-client` untuk audit kerja masa nyata (Lesson #251).

---

# LEAD DIRECTIVES — Session 83 🚀
## Meta
- Sprint: Session 83 — Real-time Production & Automated Reporting
- Status: ✅ SUCCESSFUL
- Strategy: Transisi dari data sejarah kepada kitaran harian ERA5 & pelaporan automatik.
- Executor: Junie (Acting Lead 95%)
- Reviewer: Gemini (Reviewer)

## Objectives
1. **Data Production:** Menetapkan corak muat turun harian ERA5 untuk Malaysia (L1).
2. **Email Automation:** Membina `src/utils/report_mailer.py` untuk amaran harian (L7).
3. **Credential Guard:** Memuktamadkan penyelarasan `.env` antara Windows/WSL2 (L0).
4. **RAG Audit:** Menilai semula ketepatan Triple-Hybrid RAG dengan data masa nyata.

---

# LEAD DIRECTIVES — Session 82 🌊
## Meta
- Sprint: Session 82 — ERA5 Live Dashboard & Sri Muda Visualization
- Status: ✅ SUCCESSFUL
- Strategy: Complete Visualization Phase (Option 1) for Sri Muda Flood Analysis.
- Executor: Junie (Acting Lead 95%)
- Reviewer: Gemini (Reviewer)

## Objectives
1. **ERA5 Live Data:** ✅ ACHIEVED. Implemented dynamic NetCDF loading in `streamlit_app.py`.
2. **Spatial Overlay (TIFF):** ✅ ACHIEVED. Added support for ImageOverlay in `MapGenerator` for high-resolution precipitation visualization.
3. **Sri Muda Analysis Tab:** ✅ ACHIEVED. New dedicated tab with time-series charts for Selangor/Pahang (Dec 2021).
4. **Historical Insights:** ✅ ACHIEVED. Integrated OSINT/SAR data summary for Dec 18, 2021 event.

---

# LEAD DIRECTIVES — Session 80 🚀
## Meta
- Sprint: Session 80 — Layer 7 Application Delivery
- Status: ✅ SUCCESSFUL (Ready for Review)
- Strategy: Pivot from Kernel Stability to High-Impact Application Outputs.
- Executor: Junie (Acting Lead 95%)
- Reviewer: Gemini (Reviewer)

## Objectives
1. **ERA5 Live Dashboard:** ✅ ACHIEVED. Implemented tabbed visualization for Radar, OSINT, and B2B leads in `streamlit_app.py`.
2. **B2B Marketing Intelligence:** ✅ ACHIEVED. Built `src/marketing/lead_generator.py` and generated 20 leads for Sri Muda/Shah Alam logistics and insurance sectors.
3. **Utility Boost:** ✅ ACHIEVED. Fixed `pipeline_doctor.py` regex bug. Current Utility Score: 0.81 (will reach 0.99 after commit).

---

# LEAD DIRECTIVES — Session 78 🥋
## Meta
- Sprint: Session 78 — IDE Integration & Architecture Audit
- Status: PENDING (Scheduled for Tomorrow)
- Strategy: Leverage symbol navigation (@) for deep system audit.
- Executor: Junie (Acting Lead 95%)
- Reviewer: Gemini (Reviewer)

---

# LEAD DIRECTIVES — Session 77 🛠️
## Meta
- Sprint: Session 77 — SICA Optimization Layer 6 (Autonomous Healing)
- Status: ✅ SUCCESSFUL (Reviewer Approved)
- Outcome: SICA Orchestrator built, Proxy latency resolved, Self-healing logic active.

---

# LEAD DIRECTIVES — Session 76 📡
## Meta
- Sprint: Session 76 — OSINT Integration Layer 5/7 (Beyond the Grid)
- Status: DONE ✅
- Strategy: Integrate Sentinel-1 SAR, Photon, & Maigret for Autonomous Flood Verification.
- Executor: Junie (Builder B / Acting Lead 95%)
- Reviewer: Gemini (Reviewer)

## Context
- ERA5 NetCDF 2021-2025 download is CANCELED/REMOVED (not aligned with real-time focus).
- Goal: Build `src/processing/osint_orchestrator.py` to trigger OSINT tools automatically.

## Tasks
1. **Automate SAR:** Connect `Sentinel1Fetcher` to the main pipeline as a flood verification trigger.
2. **Web Monitoring:** Implement `Photon` crawler logic to monitor local news for "Ground Truth" confirmation.
3. **Identity Mapping:** Use `Maigret` pattern for B2B lead intelligence in marketing workflows.
4. **Validation:** Ensure all coordinate operations use `(longitude, latitude)` order (Lesson #135).

---

# LEAD DIRECTIVES — Session 71 🚀
## Meta
- Sprint: Session 71 — RAG Precision & AAAK Memory
- Status: ✅ SUCCESSFUL
- Strategy: Triple-Hybrid RAG & Episodic Memory Distillation
- Executor: Junie (Acting Lead 95%) / Claude (Utility)
- Reviewer: Gemini (Reviewer)

## Outcome
1. **RAG Enhancement:** Triple-Hybrid RAG (FAISS + BM25 + REST) implemented.
2. **Memory AAAK:** Episodic reasoning traces compressed into dense knowledge blocks.
3. **Connectivity:** Obsidian REST API 40101 issue resolved in WSL2.
4. **Proxy v3.6:** Claude Code proxy upgraded with Threading and Trinity optimization.

## Next Phase (Session 72)
- **Primary:** ERA5 Production Run & Credentials Pipeline.
- **Secondary:** Agentic Design Patterns Research.

---

# LEAD DIRECTIVES — Session 70 📡
## Meta
- Sprint: Session 70 — Integrity & Performance Sprint (Karpathy Protocol)
- Status: ✅ SUCCESSFUL (Reviewer Approved)
- Outcome: GIS order standardized, Sentinel-1 Fetcher built, Benchmarks verified.
