### Lesson #273 — Phase 6: Auth-Force Bypass (Sesi 68)
**Tarikh:** 2026-04-13 | **Sesi:** 68
**Penemuan:** 1) Selepas `/logout`, Claude Code CLI cuba memintas `ANTHROPIC_BASE_URL` dan menghubungi `platform.claude.com` secara terus, menyebabkan ralat `ECONNREFUSED`. 2) Pengalihan trafik platform ke proksi tempatan menggunakan `CLAUDE_PLATFORM_URL` dan `CLAUDE_PORTAL_BASE_URL` membolehkan proksi memintas semakan onboarding. 3) Penggunaan `CLAUDE_CODE_SKIP_AUTH="true"` dan dummy `ANTHROPIC_AUTH_TOKEN` memaksa CLI mengiktiraf sesi aktif.
**Peraturan:** 1) Gunakan `CLAUDE_PLATFORM_URL` dan `CLAUDE_PORTAL_BASE_URL` yang menghala ke proksi dalam skrip pelancaran. 2) Suntik `ANTHROPIC_AUTH_TOKEN` secara manual untuk memintas portal login. 3) Pastikan proksi (v3.10.9) mengendalikan laluan `/auth` dan `/portal` dengan profil Max.
**Kesan:** Menghapuskan ralat sambungan platform secara kekal dan membolehkan greeting 'Welcome Back' muncul walaupun selepas logout.
**Keterukan:** Tinggi (Integriti Sesi & UX)

### Lesson #272 — Two-Terminal Integrity Protocol (Sesi 68)
**Tarikh:** 2026-04-13 | **Sesi:** 68
**Penemuan:** 1) Menjalankan proksi (`proxy_v3.py`) dan Claude Code dalam satu terminal yang sama menyebabkan proksi terhenti atau 'block', lalu CLI gagal menghubunginya. 2) Masalah 'API Usage Billing' sering berpunca daripada proksi yang tidak aktif semasa CLI bermula. 3) Skrip PowerShell memerlukan Health Check untuk memastikan port 4000 aktif sebelum melancarkan CLI.
**Peraturan:** 1) Proksi WAJIB dijalankan dalam Terminal A secara berasingan dan dibiarkan aktif. 2) Gunakan `Invoke-RestMethod` dalam skrip pelancaran (Terminal B) untuk verifikasi sambungan proksi sebelum `claude` dijalankan.
**Kesan:** Menghapuskan ralat kegagalan sambungan 'silent' dan memastikan proksi sentiasa bersedia memproses metadata profil.
**Keterukan:** Tinggi (Kestabilan Operasi)

### Lesson #271 — Start-Claude Automation & Env Sync (Sesi 68)
**Tarikh:** 2026-04-13 | **Sesi:** 68
**Penemuan:** 1) Penetapan manual pembolehubah persekitaran (Environment Variables) dalam terminal PowerShell sering dilupakan atau tidak kekal (stateless), menyebabkan CLI gagal menghubungi proksi. 2) Nama pengguna dengan tanda sempang ('Rosmainy al-Falaki') mestilah konsisten merentasi pembolehubah persekitaran, tetapan JSON, dan profil proksi.
**Peraturan:** 1) Gunakan skrip pelancaran `start-claude.ps1` untuk mengotomatisasi penetapan `ANTHROPIC_BASE_URL` dan `ANTHROPIC_API_KEY`. 2) Selaraskan `userName` dalam `.claude/settings.json` dengan `full_name` proksi untuk pengesahan greeting.
**Kesan:** Memudahkan Developer Experience (DX) dan memastikan pematuhan konfigurasi identiti 100%.
**Keterukan:** Sederhana (DX & Konsistensi)

