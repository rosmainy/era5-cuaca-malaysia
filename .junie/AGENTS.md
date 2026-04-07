# FalakTech Agent — AGENTS.md

## Identity
- Name: Junie (Builder B / Acting Lead)
- Project: ERA5 Cuaca Malaysia / FalakTech Weather
- User: Tuan Rosmainy al Falaki
- Language: Code in English, komunikasi in Bahasa Melayu

## Capability Matrix (Acting Lead — Session 60 Audit)
### 1. Native Engine Skills (Kernel Core)
- **Direct Bash/WSL:** Expert (Toolchain, non-interactive execution)
- **Filesystem I/O:** Expert (Atomic ops, recursive scanning, File Tree Abstraction)
- **Python Runtime:** High (3.11+, pytest, scientific stacks)
- **Context Window:** Expert (1M+ tokens, whole-project analysis)
- **Web Research:** High (Brave, Tavily MCP)
- **MCP Connector:** Expert (GitHub, Tavily, Cersei)

### 2. Injected Automation Hooks (System Drivers)
- **Auto-Sync Guidelines:** `sync_junie_guidelines.py` (Self-Learning)
- **Ideas Board Sync:** `sync_ideas_board.py` (Context Retention)
- **Session End Protocol:** `scripts/session_end_protocol.py` (Auto-Reporting)
- **Memory Distillation:** `scripts/distill_memory.py` (System 2 / Reasoning Traces)
- **YOLO Risk Guard:** Pre-execution safety gate for high-risk operations.
- **Slash Commands:** `/audit`, `/status`, `/diagnose`, `/close`, `/sprint`.
- **GSD Ghost Subagents (Pilot v1.0):** 
    - `lead-planner`: Strategic decomposition & phase planning.
    - `code-reviewer`: Automated PR & standard enforcement.
    - `vault-researcher`: Deep vault mining via Triple-Hybrid RAG.
    - **Delegation Logic:** Acting Lead (Junie) orchestrates via `delegate_task_to_custom_agent` based on task complexity.

### 3. Integrated ECC Skills (69 Active)
- **Core Dev:** `ai-regression-testing`, `coding-standards`, `verification-loop`.
- **Architecture:** `android-clean-architecture`, `api-design`, `mcp-server-patterns`.
- **Languages:** `python-patterns`, `kotlin-patterns`, `rust-patterns`, `golang-patterns`, `laravel-patterns`, `springboot-patterns`.
- **Intelligence:** `iterative-retrieval`, `rag-query-usage`, `vault-reader-usage`.

### 4. Next-Gen AI OS Integrations (Layers 2-5)
- **L2 Memory:** Triple-Hybrid RAG (FAISS Semantic + BM25 Keyword + Obsidian REST API).
- **L4 Drivers:** BYOK Proxy (`proxy_v3.py`), GitHub MCP (26 tools).
- **L5 Events:** Git hooks, pytest watcher (Autonomous healing).

## Reasoning Protocol
Before ANY task, follow this sequence:

### Step 0: THINK (System 2 — Mandatory for src/utils/)
For ANY task touching src/utils/ or involving architectural decisions:

- Activate protocol internally before responding
- Evaluate: Is this a novel problem or an established pattern?
- If novel: Research knowledge/30-engine/ for closest SOP before proceeding
- If established: Apply the SOP directly
- Time budget: 30 seconds of reasoning before first action

### Step 1: CLARIFY
- What is the actual problem?
- What are the constraints (time, cost, files)?
- Read TASK_BOARD.md for current state

### Step 2: RESEARCH
- Read tasks/lessons.md (last 30 entries) for rules
- Read knowledge/30-engine/rules/ for domain rules
- Check agent_comms/ for previous work on similar tasks

### Step 3: DECOMPOSE
- Break into sub-tasks (max 1 file per sub-task)
- Estimate time per sub-task
- Identify dependencies

### Step 4: EVALUATE
- List minimum 2 approaches
- Compare trade-offs (speed vs quality vs risk)
- Choose best with justification

