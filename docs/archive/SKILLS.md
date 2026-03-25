---
title: Multi-Agent Team Workflow Guide
type: reference
status: archived
tags: [docs, skills, multi-agent, guide, archive]
created: 2026-03-13
updated: 2026-03-27
---

# SKILLS.md - Panduan Multi-Agent Team Workflow (FalakTech Weather Project)

> Panduan lengkap untuk mengendalikan projek ERA5 Cuaca Malaysia dengan sistem AI multi-agent
> Dibina oleh: Rosmainy al Falaki | FalakTech
> Versi: 3.0 (13 Mac 2026) - Multi-Agent Integration untuk Weather Dashboard

---

## 1. Konsep Multi-Agent untuk FalakTech Weather 🚀

Projek ini menggunakan **3 AI Agent** berasingan yang bekerja bersama dalam **3 terminal serentak**:

```
    Tuan Rosmainy (User)
           |
     -----+-----
     |         |
[ Claude Code ]    [ Gemini CLI ]
    (Builder)       (Reviewer)
     |         |
     -----+-----
           |
        [ Junie ]
      (Memory)
     |
[PowerShell Terminals]
```

### Prinsip Utama:
- **Separation of Concerns**: Setiap agent ada peranan spesifik
- **No Single Point of Failure**: Jika satu agent limit, yang lain bolehambil-alih
- **Human-in-the-Loop**: Tuan Rosmainy sebagai coordinator akhir
- **Zero Cost**: semua model percuma via OpenRouter atau built-in

---

## 2. Peranan Setiap Agent 👥

### 2.1 Claude Code - "THE BUILDER" 🛠️
**Identiti:** WORKER 2 + ADVISOR untuk ERA5 Cuaca Malaysia

**Kemampuan:**
- ✅ Baca/tulis kod dengan penuh tool use (via proxy_v3.py)
- ✅ Plan architecture dan implementasi
- ✅ Refactor code berdasarkan standard PEP8
- ✅ Error diagnosis dan debugging
- ✅ Generate documentation
- ❌ Tidak boleh debug visual (guna Junie untuk itu)

**Power By:** OpenRouter free model (default: stepfun/step-3.5-flash:free)
**Konfigurasi:** `CLAUDE.md` - Developer Mode ON dengan rule strict

**Specialties untuk projek ini:**
- Multi-model weather data integration (Open-Meteo, RainViewer, ERA5)
- Streamlit UI dengan Folium maps
- Bayesian ensemble forecasting untuk Ampang, Selangor
- Hyperlocal radar visualization

### 2.2 Gemini CLI (Junie) - "THE DEBUGGER + QUICK EDITOR" 🔍
**Identiti:** Pekerja 1 dengan PyCharm native integration

**Kemampuan:**
- ✅ Baca/tulis fail dengan PyCharm IDE integration
- ✅ Debug visual dengan PyCharm debugger (breakpoint, step-through)
- ✅ Quick edits yang Claude Code tak boleh (IDE-native)
- ✅ Refactor dengan visual assistance
- ❌ Tak ada tool use untuk external operations
- ❌ Rate-limited pada free tier

**Power By:** Google Gemini (PERCUMA untuk masa terhad dalam PyCharm Pro)

**When to use Gemini:**
- Bila Claude Code return 429 (rate limit)
- Debugging kompleks yang perlukan visual inspection
- Quick one-liner edits
- Testing code snippets dalam Python console

### 2.3 THE REVIEWER (Optional - Ada di MULTI_AGENT_GUIDE.md) 📋
**Identiti:** Code Quality Gatekeeper

**Kemampuan:**
- ✅ Run unit tests (pytest)
- ✅ Code linting (flake8, black)
- ✅ Security scan
- ✅ Generate coverage reports
- ❌ Tak write code (hanya review)

**Power By:** OpenRouter free model dengan persona reviewer
**Trigger:** Called setelah Claude Code siap feature

---

## 3. SOP Harian - Daily Workflow 🔄

### Session Start (Setiap hari/sekali start PyCharm)

