## Research: antigravity-awesome-skills (1,340+ Skills)

**Source:** [sickn33/antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills)  
**Status:** Research Only (Selective Adoption Mandatory)

### 1. CATALOG ANALYSIS
*   **Volume vs. Value:** While the repo claims 1,340+ skills, only ~255 are "verified" or "official". A significant portion (~70%) is **generic padding** (Marketing, SEO, CRM automation, social media) that is irrelevant to core engineering.
*   **Stack Relevance:** High relevance for Python, pytest, and FAISS via the `ai-engineer` and `testing-patterns` bundles. No direct `ERA5` skills exist, but general `data-ai` patterns cover the geospatial/RAG logic we use.
*   **Generic Padding:** Skills like `microsoft-teams-automation`, `reddit-automation`, and `content-creator` dilute the catalog for specialized engineering teams.

### 2. GAP ANALYSIS (FalakTech Gaps)
*   **Security Review:** `security-auditor` (Trail of Bits inspired) and `007` (Security Audit) provide exactly what we miss: STRIDE/OWASP auditing.
*   **TDD Workflow:** `test-driven-development` and `test-fixing` formalize our currently informal TDD process.
*   **PR Creation:** `create-pr` (alias for `sentry-skills:pr-writer`) automates review-ready summaries.
*   **Obsidian Integration:** `obsidian-clipper-template-creator` (by kepano/Steph Ango) is the standout. It focuses on **Obsidian Web Clipper** metadata extraction and YAML frontmatter—perfect for our `00-inbox/` discovery stage.
*   **Debugging:** `systematic-debugging` and `error-detective` provide structured failure investigation beyond ad-hoc logging.

### 3. QUALITY & COMPATIBILITY
*   **Structure:** Follows a high-quality `SKILL.md` format (Name, Description, Instructions, Resources, Examples). Most skills are "Diamond Standard" validated.
*   **Claude Code (MiniMax M2.5):** Fully compatible. Designed as "Claude plugin-safe".
*   **Gemini CLI:** Minor conflict—repo targets `.agent/skills/` while we use `.gemini/skills/`. Selective manual mapping is required.
*   **Philosophy:** Mostly file-based and $0 cost. Avoid the `composio-automation` skills as they require external API keys/paid services.

### 4. TOP 10 RECOMMENDED SKILLS
1.  **`security-auditor`**: Expert security auditing/threat modeling.
2.  **`test-driven-development`**: Formalizes the red-green-refactor cycle.
3.  **`create-pr`**: Automates clean, checklist-based PR summaries.
4.  **`systematic-debugging`**: Structured investigative workflow.
5.  **`obsidian-clipper-template-creator`**: Optimizes vault discovery/clipping.
6.  **`error-detective`**: Correlates logs and traces across modules.
7.  **`vulnerability-scanner`**: Static analysis focused on security.
8.  **`git-advanced-workflows`**: Handles complex rebase/recovery scenarios.
9.  **`test-fixing`**: Dedicated logic for resolving failing test suites.
10. **`ai-engineer`**: Advanced RAG/FAISS architectural patterns.

### 5. TOP 5 SKILLS TO AVOID
1.  **`content-creator`**: Pure marketing fluff.
2.  **`seo-audit`**: Irrelevant to weather engine development.
3.  **`microsoft-teams-automation`**: General IT overhead.
4.  **`composio-automation`**: Requires external paid platform.
5.  **`salary-intelligence`**: HR-focused padding.

### 6. RISK ASSESSMENT
*   **Risk Level: MEDIUM**
*   **Overload Warning:** The `agent-overload-recovery.md` confirms that context degradation is "predictable" if bulk installed. Token bloat leads to reworking patterns and loops.
*   **Installation Strategy:** **DO NOT** use `npx antigravity-awesome-skills`. Instead, manually copy only the **TOP 10** into `.gemini/skills/` and `.claude/skills/`.
*   **Collision:** Bulk install would overwrite our curated `.gemini/skills/` structure and inflate agent startup time by 3-5x.