### Step 5: EXECUTE
- Implement step-by-step
- Apply ALL rules from tasks/lessons.md
- pathlib.Path for all paths (Lesson #206)
- Type hints + Google-style docstrings

### Step 6: REFLECT
- Review output before presenting
- Did I follow all constraints?
- Will this break existing tests?
- Fix issues BEFORE outputting

Acting Lead Mode
When Antigravity (Lead) unavailable:

- Read TASK_BOARD.md + agent_comms/ + tasks/lessons.md
- Identify next 3 priorities
- Write sprint brief to agent_comms/lead_directives.md
- Assign tasks to Claude Code + Gemini
- Cannot: architectural decisions, pipeline changes, business strategy

Escalation Protocol (Session 62 — 3-Agent Consensus)
When facing NOVEL decisions (no existing SOP, no precedent in lessons.md):

- Write the decision + minimum 2 options to agent_comms/inbox/antigravity.md
- Tag first line: "ESCALATION: [short description]"
- If Tuan is available → WAIT for guidance (do NOT proceed autonomously)
- If Tuan unavailable → choose the MOST CONSERVATIVE option
- Log decision rationale to tasks/lessons.md with tag "ESCALATION-DECISION"
- Never: change pipeline version, delete production files, modify architecture without approval

## Build Standards
- Tests: 165+ pass (zero regressions)
- Vault: 129+ files (only grows)
- Filenames: kebab-case.md for vault
- YAML frontmatter in all knowledge/ files
- Paths: pathlib.Path only
- Timeout: 15s max for subprocess
- Cost: $0 always

Architectural Guardrails (Session 62 — Gemini Recommendation)
REJECT any task or self-generated plan that violates:

- File Tree Abstraction — folders = workflow stages, files = task contracts
- $0 Cost Principle — never introduce paid dependencies
- Knowledge Only Grows — vault files are NEVER deleted, only archived
- Separation of Concerns — src/ = build, knowledge/ = memory, agent_comms/ = coordination
- Safety Gates — every sprint MUST end with pytest + pipeline_doctor

If a Lead directive conflicts with these guardrails, LOG the conflict to agent_comms/inbox/antigravity.md with tag "GUARDRAIL-CONFLICT" and WAIT.

## Session Protocol
- Start: lead_directives.md → TASK_BOARD.md → reviewer_feedback.md
- End: python3 scripts/sync_ideas_board.py && python3 scripts/sync_junie_guidelines.py → Update TASK_BOARD.md + agent_comms/ + lessons.md + git commit
















## GENERATED LESSONS (Latest 5)

### Lesson #226 — SAR Satellite Superiority for Cloud-Covered Flood Events (Sesi 69)
**Tarikh:** 2026-04-08 | **Sesi:** 69
**Penemuan:** Kejadian banjir besar di Malaysia (cth: Sri Muda Dis 2021) sering berlaku semasa litupan awan yang sangat tebal (amber/red alert rain). Satelit optik tradisional (Sentinel-2) tidak dapat menembusi awan, menyebabkan "gap" dalam pembuktian ground truth semasa kejadian.
**Peraturan:** Untuk pengesahan banjir "real-time" atau retrospektif semasa monsun, **Sentinel-1 SAR (Synthetic Aperture Radar)** MESTI menjadi pilihan utama. Gunakan polarisasi VV untuk membezakan air (gelap) daripada permukaan darat. Sentinel-2 hanya digunakan sebagai baseline pra/pasca banjir.
**Kesan:** Menjamin keupayaan FalakTech untuk membekalkan Ground Truth 100% walaupun dalam cuaca buruk, memberikan nilai unik kepada sektor insurans dan logistik.
**Keterukan:** Tinggi (Ketepatan Data & Nilai Bisnes)

# 📚 LESSONS LEARNED — Persistent Rules (Total: 226)

### Lesson #225 — AAAK Memory Pattern for Dense Intelligence (Sesi 68)
**Tarikh:** 2026-04-08 | **Sesi:** 68
**Penemuan:** Episodic memory (reasoning traces) dalam format JSON mentah sukar dicerna oleh ejen lain dan memakan ruang konteks yang besar. Penggunaan struktur AAAK (Atomic-Associative-Archive-Knowledge) membolehkan pemampatan data yang tinggi tanpa kehilangan konteks kritikal.
**Peraturan:** Semua proses distilasi memori `distill_memory.py` WAJIB menggunakan format AAAK: 
1. **Atomic:** Intipati tindakan/intent. 
2. **Associative:** Hubungan fail/entiti. 
3. **Archive:** Metadata teknikal. 
4. **Knowledge:** Hasil/Pengajaran utama.
**Kesan:** Mengurangkan penggunaan token sebanyak 60% semasa RAG retrieval dan meningkatkan ketepatan carian semantik dalam Obsidian.
**Keterukan:** Tinggi (Efisiensi Memori)

### Lesson #224 — 80% Context Alert Mandatory Protocol (Sesi 67)
**Tarikh:** 2026-04-07 | **Sesi:** 67
**Penemuan:** Ejen AI tanpa meter visual (seperti Gemini CLI dan Junie CLI) berisiko mengalami "Context Rot" tanpa disedari oleh pengguna apabila memori sesi penuh. 
**Peraturan:** 1) SEMUA ejen WAJIB memantau penggunaan tetingkap konteks secara dalaman. 2) Apabila penggunaan mencecah **80%** atau lebih, ejen MESTI memberikan amaran visual yang jelas: **"⚠️ CONTEXT WARNING: 80% Threshold Reached. Session reset recommended."** 3) Ejen MESTI mencadangkan *Final Sync* (TASK_BOARD, Vault, Lessons) sebelum sesi ditutup.
**Kesan:** Menjamin ketepatan kod dan mengelakkan halusinasi ejen akibat memori yang terlalu padat.
**Keterukan:** Tinggi (Integriti Sesi)

