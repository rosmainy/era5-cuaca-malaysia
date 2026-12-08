---
title: "Enterprise Agent Typology vs FalakTech AI OS"
tags: [ai-os, architecture, agents, taxonomy, capability-mapping]
status: inbox
session: 63
date: 2026-04-06
---

# Enterprise Agent Typology Analysis
**Subject:** Mapping 6 Enterprise Agent Categories to the FalakTech 7-Layer AI OS
**Analyst:** Antigravity (Lead Agent)
**Date:** 2026-04-06

## 1. Executive Summary
Sistem pengkategorian 6 Ejen korporat (Customer, Data, Creative, Employee, Code, Security) adalah **SANGAT SESUAI** dan boleh disepadukan terus ke dalam Seni Bina 7-Lapisan FalakTech AI OS. 

Walau bagaimanapun, perbezaan paling kritikal dalam FalakTech ialah kita membezakan antara **"Ejen sebagai Enjin (Internal)"** dan **"Ejen sebagai Produk (External)"**. Pengkategorian 6 ejen ini melengkapkan Blueprint AI OS dengan memberikan definisi peranan (roles) yang lebih spesifik kepada ejen-ejen kita mengikut lapisan (Layers).

---

## 2. Pemetaan Kategori Ejen kepada FalakTech AI OS

Berikut adalah analisis penjajaran (alignment) bagaimana setiap kategori ini sesuai dimasukkan ke dalam AI OS kita:

### A. Ejen Dalaman (The "Engine" - Layers 1 to 6)
Ejen-ejen ini membina, menyelenggara, dan menjaga AI OS serta ekosistem pembangunannya.

| Kategori Industri | Terminologi FalakTech | Lokasi Lapisan OS | Fakta / Aplikasi Semasa |
| :--- | :--- | :--- | :--- |
| **Code agents** | Pembangun (Builders) | Layer 1, 3, 4 | Ini adalah *teras utama* kita (Junie, Claude Code). Membina kod, auto-fix bug (pytest watcher). |
| **Employee agents** | Pengurus & Penyelidik | Layer 3, 2 | **Antigravity (Lead), GSD Orchestrators, Vault Researcher**. Bertanggungjawab menstruktur aliran kerja dan mengurus *Context Rot*. |
| **Security agents** | KAIROS / ECC Security | Layer 5 (Event System) | **YOLO Risk Guard, `pre_tool_use_hook`, /security-review**. Mengawal selia keselamatan secara proaktif sebelum execution. |

### B. Ejen Aplikasi & Produk (The "Output" - Layer 7)
Ejen-ejen ini diwujudkan oleh AI OS untuk berinteraksi dengan dunia luar atau memproses tugasan khusus untuk End-User.

| Kategori Industri | Terminologi FalakTech | Lokasi Lapisan OS | Fakta / Aplikasi Semasa |
| :--- | :--- | :--- | :--- |
| **Data agents** | Pemproses Analitik | Layer 7 (Products) | Kritikal untuk produk seperti **ERA5 Cuaca Malaysia**, di mana data geojson dan NetCDF yang kompleks diproses secara saintifik tanpa halusinasi. |
| **Creative agents** | Pereka UI/UX | Layer 7 & GSD Subagents | Digunakan untuk menjana reka letak Streamlit, peta visual, atau elemen e-Dagang bagi aplikasi *Islamic Tech*. |
| **Customer agents** | Ejen Sokongan Pengguna | Layer 7 (End-User B2B/B2C) | FalakTech tidak menggunakan ejen ini secara dalaman, tetapi **FalakTech AI OS MEMBINA ejen ini untuk dijual** (e.g., bot khidmat pelanggan bersepadu). |

---

## 3. Analisis Kesesuaian & "Verdict"
**Sesuai atau Tidak?** ✅ **Sangat Sesuai + Boleh Diadaptasi**

**Huraian Strategik Strategi FalakTech:**
1. **Pemisahan Konteks (Separation of Concerns):** AI OS kita tidak campur adukkan ejen pembangun (Code) dengan ejen pelanggan (Customer). OS kita memastikan Code, Employee, dan Security agents bekerja di belakang tabir (Layer 1-6) untuk menghasilkan Customer, Data, dan Creative agents (khas untuk Layer 7 - Application).
2. **Kelebihan Komersil (The Moat):** Dengan menyedari 6 kategori ini, FalakTech tidak lagi hanya "membina web". FalakTech boleh menggunakan AI OS sedia ada untuk bertukar menjadi "Kilang Kilat" yang membina 6 Jenis Ejen ini dan menjualnya sebagai *SaaS* atau penyelesaian B2B.

## 4. Cadangan Seterusnya (Next Steps)
1. **Integrasi ke .junie/AGENTS.md:** Mengemas kini takrifan "Subagents" Junie menggunakan piawaian terminologi ini (e.g. mentakrifkan Vault Researcher sebagai *Employee Agent* berasaskan RAG).
2. **Pengembangan Sistem GSD:** Ketika GSD Pilot kelak, peranan sub-ejen (planner, coder, reviewer) boleh di-tagkan ke dalam kategori rasmi ini bagi memudahkan pembahagian kerja berbilang ejen.