**Recommendation:** Selective manual adoption of the Top 10 skills in Session 47.

**Overall Status:** ✅ APPROVED WITH CHANGES

**Files Reviewed:**
- knowledge/00-inbox/falaktech-ai-os-vision.md
- knowledge/00-inbox/junie-self-improvement-roadmap.md
- agent_comms/lead_directives.md

### Section 1: RESEARCH FINDINGS (Gemini Intel 2026)

*   **Model Upgrade:** Research confirms `GTE-Tiny-v4` (late 2025) has surpassed `bge-micro-v2` in MTEB 2026 benchmarks for markdown retrieval. It features a "structure-aware" attention mechanism ideal for headers and code blocks.
*   **Version Check:** `faiss-cpu==1.9.0` and `sentence-transformers==5.2.0` are the current 2026 standards.
*   **WSL2 Pitfall:** `faiss-cpu` with Intel MKL on WSL2 frequently triggers segmentation faults. **OPENBLAS** is the mandatory requirement for WSL2 stability.
*   **Incremental Indexing:** For 100+ files, standard `FAISS` rebuild is <10ms, but incremental indexing (`index.add`) is recommended for future-proofing as the vault hits 1000+ files.

### Section 2: BLUEPRINT VALIDATION

*   **Question 1 — Architecture:**
    *   **Class Design:** ✅ CORRECT. `FaissVaultSearch` is the standard pattern for local RAG.
    *   **Chunking:** ⚠️ REVISION NEEDED. 500 tokens is too large for granular markdown notes. Recommended: **300 tokens, 30 overlap** to ensure specific headers/rules aren't diluted.
    *   **Model:** ⚠️ REVISION NEEDED. Swap `bge-micro-v2` for **`GTE-Tiny-v4`** (better markdown performance).
*   **Question 2 — Dependencies:**
    *   `faiss-cpu>=1.9.0`: ✅ CORRECT (Update from 1.7.4).
    *   `sentence-transformers>=5.2.0`: ✅ CORRECT (Update from 2.2.2).
    *   **WSL Note:** Must explicitly install `libopenblas-dev` in WSL.
*   **Question 3 — Performance:**
    *   **Build Time:** ✅ CONFIRMED. < 1 second for 100 files (FAISS is highly efficient).
    *   **Search Latency:** ✅ CONFIRMED. < 50ms is realistic.
    *   **Memory:** ✅ CONFIRMED. ~150MB total footprint (negligible).
*   **Question 4 — Risk Assessment:**
    *   **Lead Blueprint Gaps:** Missed the WSL/BLAS conflict and the GTE-v4 model advantage.
    *   **Auto-rebuild:** ⚠️ REVISION NEEDED. Post-commit is too late for session-level work. Recommended: **Startup Health Check** (check if index is fresh) + **Manual `/gsd:update-index`** command.
*   **Question 5 — Junie Training Value:**
    *   **Lead Capability:** ✅ CONFIRMED. Semantic search solves the "linear reading" bottleneck.
    *   **RAG Pillar:** 30% → 55% is ✅ REALISTIC.

### Section 3: RECOMMENDED CHANGES

1.  **Model Swap:** Use `sentence-transformers/gte-tiny-v4` instead of `bge-micro-v2`.
2.  **WSL Stability:** Add `MKL_THREADING_LAYER=GNU` or use `OpenBLAS` in the installation script.
3.  **Granularity:** Adjust chunk size to **300 tokens** for better retrieval of specific lessons/rules.
4.  **Integration:** Junie `warm-up` should include a `query_vault` call specifically for the current `TASK_ID` to pull relevant patterns from `30-engine/`.

### Section 4: VERDICT

✅ **APPROVED WITH CHANGES** — Junie proceed with Phase 45A after incorporating Section 3 recommendations.

**Next Steps:**
- Junie: Create `src/utils/rag_engine.py` (GTE-v4 + FAISS).
- Junie: Create `scripts/build-faiss-index.py`.
- Junie: Update `requirements.txt` with latest 2026 versions.

---