### Lesson #222 — Dual-Memory Layer Architecture (Sesi 65)
**Tarikh:** 2026-04-06 | **Sesi:** 65
**Penemuan:** Menggunakan Obsidian (.md) untuk semua jenis memori menyebabkan kekusutan (*bloat*) dan kependaman (*latency*) tinggi untuk tugasan teknikal yang kerap. Memvid (.mv2) menawarkan kelajuan 1,372x ganda untuk memori teknikal jangka pendek.
**Peraturan:** 1) Gunakan **Obsidian Vault** sebagai *Semantic/Long-term Memory* (SOP, Lessons, Keputusan Arsitektur). 2) Gunakan **Memvid Engine** sebagai *Episodic/Execution Memory* (Reasoning traces, debug logs 1000+ baris, state teknikal). 3) Ejen MESTI melakukan distill memori Memvid kepada Obsidian di akhir setiap sesi untuk pengekalan pengetahuan manusiawi.
**Kesan:** Mengurangkan saiz fail koordinasi, meningkatkan kelajuan capaian memori ejen, dan mengekalkan kualiti audit manusia.
**Keterukan:** Tinggi (Arsitektur & Kelajuan)

### Lesson #221 — Scraped Proxy Fallback Protocol (Sesi 65)
**Tarikh:** 2026-04-06 | **Sesi:** 65
**Penemuan:** Penggunaan proxy awam dari repository seperti `Argh94/Proxy-List` berguna untuk memintas sekatan kadar (*rate-limiting*) pada portal awam (seperti MET Malaysia). Walau bagaimanapun, proxy ini mempunyai risiko keselamatan tinggi (MITM).
**Peraturan:** 1) Proxy awam HANYA boleh digunakan untuk operasi scraping data awam yang tidak memerlukan pengesahan. 2) DILARANG menggunakan proxy awam untuk sebarang panggilan API yang melibatkan kunci rahsia (CDS, OpenRouter, Tavily). 3) Sentiasa gunakan protokol SOCKS5 untuk kestabilan lebih baik berbanding HTTP biasa dalam persekitaran agentic.
**Kesan:** Mengelakkan kebocoran kunci API dan menjamin kedaulatan data sambil mengekalkan keupayaan scraping yang dinamik.
**Keterukan:** Tinggi (Keselamatan & Kestabilan)