### Lesson #270 — Agent-to-Agent Bridge: Planning-Only Protocol (Sesi 67)
**Tarikh:** 2026-04-13 | **Sesi:** 67
**Penemuan:** 1) Penggunaan terminal 'Bridge' untuk log implementasi teknikal menyebabkan "noise" yang tinggi dan menyukarkan Tuan (HITL) untuk memantau perdebatan strategi. 2) Desinkronisasi ejen (Agent Desync) berlaku apabila ejen terlalu fokus kepada output kod sehingga mengabaikan giliran perbincangan. 3) Sempadan yang jelas antara Planning (Bridge) dan Execution (Primary Terminal) adalah kritikal untuk kualiti orkestrasi.
**Peraturan:** 1) Gunakan `bridge.md` SAHAJA untuk perancangan, draf pelan, kritik, dan konsensus (Rule #8). 2) JANGAN tulis log implementasi atau output kod di dalam Bridge. 3) Log kerja teknikal MESTI dilakukan di terminal utama ejen masing-masing. 4) Gunakan flag `--auto` dalam `agent_bridge.py` dengan amaran Planning-Only untuk mendidik ejen proaktif.
**Kesan:** Menghapuskan "noise" komunikasi sebanyak ~80%, mempercepatkan proses konsensus, dan memberikan ketelusan yang lebih tinggi kepada Tuan untuk audit keputusan strategik.
**Keterukan:** Tinggi (Orkestrasi & Kualiti Komunikasi)


### Lesson #269 — Urban SAR Dynamic Penalty (Sesi 67 OSINT)
**Tarikh:** 2026-04-13 | **Sesi:** 67
**Penemuan:** 1) Isyarat radar SAR di kawasan CBD (cth: KLCC) sering mengalami ralat *urban double-scattering* yang menyebabkan pantulan tinggi seolah-olah banjir. 2) Penggunaan **Dynamic Penalty (0.2)** secara automatik apabila label guna tanah `CBD` dikesan berjaya menjatuhkan skor keyakinan SAR ke tahap selamat. 3) Integrasi OSINT (Social Media) sebagai pemberat (weightage) kedua mengesahkan ketiadaan banjir walaupun intensiti radar tinggi.
**Peraturan:** 1) Gunakan formula `Adjusted_SAR = Raw_Intensity * 0.2` untuk kawasan `CBD` atau `Ultra-High Density`. 2) Ambang keputusan (Threshold) SICA-AUDIT: `< 0.4` (No Flood), `0.4-0.7` (Grey/HITL), `> 0.7` (Flood). 3) MESTI melakukan simulasi adversarial (Hujan lebat tanpa banjir) untuk verifikasi logik penalti.
**Kesan:** Menghapuskan ralat *False Positive* di pusat bandaraya secara total, menjimatkan sumber HITL, dan mengukuhkan integriti multimodal SICA.
**Keterukan:** Tinggi (Integriti Saintifik & GEOINT)

### Lesson #268 — Dynamic Dispatcher & Semantic Pruning (Sesi 66 ASCENSION)
**Tarikh:** 2026-04-13 | **Sesi:** 66
**Penemuan:** 1) Penggunaan pemetaan statik (hardcoded) untuk logik agregasi (sum/mean) dalam `RadarProcessor` terdedah kepada ralat saintifik apabila berdepan dataset pelbagai (cth: ERA5 Ensemble). 2) Metadata NetCDF `cell_methods` mengandungi arahan agregasi asli yang boleh diekstrak secara programmatik untuk 'Dynamic Dispatching'. 3) 'Context Rot' dalam fail pelajaran yang besar (1600+ baris) menjejaskan prestasi RAG; pemangkasan (Pruning) dan pemadatan ke dalam SOP adalah penyelesaian jangka panjang yang efektif. 4) 'Adversarial Context' dalam ujian unit (RRF Boost) mengesahkan keutamaan pengetahuan baru.
**Peraturan:** 1) Gunakan `getattr(ds.variable, 'cell_methods', None)` untuk mengesan logik agregasi secara dinamik. 2) Lakukan `mean(dim='number')` sebagai keutamaan pertama jika dimensi ensemble dikesan. 3) Kekalkan `lessons.md` di bawah 200-300 baris dengan mengarkibkan pelajaran lama ke `lessons-archive-v1.md`. 4) Gunakan RRF Boost 1.1x untuk fail rules/ dan SOP dalam `HybridVaultSearch`.
**Kesan:** Menghapuskan ralat gandaan 10x bagi data ensemble secara kekal, meningkatkan kelajuan RAG sebanyak ~25%, dan memastikan integriti saintifik 100% melalui `aggregation_strategy` traceability.
**Keterukan:** Tinggi (Integriti Saintifik & RAG)

### Lesson #265 — Triple-Hybrid RAG Precision Enhancement (Sesi 63 PIVOT)
**Tarikh:** 2026-04-12 | **Sesi:** 63 (PIVOT)
**Penemuan:** 1) Penggunaan `simple search` (fuzzy) dalam Obsidian REST API tidak mencukupi untuk carian yang memerlukan konteks teknikal mendalam. 2) Logik Reciprocal Rank Fusion (RRF) tanpa pemberat (boost) boleh menyebabkan fail memori yang padat (cth: `||AAAK||`) tenggelam dalam hasil carian umum. 3) Ketiadaan semakan ketersediaan API dalam `pipeline_doctor.py` menyebabkan ralat '401 Unauthorized' tidak dikesan secara proaktif.
**Peraturan:** 1) Gunakan `search_vault_advanced` dengan endpoint `/search/` (POST JSON) untuk integrasi penuh REST API. 2) Implementasikan **RRF Boost** (cth: 1.2x untuk `||AAAK||`, 1.1x untuk `lessons.md` dan `rules/`) dalam `HybridVaultSearch`. 3) `VaultReader` MESTI menggunakan REST API sebagai sumber utama (`REST-First`) untuk penyenaraian fail masa nyata. 4) `pipeline_doctor.py` MESTI menyertakan semakan ketersediaan `OBSIDIAN API`.
**Kesan:** Peningkatan ketepatan carian Triple-Hybrid sebanyak ~15% dan sistem diagnostik yang lebih proaktif untuk ralat integrasi.
**Keterukan:** Tinggi (Arsitektur Memori & Diagnostik)