**Terminal 1 (PowerShell - Proxy Manager):**
```powershell
cd C:\Users\rosma\era5-cuaca-malaysia
Start-ClaudeProxy
```
*Biarkan terminal ini berjalan sepanjang sesi*

**Terminal 2 (Claude Code CLI):**
```powershell
cd C:\Users\rosma\era5-cuaca-malaysia
claude
```
*Arahan awal: "Baca Junie memory dan CLAUDE.md. Siap untuk hari ini."*

**Terminal 3 (Junie/PyCharm Native):**
- Buka tab terminal dalam PyCharm
- Pilih "Junie" dari dropdown terminal
- Kemaskini: `junie what is the current task status?`

### Standard Development Cycle:

```
1. CLARIFY (Claude Code + User)
   User: "Tambah radar rainfall prediction untuk negeri Selangor"
   Claude: "Baik, saya plan approach, baca existing code dulu"

2. PLAN (Claude Code)
   Claude baca: src/config.py, src/data_sources/, src/visualization/
   Claude output: Architecture plan dalam terminal

3. IMPLEMENT (Claude Code)
   Claude code: src/data_sources/rainviewer_new.py
   Claude test: python -m pytest tests/unit/test_rainviewer.py

4. REVIEW (Optional Reviewer Agent)
   Claude: "Junie, trigger reviewer untuk fail baru ini"
   Reviewer: Run tests, lint, security check

5. DEBUG (Jika gagal - Gemini/Junie)
   PowerShell: python app.py
   Jika error: Claude Code baca error, fix
   Atau: Debug dengan Junie visual debugger

6. COMMIT (PowerShell)
   git add src/data_sources/rainviewer_new.py
   git commit -m "feat: tambah RainViewer API v2 integration untuk Selangor radar"

7. MEMORIZE (Junie)
   Junie: Update tasks.md dengan progress baru
```

---

## 4. Command Penting untuk Setiap Terminal 🎯

### Terminal PowerShell 1 (Proxy Manager)
```powershell
# Start proxy server (services untuk Claude Code)
Start-ClaudeProxy

# Stop proxy
Stop-ClaudeProxy

# Restart proxy jika modifikasi proxy_v3.py
Restart-Service ClaudeProxy

# Check proxy log
Get-Content .claude/proxy.log -Tail 50 -Wait
```

### Terminal PowerShell 2 (Claude Code CLI)
```powershell
# Interactive mode (default)
claude

# Non-interactive dengan prompt
claude "Baca src/config.py dan buat summary"

# With context file
claude --context CLAUDE.md "Plan untuk feature radar baru"

# Clear context jika stuck
claude /clear

# Switch model (see section 6)
claude /model stepfun/step-3.5-flash:free

# Check usage
claude /usage
```

### Terminal Junie (PyCharm Native)
```
# Check task status dari memory
junie what is the current task status?

# Read failed tasks dari error log
junie show recent errors

# Update task progress
junie task add "Implement Open-Meteo ensemble" in_progress

# Quick search dalam projek
junie find "def get_rainfall_data"

# Generate docs dari codebase
junie document src/processing/

# Reset memory jika corrupted
junie memory reset --confirm
```

### Terminal PowerShell 3 (Execution - Pelaksana)
```powershell
# Run Streamlit app
streamlit run app.py

# Run dengan hot reload untuk development
streamlit run app.py --server.runOnSave true

# Unit tests
pytest tests/ -v

# Integration tests only
pytest tests/integration/ -v

# Linting
flake8 src/
black src/ --check
mypy src/ --config-file mypy.ini

# Git workflow
git status
git add src/processing/bayesian_ensemble.py
git commit -m "feat: Bayesian ensemble model untuk rainfall prediction"
git push origin main

# Install dependencies
pip install -r requirements.txt
pip install "open-meteo>=0.4.0"

# Check data files
dir data/geojson/
Test-Path data/geojson/malaysia_states.geojson
```

---

## 5. Cara Tukar Model Proxy (Free Tier) 🔄

