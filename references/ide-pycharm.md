# 🛠️ IDE KNOWLEDGE — JetBrains PyCharm
# General knowledge file — NOT project-specific
# Reusable across ALL projects using Agent Teams
# Agents: READ for IDE awareness, UPDATE when discovering new capabilities
# RULE: Do NOT add project-specific details here

Last Updated: 2026-03-18

---

## EDITIONS
- **PyCharm Community**: Free, open-source. Python development, basic features.
- **PyCharm Professional**: Paid. Adds Scientific Mode, Database Tools, Web frameworks, Remote Interpreter.
- **Check your edition**: Help → About PyCharm

---

## FEATURES TESTED

### ✅ Run Configurations (CONFIRMED WORKING)
- **Location**: Run → Edit Configurations
- **Setup**: Add → Python tests → pytest → set target folder + interpreter
- **Shortcut**: Shift+F10 = run all tests (one-click)
- **Speed**: ~6x faster than terminal pytest (2.38s vs 14.60s typical)
- **Tip**: Set working directory to project root for correct imports
- **Common issue**: "No pytest runner found" = pytest not in selected interpreter. Fix: install pytest in correct .venv.

### ✅ AI Actions (CONFIRMED WORKING)
- **Trigger**: Highlight code → Right-click → "AI Actions..."
- **Options**: Explain Code, Generate Documentation, Suggest Refactoring, Find Bugs
- **Powered by**: Whatever model set in AI Assistant settings (e.g., Nemotron VL via OpenRouter)
- **Cost**: FREE if using free OpenRouter model
- **Best for**: Quick code understanding without opening separate chat

### ✅ AI Chat (CONFIRMED WORKING)
- **Location**: Right sidebar → AI Chat panel
- **Image reading**: Click attachment → "Image..." → select file from disk (NOT Ctrl+V)
- **Model**: Configurable via Settings → AI Assistant → select model
- **Free models**: OpenRouter provides 10+ free models including vision models

### ✅ AI Chat — Image Reading (CONFIRMED WORKING)
- **Model**: nvidia/nemotron-nano-12b-v2-vl:free (via OpenRouter)
- **Method**: AI Chat panel → click attachment icon → "Image..." → select file from disk
- **NOT**: Ctrl+V paste (does not work for images)
- **Capabilities**: Describe screenshots, read diagrams, analyze UI mockups, read error screenshots
- **Cost**: $0 (free OpenRouter model)
- **Use case**: When human cannot describe a visual issue — attach screenshot, AI reads it

### ✅ AI Chat — Code Explanation via Right-Click (CONFIRMED WORKING)
- **Trigger**: Highlight any code → Right-click → "AI Actions..." → Explain Code
- **Output**: Detailed breakdown — class overview, method analysis, workflow summary, performance notes
- **Model**: Uses whatever model set in Settings → AI Assistant (default: Nemotron VL)
- **Speed**: Instant — no need to copy-paste code into separate chat
- **Other actions**: Generate Documentation, Suggest Refactoring, Find Bugs
- **Cost**: $0 (free OpenRouter model)

### ✅ Python Interpreter Management
- **Location**: Settings → Project → Python Interpreter
- **Key**: Interpreter MUST match packages. Python 3.10 interpreter + Python 3.11 packages = crash.
- **Add interpreter**: Gear icon → Add → Existing → browse to .venv/Scripts/python.exe
- **Package management**: Can install/uninstall packages from GUI (+ button)
- **Refresh**: Click refresh icon to re-scan installed packages

### ✅ Terminal Tabs
- **Rename**: Right-click tab → Rename
- **Convention**: Use emoji prefix for clarity (🔌 PROXY, 🔨 BUILD, 👁️ REVIEW, etc.)
- **Each tab**: Independent shell session with own environment

### ✅ Code Inspections
- **Location**: Code → Inspect Code (whole project scan)
- **Real-time**: Yellow/red highlights in editor gutter
- **Catches**: Type errors, unused imports, PEP 8 violations, unreachable code
- **AI cannot see these**: Only human (IDE user) can read inspection results
- **Key role**: Final quality gate in agent pipeline

### ✅ Python Console
- **Location**: Bottom panel → Python Console
- **Uses**: Quick testing, data exploration, import verification
- **Warning**: Console may lock .venv python.exe — stop before deleting .venv

### ❌ Scientific Mode (NOT AVAILABLE — Professional Only)
- **Requires**: PyCharm Professional edition
- **Features**: Variable explorer, plot viewer, documentation panel
- **Alternative**: Use Python Console for basic data inspection

---

## FEATURES UNTESTED (EXPLORE WHEN NEEDED)