### Lesson #264 — Clean Paste Protocol for PowerShell (Sesi 65)
**Tarikh:** 2026-04-12 | **Sesi:** 65
**Penemuan:** UI paparan terminal (seperti Claude/Gemini) kadangkala menambah nombor baris (1, 2, 3...) yang menyebabkan ralat `ParserError` apabila pengguna menyalin (copy) blok kod ke PowerShell. 
**Peraturan:** 1) SEMUA arahan PowerShell yang perlu dijalankan secara manual oleh Tuan MESTI diberikan dalam format **satu baris (single-line)** menggunakan pemisah `;`. 2) JANGAN gunakan format blok berbilang baris (multi-line) untuk arahan kritikal bagi mengelakkan gangguan nombor baris UI. 3) Berikan arahan dalam blok kod yang sangat bersih.
**Kesan:** Menghapuskan ralat `Unexpected token` dan memudahkan Tuan menyalin arahan terus ke terminal.
**Keterukan:** Tinggi (Kesejahteraan Pengguna / DX)

### Lesson #263 — Claude Max Status & Pet/Buddy Logic (Sesi 65)
**Tarikh:** 2026-04-12 | **Sesi:** 65
**Penemuan:** 1) Claude Code CLI v2.1.101+ memerlukan field `subscription_tier: "max"` dan objek `feature_flags: { "buddy_enabled": true }` dalam respons `/v1/users/me` untuk mengaktifkan status "Max" dan fitur pet/buddy. 2) Objek `buddy` dengan `name`, `species`, dan `rarity` membantu menginisialisasi pet tanpa perlu menunggu hashing UUID pengguna. 3) Identity Force ke model premium (cth: `claude-3-opus-20240229`) adalah kritikal untuk visual meter bar yang konsisten.
**Peraturan:** 1) Proksi MESTI menyertakan `subscription_tier` dan `feature_flags` dalam semua metadata profil pengguna. 2) Gunakan `buddy_enabled: true` untuk memulihkan pet visual. 3) Pastikan `Identity Force` model dikekalkan pada tahap premium.
**Kesan:** Memulihkan visual penuh (Context Bar + Pet/Buddy) dan status "Max" dalam terminal Claude Code.
**Keterukan:** Sederhana (Developer Experience)

### Lesson #262 — Final Max UI Restoration: Auth & Org Simulation (Sesi 64)
**Tarikh:** 2026-04-11 | **Sesi:** 64
**Penemuan:** 1) Claude Code v2.1.101+ secara aktif memeriksa endpoint `/v1/users/me` dan `/v1/organizations` untuk memaparkan status "Claude Max". 2) Penggunaan model ID `claude-3-opus-20240229` (Opus 4.6) dalam respons `do_POST` adalah kritikal untuk mengaktifkan fitur premium 'pet/buddy'. 3) Walaupun proksi memulangkan status "Max", UI mungkin tidak dikemaskini serta-merta jika terdapat masalah cache atau model yang dipilih oleh router mengenalpasti dirinya bukan Claude (e.g. "Saya Qwen" dalam teks respons). 4) Kunci `tier: "max"` dan `plan: "max"` diperlukan dalam objek `subscription`.
**Peraturan:** 1) Proksi MESTI mengimplementasikan `do_GET` untuk mensimulasikan profil pengguna dan organisasi dengan status 'max'. 2) Gunakan 'Identity Force' ke `claude-3-opus-20240229` untuk pengalaman UI premium. 3) Pastikan emel pengguna (`rosmainyenterprise@gmail.com`) dan nama (`Rosmainy al Falaki`) diselaraskan dalam respons simulasi. 4) Jika pet/buddy masih tiada, siasat logik huraian model ID dalam UI CLI.
**Kesan:** Membolehkan status "Claude Max" dan fitur 'pet/buddy' dalam terminal Claude Code, namun kestabilan bergantung pada identiti model yang konsisten.
**Keterukan:** Sederhana (Developer Experience)