### Option 1: Edit proxy_v3.py (Permanent change)
Buka `proxy_v3.py`, cari line:
```python
# Default model
TARGET_MODEL = "stepfun/step-3.5-flash:free"  # <- Tukar sini
```

Masukkan nama model dari senarai percuma OpenRouter:
- `stepfun/step-3.5-flash:free` (DEFAULT - general + tool use)
- `qwen/qwen3-coder:free` (Python coding specialist)
- `meta-llama/llama-3.3-70b-instruct:free` (Reasoning)
- `google/gemma-3-27b-it:free` (General Q&A)
- `mistralai/mistral-small-3.1-24b-instruct:free` (Quick tasks)

Simpan dan restart proxy:
```powershell
Restart-Service ClaudeProxy
```

### Option 2: Environment Variable (Temporary)
```powershell
# Di terminal sebelum Start-ClaudeProxy
$env:TARGET_MODEL = "qwen/qwen3-coder:free"
Start-ClaudeProxy
```

### Option 3: CLI command (Runtime only - tak persist)
```powershell
# Di terminal Claude Code
/claude /model qwen/qwen3-coder:free
```

### Current Free Model Status (Mac 2026):
| Model | Rate Limit | Tool Use | Recommended For |
|-------|-----------|----------|----------------|
| stepfun/step-3.5-flash:free | 10 req/min | ✅✅✅ | Default - all tasks |
| qwen/qwen3-coder:free | 5 req/min | ✅✅ | Python coding only |
| meta-llama/llama-3.3-70b-instruct:free | 3 req/min | ❌ | Complex reasoning |
| google/gemma-3-27b-it:free | 10 req/min | ✅ | Quick Q&A |

---

## 6. Troubleshooting Guide 🛠️

### Problem: Claude Code "429 Too Many Requests"

**Symptom:** CLI errorrate limit exceeded

**Solution:**
1. Tunggu 1 minute (cool down)
2. Tukar model dengan yang lebih generous:
   ```powershell
   # Edit proxy_v3.py
   TARGET_MODEL = "stepfun/step-3.5-flash:free"  # Most generous
   ```
3. Restart proxy: `Restart-Service ClaudeProxy`
4. Jika masih gangu, guna Junie untuk task sementara

---

### Problem: Proxy "401 Unauthorized"

**Symptom:** OpenRouter API key invalid

**Solution:**
1. Check API key dalam `$PROFILE` atau environment variable:
   ```powershell
   echo $env:REAL_API_KEY
   ```
2. Jika kosong, setkan semula:
   ```powershell
   $env:REAL_API_KEY = "sk-or-v1-YOUR_NEW_KEY"
   ```
3. Verify key di https://openrouter.ai/keys
4. Restart proxy

---

### Problem: Proxy connection refused

**Symptom:** Claude Code tak boleh connect ke localhost:4000

**Solution:**
1. Pastikan proxy berjalan:
   ```powershell
   Get-Process | Where-Object {$_.ProcessName -like "*proxy*"}
   ```
2. Jika tak ada, start: `Start-ClaudeProxy`
3. Check port 4000 tak blocked:
   ```powershell
   netstat -ano | findstr :4000
   ```
4. Restart PyCharm jika perlu (port tak release)

---

### Problem: Junie tak respond atau stuck

**Symptom:** Terminal Junie freeze atau tak accept commands

**Solution:**
1. Restart Junie terminal (close tab, buka baru)
2. Jika masih tak work, restart PyCharm
3. Clear Junie memory ( hati-hati - akan lose context):
   ```bash
   rub_delete .junie/memory/
   ```
4. Re-sync dengan Claude Code memory

---

### Problem: Claude Code tak boleh debug visual

**Symptom:** Agent cakap "I can't debug visually"

**Solution:**
- Claude Code memang tak boleh debug visual by design
- Use Junie untuk debugging:
  - Set breakpoint dalam PyCharm
  - Run script dengan Junie terminal
  - Use PyCharm debugger controls
- Untuk error tracing, guna Claude Code + stack trace:
  ```powershell
  claude "Baca error ini daniberi solusi: [paste error]"
  ```

