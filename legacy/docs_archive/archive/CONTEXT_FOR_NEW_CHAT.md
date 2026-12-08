---
title: Context for AI Assistant
type: reference
status: archived
tags: [docs, context, ai-assistant, archive]
created: 2026-03-01
updated: 2026-03-27
---

# CONTEXT FOR AI ASSISTANT - ERA5 Cuaca Malaysia Project

> ARAHAN: Baca dokumen ini sepenuhnya sebelum menjawab.
> User: Rosmainy al Falaki dari FalakTech.

---

## 1. MAKLUMAT PROJEK

- Nama: ERA5 Cuaca Malaysia / ERA5-GEMPA (FalakTech Weather)
- Lokasi: C:\Users\rosma\era5-cuaca-malaysia
- Python: 3.12.9 (Conda era5) + 3.11 (Microsoft Store untuk proxy)
- IDE: PyCharm (Junie + Claude Code + PowerShell terminals)
- Git: branch main
- Fokus: Ampang, Selangor (3.15N, 101.76E)
- Data: ERA5 46 tahun (1979-2025), Open-Meteo, GFS, MET Malaysia

---

## 2. FAIL DOKUMENTASI

| Fail | Tujuan | Auto-baca? |
|------|--------|------------|
| CLAUDE.md | Arahan untuk Claude Code (Anthropic standard) | Ya, auto |
| SKILLS.md | Panduan 3-terminal workflow v2.0 | Perlu suruh |
| HANDOVER.md | Sejarah dan konteks projek | Perlu suruh |
| CONTEXT_FOR_NEW_CHAT.md | Fail ini untuk new chat | Untuk manusia |
| README.md | Dokumentasi projek (353 baris) | Untuk umum |

---

## 3. SETUP 3-TERMINAL (100% PERCUMA)

Konsep:
- JUNIE = PEKERJA 1 (PyCharm native, debug visual)
- CLAUDE CODE = PEKERJA 2 + PENASIHAT (FULL POWER via proxy v3)
- POWERSHELL = PELAKSANA (run, test, git)

Kemampuan:
| Kemampuan | Junie | Claude Code | PowerShell |
|-----------|-------|-------------|------------|
| Baca fail | Ya | Ya (proxy) | Ya |
| Tulis fail | Ya | Ya (proxy) | Ya (manual) |
| Search | Ya | Ya (proxy) | Ya |
| Run command | Ya | Ya (proxy) | Ya |
| Debug visual | Ya | Tidak | Tidak |
| Brainstorm | Ya | Ya | Tidak |

---

## 4. KONFIGURASI

### proxy_v3.py (FAIL UTAMA - JANGAN PADAM)
- Translate Anthropic format ke OpenAI format ke OpenRouter
- Tool Use: ENABLED (baca, tulis, search, bash, git)
- Model default: stepfun/step-3.5-flash:free
- Port: localhost:4000
- Tukar model: edit TARGET_MODEL dalam proxy_v3.py

### .claude/settings.json
- ANTHROPIC_BASE_URL: http://localhost:4000
- ANTHROPIC_API_KEY: sk-dummy
- ANTHROPIC_MODEL: claude-sonnet-4-20250514

### PowerShell $PROFILE
- Function Start-ClaudeProxy (start proxy + set REAL_API_KEY)
- ANTHROPIC_API_KEY = sk-dummy
- ANTHROPIC_BASE_URL = http://localhost:4000

### OpenRouter
- Provider: openrouter.ai
- Key: sk-or-v1-... (dalam $PROFILE)
- Usage: ~$0.05 | Baki: ~$9.95
- Model percuma: suffix :free = $0

### Claude Code CLI
- Version: v2.1.72
- Location: C:\Users\rosma\.local\bin\claude.exe
- Username: Rosmainy al Falaki

---

## 5. SOP HARIAN

Terminal 1: cd projek lalu Start-ClaudeProxy (jangan tutup)
Terminal 2: cd projek lalu claude (auto-baca CLAUDE.md)
Terminal 3: Junie terus guna
Terminal 4: PowerShell untuk run, test, git

---

## 6. MODEL PERCUMA (March 2026)

- stepfun/step-3.5-flash:free (DEFAULT, tool use works)
- qwen/qwen3-coder:free (rate-limited)
- meta-llama/llama-3.3-70b-instruct:free
- google/gemma-3-27b-it:free
- mistralai/mistral-small-3.1-24b-instruct:free

---

## 7. STATUS PROJEK

Siap:
- 3-terminal workflow dengan tool use
- CLAUDE.md, SKILLS.md v2.0, README.md 353 baris
- Config, download scripts, visualization scripts
- proxy_v3.py berfungsi penuh

Perlu dibuat:
- app.py KOSONG (entry point)
- Unit tests
- Type hints
- Error handling D: drive
- PROJECT_MAP.md

---

## 8. TROUBLESHOOTING

- Claude "model not found" -> /model claude-sonnet-4-20250514
- Proxy 401 -> Check REAL_API_KEY dalam $PROFILE
- Proxy 429 -> Tukar TARGET_MODEL dalam proxy_v3.py
- Proxy connection refused -> Start-ClaudeProxy dulu

---

## 9. COPY KE PROJEK BARU (4 fail)

1. CLAUDE.md (auto-baca oleh Claude Code)
2. SKILLS.md (panduan workflow)
3. proxy_v3.py (proxy dengan tool use)
4. .claude/settings.json (config)

$PROFILE sudah system-wide.

---

11 March 2026 | Rosmainy al Falaki | FalakTech | Proxy V3