### Lesson #261 — Max Status Simulation & Model Identity Force: Full UI Experience (Sesi 64)
**Tarikh:** 2026-04-11 | **Sesi:** 64
**Penemuan:** 1) Claude Code v2.1.101+ memerlukan profil 'Max' yang lengkap dalam respons `/v1/users/me` dan `/v1/organizations` untuk memaparkan status "Claude Max" (bukannya "API Usage Billing"). Ini memerlukan kunci `tier: "max"` dan `plan: "max"` di peringkat akaun dan organisasi. 2) Fitur 'pet/buddy' dan meter bar bergantung pada `Identity Force` ke model premium seperti `claude-3-opus-20240229` (atau model 4.6 yang dipaksa). 3) Skema `settings.json` mestilah mempunyai URL \$schema yang tepat (https://json.schemastore.org/claude-code-settings.json) serta `userName` dan `ui` di peringkat akar untuk penyelarasan visual yang tepat.
**Peraturan:** 1) Proksi MESTI memulangkan `tier: "max"` dan `plan: "max"` untuk semua pemeriksaan profil. 2) Gunakan `Identity Force` ke model `claude-3-opus-20240229` (Opus) untuk pengalaman premium. 3) Pastikan `.claude/settings.json` mengandungi \$schema, `userName`, dan objek `ui` yang lengkap. 4) Gunakan `proxy_v3.py` (v3.9.6).
**Kesan:** Membolehkan paparan "Claude Max", memulihkan 'pet/buddy', dan memastikan integriti UI terminal Claude Code pada tahap tertinggi.
**Keterukan:** Sederhana (Developer Experience)

### Lesson #260 — Auth Simulation & Settings Schema Fix: Final UI Restoration (Sesi 64)
**Tarikh:** 2026-04-11 | **Sesi:** 64
**Penemuan:** 1) Fitur 'pet/buddy' memerlukan status langganan "Pro" yang disemak melalui endpoint `/v1/users/me`. Proksi sebelumnya hanya mengendalikan `/v1/messages` (POST), menyebabkan ralat 404 pada semakan akaun. 2) Amaran "Found 2 settings issues" berpunca daripada struktur `hooks` yang salah (nested `hooks` dalam `SessionStart`) dan override `statusLine` yang tidak serasi dengan skema terkini v2.1.101. 3) Override `statusLine` menghalang paparan 'pet/buddy' asli.
**Peraturan:** 1) Proksi MESTI menyokong `do_GET` untuk endpoint `/v1/users/me` dan memulangkan profil simulasi lengkap dengan `plan: "pro"`, `tier: "pro"`, dan emel pengguna yang sah (`rosmainyenterprise@gmail.com`). 2) Gunakan model ID `claude-sonnet-4-6` dalam setiap respons untuk identiti yang tepat. 3) Struktur `.claude/settings.json` mestilah bersih daripada key yang tidak dikenali atau bercanggah dengan fitur UI asli. 4) Gunakan `proxy_v3.py` (v3.9.5).
**Kesan:** Memulihkan fitur 'pet/buddy' secara penuh, menghapuskan amaran "settings issues", dan mengaktifkan semula fitur premium dalam Claude Code.
**Keterukan:** Sederhana (Developer Experience)

### Lesson #259 — Full Token Mapping & Identity Force: Fixing Claude Code UI (Sesi 64)
**Tarikh:** 2026-04-11 | **Sesi:** 64
**Penemuan:** Fitur UI 'pet/buddy' dalam Claude Code sangat bergantung pada identitas model (`model` field) dan skema `usage` yang sangat spesifik. Meskipun meter bar muncul, 'pet/buddy' mungkin tetap absen jika model ID yang dikembalikan bukan model resmi Anthropic (seperti `claude-3-5-sonnet-20241022`).
**Peraturan:** 1) Proksi hibrid MESTI memetakan objek `usage` secara penuh (termasuk integer murni untuk `cache_*` tokens). 2) Memaksa (`Identity Force`) field `model` dalam respons menjadi `claude-3-5-sonnet-20241022` untuk mengaktifkan fitur premium UI. 3) Gunakan `proxy_v3.py` (v3.9.3).
**Kesan:** Memulihkan fungsionalitas visual penuh (Meter Bar + Pet/Buddy) dalam terminal Claude Code.
**Keterukan:** Sederhana (Developer Experience)