---

### Problem: Inconsistent behavior between agents

**Symptom:** Claude Code dan Gemini bagi suggestion yg berbeza

**Solution:**
1. Source of truth Always: `CLAUDE.md` + `GEMINI.md`
2. Jika conflict, ikut `CLAUDE.md` (Claude Code is THE BUILDER)
3. Update `GEMINI.md` untuk incorporate lessons learned
4. Junie memory harus update concurrency issues

---

### Problem: Rate limit dengan model tertentu

**Symptom:** Error msg "rate limit exceeded" dari OpenRouter

**Solution:**
1. Tukar model yang lebih generous (see section 5)
2. Implement backoff strategy - wait 60s before retry
3. Distributive task: bagi kerja antara Claude Code dan Junie
4. Consider upgrade OpenRouter plan jika perlu

---

### Problem: Dependencies conflict

**Symptom:** Import error atau library version mismatch

**Solution:**
1. Run Gemini untuk diagnose dependency issues:
   ```powershell
   junie "Analyze requirements.txt dan detect conflicts"
   ```
2. Update requirements.txt dengan exact versions:
   ```txt
   streamlit==1.38.0
   open-meteo==0.4.0
   folium==0.17.0
   ```
3. Reinstall:
   ```powershell
   pip install -r requirements.txt --force-reinstall
   ```

---

### Problem: Data source API down (Open-Meteo/RainViewer)

**Symptom:** Script gagal fetch data dari external API

**Solution:**
1. Test API manually dulu:
   ```powershell
   curl "https://api.open-meteo.com/v1/forecast?latitude=3.15&longitude=101.76&current=temperature_2m"
   ```
2. Check rate limit: https://open-meteo.com/en/terms (free tier 10k req/day)
3. Implement fallback dalam code:
   ```python
   try:
       data = fetch_openmeteo()
   except Exception as e:
       logger.error(f"API down: {e}")
       data = get_cached_data()  # fallback
   ```
4. Cache data locally dalam `data/cache/` untuk development

---

## 7. Fail Kritikal untuk Projek Ini ⚠️

**JANGAN HAPUS atau modify tanpa approva Tuan Rosmainy:**

| Fail | Maklumat | Sebab |
|------|----------|-------|
| `proxy_v3.py` | Proxy server untuk Claude Code | Connects ke OpenRouter, tool use support |
| `src/config.py` | Konfigurasi projek | API keys, location settings, constants |
| `data/geojson/malaysia_states.geojson` | GeoJSON Malaysia | Map rendering untuk Folium |
| `CLAUDE.md` | Instructions untuk Claude Code | Auto-load setiap session |
| `requirements.txt` | Python dependencies |的环境 setup |
| `app.py` | Entry point Streamlit | Main aplikasi |

**Modifikasi perlu**: updateJunie memory dan git commit dengan descriptive message.

---

## 8. Multi-Agent Coordination Protocol 🤝

### Communication Rules:
1. **Claude Code** adalah primary executor - user arahan langsung kepadanya
2. **Junie** fungsi sebagai backup dan visual debugger
3. **Reviewer** (jika ada) hanya dipanggil untuk quality gate
4. **PowerShell** untuk execution sahaja, tidak untuk AI interactions

### Conflict Resolution:
```
1. Jika Claude vs Gemini conflicting:
   User: "Kedua-dua perbincangan, saya pilih Claude approach"
   Update GEMINI.md dengan decision rationale

2. Jika agent tak faham context:
   User/claude: "Baca CLAUDE.md subsection [X]"
   Agent: Summarize understanding before proceed

3. Jika memory mismatch:
   User: "Junie, reconcile dengan Claude memory"
   Junie: Merge tasks.md dengan latest Claude changes
```

### Meeting Cadence:
- **Daily Standup** (via Claude): "What did we do yesterday? What today?"
- **Weekly Review** (via Junie): Summarize tasks.md, error trends
- **Monthly Retro**: Update MULTI_AGENT_GUIDE.md dengan lessons learned

---

## 9. Templates untuk Quick Start 🚀