### ⏳ HTTP Client
- **Location**: Tools → HTTP Client (or create .http file)
- **Purpose**: Test REST APIs directly from IDE
- **Potential**: Test CDS API, OpenRouter API without browser/curl

### ⏳ Database Tools (Professional Only)
- **Purpose**: Visual database browser, SQL editor
- **Potential**: SQLite/PostgreSQL for data storage projects

### ⏳ Remote Interpreter
- **Purpose**: Run code on remote server/cloud
- **Potential**: Execute on GPU server for heavy processing

### ⏳ Profiler
- **Location**: Run → Profile
- **Purpose**: Performance analysis, find bottlenecks
- **Potential**: Optimize data processing pipeline

### ⏳ Debugger
- **Location**: Run → Debug (Shift+F9)
- **Features**: Breakpoints, variable inspection, step-through
- **Potential**: Debug complex data transformations

### ⏳ Refactoring Tools
- **Location**: Refactor menu (Ctrl+Alt+Shift+T)
- **Features**: Rename, Extract Method, Change Signature, Move
- **Potential**: Safe code restructuring with IDE tracking all references

### ⏳ Live Templates
- **Location**: Settings → Editor → Live Templates
- **Purpose**: Code snippets with tab-completion
- **Potential**: Create templates for common patterns (test functions, class structure)

### ⏳ File Watchers
- **Location**: Settings → Tools → File Watchers
- **Purpose**: Auto-run commands when files change
- **Potential**: Auto-run tests on save, auto-format on save

---

## KEYBOARD SHORTCUTS (ESSENTIAL)

| Shortcut | Action |
|----------|--------|
| Shift+F10 | Run last configuration |
| Shift+F9 | Debug last configuration |
| Ctrl+Shift+F10 | Run current file |
| Alt+Enter | Quick fix / intention actions |
| Ctrl+Alt+L | Reformat code (PEP 8) |
| Ctrl+Shift+I | Quick Definition popup |
| Ctrl+Q | Quick Documentation |
| Ctrl+B | Go to definition |
| Ctrl+Alt+Shift+T | Refactor this |
| Double Shift | Search everywhere |
| Ctrl+E | Recent files |
| Ctrl+Shift+A | Find action (command palette) |

---

## PYCHARM + AI AGENTS INTEGRATION

### What IDE Can Do That AI Cannot:
- Live type checking and error detection
- Real-time import validation
- Visual breakpoint debugging
- Performance profiling
- Refactoring with reference tracking
- Package dependency resolution

### What AI Can Do That IDE Cannot:
- Write new code from specification
- Understand business logic and intent
- Code review with context awareness
- Generate tests from requirements
- Explain complex code in natural language

### Optimal Combination:
- AI writes code → IDE validates quality → Human inspects both
- AI suggests fix → IDE verifies no side effects → Human approves
- IDE detects error → Human reports to AI → AI fixes → IDE re-validates

### OpenRouter Integration
- PyCharm AI Assistant connects to OpenRouter (separate from proxy_v3.py terminal agents)
- Settings → AI Assistant → Model → select from 10+ free models
- Free models include vision (Nemotron VL), coding (Qwen3 Coder 480B), reasoning (Nemotron 3 Super)
- Core features model: Set to Nemotron VL for image capability
- Credit: Preserve paid credit for emergency — free models sufficient for daily use

---

## COMMON ISSUES & FIXES

### "No pytest runner found"
- **Cause**: pytest not installed in selected interpreter
- **Fix**: Install pytest in correct .venv: `python -m pip install pytest`

### .venv python.exe locked
- **Cause**: Python Console or process using .venv
- **Fix**: Stop all Python processes → Rename-Item .venv .venv-old → recreate

### Interpreter shows wrong Python version
- **Cause**: Multiple Python installations, wrong .venv selected
- **Fix**: Settings → Python Interpreter → Add → Existing → browse correct path

### pip launcher error (wrong path)
- **Cause**: pip.exe hardcoded to different project path
- **Fix**: Always use `python -m pip` instead of `pip`

### Import errors in IDE but works in terminal
- **Cause**: IDE using different interpreter than terminal
- **Fix**: Verify Settings → Python Interpreter matches terminal `where.exe python`

---

## UPDATE LOG
| Date | Discovery | Added By |
|------|-----------|----------|
| 2026-03-18 | Nemotron VL image reading + AI Actions detail | Session 18 |
| 2026-03-18 | OpenRouter integration section | Session 18 |
| 2026-03-18 | Run Config, AI Actions, Scientific Mode status | Session 18 |
| 2026-03-18 | Python Console locks .venv | Session 18 |
| 2026-03-18 | AI Chat image reading method | Session 17 |
| 2026-03-18 | Terminal tab renaming | Session 17 |