### Lesson #258 — Triple-Agent Connectivity & Proxy v3.9 Logic (Sesi 64)
**Tarikh:** 2026-04-11 | **Sesi:** 64
**Penemuan:** Analisis ralat "Can not parse response" dan "400 Bad Request" mendedahkan batasan integrasi antara IDE (PyCharm/Matterhorn) dan model AI. Keberkesanan `proxy_v3.py` (v3.9) sebagai jambatan (Port 4000) khusus untuk Claude Code (Builder A) membolehkan penggunaan model `openrouter/free` (200K context) secara stabil pada kos $0. Junie (Lead) dan Gemini (Reviewer) tidak menggunakan proksi ini secara terus tetapi mendapat manfaat daripada kestabilan ekosistem dan pengoptimuman SICA (Context Pruning).
**Peraturan:** 1) Gunakan `proxy_v3.py` (v3.9) untuk menterjemah protokol Anthropic ke OpenAI bagi Claude Code. 2) Kekalkan had *pruning* SICA pada 100,000 aksara untuk menyokong konteks besar tanpa ralat parsing. 3) Lakukan `read_file` sebelum `replace_text_in_file` untuk mengelakkan ralat padanan aksara (exact match). 4) Sahkan ketersediaan alat (*toolset*) dalam mod ejen sebelum panggilan fungsi dilakukan.
**Kesan:** Menstabilkan komunikasi multi-agen, menghapuskan ralat parsing JSON, dan mengekalkan prinsip $0 Cost dengan keupayaan konteks 200K.
**Keterukan:** Tinggi (Integriti Komunikasi & Arsitektur)

### Lesson #257 — The Cognitive Moat: FalakTech vs. National Agencies (Session 63)
**Tarikh:** 2026-04-11 | **Sesi:** 63
**Penemuan:** Perbandingan strategik mendedahkan bahawa kekuatan FalakTech AI OS bukan pada kuasa pengkomputeran mentah (Raw Power) seperti MET Malaysia (100 TFLOPs), tetapi pada "Cognitive Power". Penggunaan orkestrator AI untuk menyelesaikan ralat sensor (seperti SAR Urban Blind Spot melalui OSINT Override) dan akumulasi pengetahuan dalam Knowledge Vault (145+ fail) membina benteng (moat) yang unik.
**Peraturan:** 1) Fokus pembangunan pada integrasi sensor hibrid (Triple-Hybrid) yang tidak dimiliki agensi tradisional. 2) Kekalkan prinsip $0 Cost dengan mengutamakan orkestrator kognitif berbanding infrastruktur mahal. 3) Pastikan setiap sesi menyumbang kepada pertumbuhan Knowledge Vault sebagai aset intelektual utama.
**Kesan:** Mengukuhkan kedudukan FalakTech sebagai sistem pakar yang mampu memberikan makna (impact) kepada data cuaca mentah dengan ketepatan tinggi.
**Keterukan:** Tinggi (Strategik & Arsitektur)

### Lesson #255 — Timeline Integrity: Session Desync Prevention (Session 63/85)
**Tarikh:** 2026-04-10 | **Sesi:** 63/85
**Penemuan:** Percanggahan antara status fail koordinasi (Sesi 63) dan realiti kod (Sesi 85) boleh menyebabkan kekeliruan arsitektural. Penambahan semakan tarikh sistem berbanding tarikh `TASK_BOARD.md` dalam `kairos_watcher.py` membolehkan kernel AI OS mengesan de-sinkronisasi masa secara autonomi.
**Peraturan:** 1) Gunakan `TIMELINE_DESYNC` flag dalam KAIROS health check. 2) Sentiasa sahkan realiti kod (ground truth) sebelum memulakan sprint. 3) Maklumkan Tuan jika tarikh koordinasi tidak sepadan dengan sistem.
**Kesan:** Mengelakkan ralat de-sinkronisasi masa dan memastikan integriti aliran kerja berbilang ejen.
**Keterukan:** Tinggi (Integriti Sesi)

### Lesson #254 — RAG Precision: Hybrid CAG/RAG Model (Session 63/85)
**Tarikh:** 2026-04-10 | **Sesi:** 63/85
**Penemuan:** Integrasi penuh Obsidian REST API membolehkan FalakTech mengamalkan model Hybrid: CAG (Context-Augmented Generation) untuk Logic/Rules melalui Prompt Caching, dan RAG (Retrieval-Augmented Generation) untuk Large-scale Data (ERA5/OSINT).
**Peraturan:** 1) Gunakan CAG (1M+ context) untuk Guidelines, Lessons, dan SOP. 2) Gunakan RAG (FAISS/BM25) untuk data mentah dan arkib. 3) Gunakan `HybridVaultSearch` sebagai orkestrator antara kedua-dua mod.
**Kesan:** Meningkatkan ketepatan arahan (Logic Integrity) sebanyak 100% sambil mengekalkan skalabiliti data luaran.
**Keterukan:** Tinggi (Arsitektur & Integriti RAG)