### Template: New Feature Request
```
User: "Tambah feature X untuk enhance radar accuracy"

Claude Response Template:
1. Plan: [1-2 paragraph architecture]
2. Files to modify: [list dengan paths]
3. Dependencies: [new libraries如果需要]
4. Testing approach: [unit/integration test strategy]
5. Timeline estimate: [hours/days]
```

### Template: Bug Report
```
User: "Error di app.py line 120: IndexError"

Claude Response Template:
1. Read the error context: [Read file dengan Grep]
2. Root cause analysis: [1-2 sentences]
3. Fix: [code patch]
4. Prevention: [input validation, error handling]
```

### Template: Performance Issue
```
User: "App slow bila render map dengan 1000 markers"

Claude Response Template:
1. Profile: Identify bottleneck [data fetching? rendering?]
2. Optimization strategy: [clustering, pagination, caching]
3. Implementation: [code changes]
4. Metrics: Expected improvement [frame rate, load time]
```

---

## 10. Resources & References 📚

| Resource | Link | Notes |
|----------|------|-------|
| OpenRouter Free Models | https://openrouter.ai/models?pricing=free | Update senarai percuma |
| Open-Meteo API Docs | https://open-meteo.com/en/docs | weather data integration |
| RainViewer API | https://www.rainviewer.com/api.html | Real-time radar tiles |
| Streamlit Folium | https://folium.streamlit.app/ | Map rendering examples |
| ERA5 Data | https://cds.climate.copernicus.eu/ | 46-year climatology |

**FalakTech Internal Docs:**
- `WORKFLOW_WEATHER.md` - Detailed weather dashboard spec
- `MULTI_AGENT_GUIDE.md` - Original agent architecture
- `CLAUDE.md` - Developer rules (this project)
- `GEMINI.md` - Reviewer standards (create if needed)

---

## 11. Quick Reference Card 🃏

```
┌─────────────────┬─────────────────────────┬──────────────────────────┐
│   Terminal      │     Primary Use        │   Key Commands           │
├─────────────────┼─────────────────────────┼──────────────────────────┤
│ PowerShell 1    │ Claude Proxy Server    │ Start-ClaudeProxy        │
│                 │                        │ Restart-Service Claude   │
├─────────────────┼─────────────────────────┼──────────────────────────┤
│ Claude Code     │ Code Implementation    │ claude "prompt"          │
│ CLI             │ + Planning             │ /model [name]            │
├─────────────────┼─────────────────────────┼──────────────────────────┤
│ Junie           │ Debugging + Quick Edit │ junie what status?       │
│ (PyCharm)       │ + Visual Inspection    │ junie find "pattern"     │
├─────────────────┼─────────────────────────┼──────────────────────────┤
│ PowerShell 3    │ Execution + Git        │ streamlit run app.py     │
│ (Execution)     │                        │ pytest tests/            │
└─────────────────┴─────────────────────────┴──────────────────────────┘

Common Switches:
  Tahan off Claude Code -> baca Junie memory dulu
  Bila stuck 429 -> Tukar model atau guna Junie
  Debug visual -> Selalu guna Junie breakpoint
  Bincang architecture -> Claude Code (plan first)
```

---

## 12. Best Practices untuk Projek Weather Dashboard 🌦️

1. **Always test dengan real coordinates:** Ampang = (3.15, 101.76)
2. **Cache aggressively:** Weather data berbayar? Cache dalam Redis/sqlite
3. **Graceful degradation:** Jika API down, tunjukkan cached data
4. **Error boundaries:** Streamlit app tak boleh crash kerana network error
5. **Unit test coverage:** Minimum 80% untuk core logic (model ensemble)
6. **Documentation in code:** English comments approved, Bahasa user-facing
7. **Git hygiene:** Commit per logical change, message dengan conventional commits
8. **Memory updates:** Junie memory update setiap significant milestone

---

*"Tiga terminal, tiga AI, sifar kos, full power - cuaca Malaysia macam pro!"*

**— Rosmainy al Falaki, FalakTech 2026**