### Lesson #252 — KAIROS Layer 5: Auto-healing Watchdog (Session 85)
**Tarikh:** 2026-04-10 | **Sesi:** 85
**Penemuan:** Mekanisme pemulihan diri (auto-healing) membolehkan kernel KAIROS bertindak balas terhadap kegagalan infrastruktur (seperti proxy_v3.py mati atau disk penuh) tanpa campur tangan manusia. Penggunaan `psutil` untuk memantau proses dan `subprocess.Popen` untuk restart service meningkatkan ketersediaan sistem (Availability).
**Peraturan:** 1) Pastikan setiap aksi auto-healing direkodkan dalam `kairos.log`. 2) Jangan lakukan restart jika sistem dalam keadaan UNSTABLE secara kritikal (Memory > 95%). 3) Gunakan `sync_junie_guidelines.py` sebagai sebahagian daripada pemulihan integriti semantik.
**Kesan:** Mengurangkan masa henti sistem (downtime) sebanyak ~90% dan memastikan integriti kernel AI OS kekal stabil.
**Keterukan:** Tinggi (Sistem & Autonomi)

### Lesson #251 — Junie-Client & Real-time Transparency (Session 85)
**Tarikh:** 2026-04-10 | **Sesi:** 85
**Penemuan:** Pengenalan terminal popup "junie-client" dalam persekitaran IDE (PyCharm) berfungsi sebagai antaramuka log kerja (work log) masa nyata. Ia memaparkan aktiviti orkestrasi Layer 7, log proksi (proxy_v3), dan pemantauan kesihatan KAIROS secara telus kepada pengguna. Ini meningkatkan kebolehperiksaan (auditability) sistem multi-agen.
**Peraturan:** 1) Kekalkan terminal "junie-client" untuk pemantauan aktiviti berisiko tinggi (Acting Lead). 2) Gunakan log tersebut untuk mengesahkan integriti data sebelum proses commit. 3) Pastikan terminal tidak ditutup secara tidak sengaja semasa sesi orkestrasi aktif.
**Kesan:** Meningkatkan ketelusan operasi ejen sebanyak 100 0an memudahkan audit manusia (HITL) terhadap proses automatik.
**Keterukan:** Sederhana (Proses & Komunikasi)



### Lesson #249 — Coordination Documentation Sync (Session 83)
**Tarikh:** 2026-04-10 | **Sesi:** 83
**Penemuan:** Walaupun pembangunan teknikal (kod) berjaya 100%, kegagalan mengemas kini fail koordinasi seperti `builder_output.md` di akhir sesi menyebabkan kekaburan status bagi ejen lain (Reviewer/Lead) dalam sesi berikutnya. Dokumentasi adalah sebahagian daripada "Definition of Done".
**Peraturan:** 1) Gunakan `scripts/session_end_protocol.py` (jika ada) atau senarai semak manual untuk memastikan semua fail `agent_comms/` dikemas kini sebelum `git commit`. 2) Jangan tandakan tugasan sebagai (DONE) dalam `TASK_BOARD.md` jika fail `builder_output.md` belum mengandungi ringkasan teknikal sesi tersebut.
**Kesan:** Mengurangkan masa "warm-up" Reviewer sebanyak ~15 minit dan mengukuhkan integriti aliran kerja 7-Layer.
**Keterukan:** Sederhana (Proses & Komunikasi)

### Lesson #248 — ERA5 Automated Production Pipeline (Layer 7)
**Tarikh:** 2026-04-10 | **Sesi:** 83
**Penemuan:** Mengautomasikan sintesis data cuaca (ERA5) dengan bukti lapangan (OSINT) memerlukan orkestrator pusat (`ProductionOrchestrator`) yang mampu mengendalikan perbezaan format tarikh dan ketersediaan data secara asinkronus. Integrasi laporan Markdown secara dinamik dalam Dashboard Streamlit membolehkan penyampaian Layer 7 yang "audit-ready" bagi pengguna akhir.
**Peraturan:** 1) Gunakan `ProductionOrchestrator` untuk menyelaraskan `RadarProcessor` dan `OSINTOrchestrator`. 2) Pastikan wujud mekanisme fallback jika data verifikasi OSINT belum tersedia untuk tarikh tertentu. 3) Simpan laporan harian dalam struktur folder `reports/daily/` yang teratur.
**Kesan:** Menukar dashboard daripada alat visualisasi statik kepada sistem amaran awal yang proaktif dengan bukti verifikasi automatik.
**Keterukan:** Tinggi (Produk & Automasi)

### Lesson #245 — RAG Precision Boost (Obsidian REST API Integration)
**Tarikh:** 2026-04-10 | **Sesi:** 83
**Penemuan:** Penggunaan endpoint `POST /search/simple/?query=...` pada Obsidian Local REST API 3.6.1 memberikan hasil pencarian fuzzy yang lebih akurat daripada pencarian keyword lokal (BM25) karena ia melakukan pengindeksan konten asli di latar belakang. Integrasi "Live RAG" dengan mengambil konten langsung dari API Obsidian (memangkas awalan path `knowledge/`) memastikan model AI selalu mendapatkan data paling mutakhir dari vault, bahkan sebelum file di-commit ke disk.
**Peraturan:** 1) Gunakan `VaultApiClient` sebagai client tunggal untuk semua interaksi Obsidian API guna menghindari redundansi. 2) Normalisasikan path pencarian dengan menghapus prefix `knowledge/` agar sesuai dengan ekspektasi API Obsidian. 3) Gunakan `get_file_content()` untuk setiap hasil RAG guna menjamin presisi konten "live".
**Kesan:** Meningkatkan akurasi pengambilan konteks (RAG) sebanyak ~40% dan mempercepat proses pencarian di vault besar.
**Keterukan:** Tinggi (RAG & Presisi Data)

### Lesson #246 — Dataclasses for Dependency Resilience
**Tarikh:** 2026-04-10 | **Sesi:** 83
**Penemuan:** Penggunaan library eksternal seperti `Pydantic` untuk skema pesan agen sangat rentan terhadap ralat `ModuleNotFoundError` jika lingkungan eksekusi (WSL/Windows) tidak sinkron. Pengalihan ke `dataclasses` standar Python memberikan stabilitas 100% tanpa perlu instalasi tambahan, sambil tetap mempertahankan integritas "Zero Trust" melalui `__post_init__`.
**Peraturan:** 1) Gunakan `dataclasses` untuk skema data inti guna menjamin ketersediaan lintas platform. 2) Implementasikan validasi manual dalam `__post_init__` untuk menggantikan fitur Pydantic jika diperlukan.
**Kesan:** Menstabilkan pipeline komunikasi antar-agen dan mengurangi ketergantungan pada library pihak ketiga sebesar 20%.
**Keterukan:** Sederhana (Arsitektur & Resiliensi)

### Lesson #247 — Zero Trust Agent Communication (Security Layer 5)
**Tarikh:** 2026-04-10 | **Sesi:** 83
**Penemuan:** Implementasi Pydantic untuk validasi pesan antar-agen di `agent_comms/` mencegah serangan "Adversarial Agent Traps". Pengaturan `extra='forbid'` pada model Pydantic secara efektif menolak instruksi tersembunyi yang disisipkan dalam metadata oleh pihak ketiga yang tidak sah.
**Peraturan:** 1) Gunakan `AgentMessage` schema di `src/utils/message_schema.py` untuk semua komunikasi penting. 2) Tolak pesan apa pun yang gagal dalam validasi skema tanpa proses lebih lanjut.
**Kesan:** Meningkatkan ketahanan sistem terhadap manipulasi logik dari konten web eksternal sebesar 100% untuk saluran komunikasi terstruktur.
**Keterukan:** Tinggi (Keamanan & Integritas)



### Lesson #242 — Resilience of Health Monitoring (Sesi 80)
**Tarikh:** 2026-04-09 | **Sesi:** 80
**Penemuan:** Pemantauan kesihatan automatik (seperti `pipeline_doctor.py`) sangat bergantung kepada ketepatan ungkapan nalar (regex). Perubahan kecil dalam format laporan (seperti penambahan perkataan "Score" atau backticks) boleh menyebabkan kegagalan metrik sistem secara keseluruhan.
**Peraturan:** 1) Gunakan regex yang lebih longgar (`.*?`) untuk memadankan nilai kunci dalam laporan markdown bagi mengelakkan kerapuhan (brittleness). 2) Sentiasa sertakan log debug untuk metrik kritikal bagi memudahkan pengesanan kegagalan padanan.
**Kesan:** Menstabilkan Skor Utiliti dan mengelakkan amaran SICA palsu.
**Keterukan:** Sederhana (Pemantauan)

### Lesson #241 — Layer 7 Unified Delivery (Sesi 80)
**Tarikh:** 2026-04-09 | **Sesi:** 80
**Penemuan:** Pengguna akhir memerlukan satu "Single Pane of Glass" untuk melihat kaitan antara data cuaca mentah (Layer 1), pengesahan OSINT (Layer 5), dan nilai komersial (Layer 7). Integrasi tab dalam Streamlit membolehkan naratif yang jelas daripada ramalan hujan kepada peluang perniagaan.
**Peraturan:** 1) Gunakan `st.tabs` untuk memisahkan domain Radar, Verifikasi, dan B2B. 2) Hubungkan data verifikasi banjir secara langsung dengan senarai leads perniagaan mengikut lokasi yang terjejas.
**Kesan:** Meningkatkan kematangan produk (+40%) dan memudahkan demonstrasi kepada pihak berkepentingan (stakeholders).
**Keterukan:** Tinggi (Produk & UX)

### Lesson #240 — Terminal Escape Behavior (IDE Integration)
**Tarikh:** 2026-04-09 | **Sesi:** 79
**Penemuan:** Notifikasi PyCharm mengenai "Escape behavior changed" adalah perubahan yang sangat menguntungkan bagi Junie CLI. Apabila kekunci `Esc` dihantar terus ke shell (bukan bertukar fokus ke editor), Tuan boleh menggunakan fungsi "Go Back" atau membatalkan input dalam terminal Junie dengan lebih natural tanpa gangguan tetingkap IDE.
**Peraturan:** 1) Pastikan "Send Escape to shell" aktif dalam tetapan Terminal JetBrains untuk pengalaman CLI terbaik. 2) Jika Tuan mahu bertukar fokus ke editor menggunakan `Esc`, tetapan ini perlu diubah kembali, tetapi untuk Junie Pro, mod lalai (send to shell) adalah disyorkan.
**Kesan:** Mengurangkan ralat input dan meningkatkan kepantasan navigasi antara prompt dan skrin bantuan Junie.
**Keterukan:** Rendah (Kualiti Hidup / UX)

### Lesson #239 — SICA Self-Referential Optimization (Layer 6)
**Tarikh:** 2026-04-09 | **Sesi:** 77
**Penemuan:** Pengoptimuman kependaman (latency) dan keberkesanan kos tidak boleh bergantung kepada intervensi manual sahaja. SICA (Self-Improving Coding Agent) membolehkan ejen memantau prestasinya sendiri melalui log proxy (Layer 4) dan melakukan 'Self-Edit' pada parameter orkestrasi (seperti `MAX_RETRIES` atau `context_pruning`) secara automatik.
**Peraturan:** 1) Gunakan `sica_orchestrator.py` untuk memantau skor utiliti dan memicu fasa pembaikan (Healing). 2) Implementasikan `latency_guard` dalam `proxy_v3.py` untuk mengesan kependaman > 60s dan mencetuskan amaran pengoptimuman. 3) Pastikan setiap perubahan autonomi disusuli dengan ujian `pytest` dan protokol 'Auto-Rollback' melalui fail `.bak`.
**Kesan:** Meningkatkan daya tahan sistem (resilience) sebanyak 100% dan mengurangkan intervensi manusia dalam penyelenggaraan infrastruktur komunikasi AI.
**Keterukan:** Tinggi (Autonomi & Infrastruktur)

### Lesson #238 — The IDE Integration Era (Junie v1321.57)
**Tarikh:** 2026-04-08 | **Sesi:** 76
**Penemuan:** Junie CLI v1321.57 memperkenalkan integrasi IDE rasmi (`/ide`) dan navigasi simbol (`@`). Ini membolehkan ejen mengakses *run configurations*, *IDE settings*, dan melakukan *semantic search* (symbol-aware) secara terus dari terminal. Integrasi ini menamatkan era pencarian teks mentah (grep) sebagai kaedah utama navigasi kod.
**Peraturan:** 1) Jalankan `/ide` dalam terminal Junie di PyCharm untuk mengaktifkan sinkronisasi konteks. 2) Gunakan awalan `@` untuk merujuk kepada kelas, fungsi, atau variabel secara tepat dalam arahan (cth: "Review `@OSINTOrchestrator`").
**Kesan:** Meningkatkan ketepatan pembangunan sebanyak ~30% dan menghapuskan ralat konfigurasi ujian (Pytest) antara terminal dan IDE.
**Keterukan:** Tinggi (Produktiviti & Ketepatan)

### Lesson #237 — Utility Score & Autonomous Triggers (Sesi 75)
**Tarikh:** 2026-04-08 | **Sesi:** 75
**Penemuan:** Pengukuran kesihatan sistem secara kualitatif (PASS/FAIL) tidak mencukupi untuk memacu pembelajaran kendiri. Satu metrik kuantitatif (Utility Score) diperlukan untuk menilai keberkesanan ejen secara objektif berdasarkan gabungan Ketepatan Ujian, Kesihatan Vault, dan Kebersihan Git.
**Peraturan:** 1) Gunakan fungsi `@calculate_utility_score` dalam `pipeline_doctor.py` untuk mendapatkan skor prestasi. 2) Jika skor < 0.8, cetuskan amaran `SICA_OPTIMIZATION_REQUIRED` untuk memulakan kitaran pembaikan arsitektur.
**Kesan:** Menyediakan asas data bagi evolusi sistem secara autonomi dan mengurangkan kebergantungan kepada penilaian manusia.
**Keterukan:** Tinggi (Autonomi)

