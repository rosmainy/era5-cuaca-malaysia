# 📚 LESSONS LEARNED — Persistent Rules

**Purpose:** Every correction from Gemini review, PyCharm inspection, or Tuan feedback becomes a permanent rule here. Claude Code MUST read this file at the start of EVERY session and apply ALL rules before touching any code.

**Format:** [date] | What went wrong | Rule to follow next time

---

## 🔴 CRITICAL RULES (must never violate)

| Date | What Went Wrong | Rule |
|------|----------------|------|
| 2026-03-15 | Assumed proxy_v3.py was ERA5 proxy | ALWAYS verify file purpose before referencing. proxy_v3.py = AI API proxy (StepFun/OpenRouter), NOT data proxy |
| 2026-03-16 | Variable name mismatch: assigned `dataset`, used `ds` | ALWAYS use consistent variable names. Pick ONE name, use it everywhere in the function |
| 2026-03-16 | point_in_state() returned Selangor for KL coordinates | Federal territories (KL/PJY/LBN) are enclaves. ALWAYS sort polygons by area ascending before checking |
| 2026-03-16 | shapely Point(lat, lon) wrong order | shapely Point takes (lon, lat) NOT (lat, lon). ALWAYS explicit: Point(longitude, latitude) |
| 2026-03-16 | Test coordinates outside actual polygon | ALWAYS use representative_point() or verify coordinates against actual GeoJSON polygon before writing tests |
| 2026-03-16 | requirements.txt had UTF-16LE BOM encoding | ALWAYS save text files as UTF-8 without BOM |
| 2026-03-16 | @staticmethod conversion broke variable references | When converting to @staticmethod, ALWAYS verify all variable references still work. Remove `self` param AND check no `self.xxx` usage remains |

## 🟡 STYLE RULES (should follow)

| Date | What Went Wrong | Rule |
|------|----------------|------|
| 2026-03-14 | Used print() instead of logging | ALWAYS use logging module, never print() |
| 2026-03-16 | Unused variable `total_points` left in code | ALWAYS use or remove declared variables. If for debug, wrap in logger.debug() |
| 2026-03-16 | Methods that don't use self not marked static | Mark methods as @staticmethod if they don't access self |

## 🟢 PROJECT-SPECIFIC RULES

| Date | What Went Wrong | Rule |
|------|----------------|------|
| 2026-03-14 | State names didn't match GeoJSON | ALWAYS use W.P. prefix for federal territories: W.P. Kuala Lumpur, W.P. Putrajaya, W.P. Labuan |
| 2026-03-15 | ERA5 precipitation assumed in mm | ERA5 total_precipitation is in METRES. ALWAYS multiply by 1000 for mm |
| 2026-03-15 | Hardcoded file paths | ALWAYS use constants from src/utils/constants.py. Never hardcode paths |
| 2026-03-16 | Used geopandas (too heavy) | Use shapely + json only. No geopandas dependency |

## 📝 HOW TO ADD NEW RULES

When Gemini, Junie, or Tuan finds an error:
1. Determine severity: Critical (🔴), Style (🟡), or Project-specific (🟢)
2. Add to the correct table above
3. Format: | [date] | [what happened] | [rule to prevent it] |
4. Commit with message: "lessons: add rule — [brief description]"


### Session 2026-03-17

23. **OpenRouter powers PyCharm AI:** PyCharm AI Assistant uses OpenRouter API key at https://openrouter.ai/api/v1. All models in OpenRouter accessible via Core features dropdown. This is SEPARATE from proxy_v3.py (which routes Claude Code only). Changing PyCharm AI model does NOT affect terminal agents.

24. **Dual model strategy eliminated:** Core features set to nvidia/nemotron-nano-12b-v2-vl:free permanently. No need for Gemini 2.5 Flash in chat because all coding is done via terminal agents (Claude Code, Gemini CLI, Junie). PyCharm Chat only used for IMAGE READING.

25. **Image reading in PyCharm:** Use AI Chat → attachment "Image..." → select file. Model nvidia/nemotron-nano-12b-v2-vl:free reads images accurately. Ctrl+V paste does NOT work — must use "Image..." attachment button. FREE, unlimited.

26. **PyCharm Chat ≠ Terminal agents:** Core features model only affects PyCharm built-in AI (chat, in-editor suggestions, commit messages). Claude Code (proxy_v3.py → StepFun), Gemini CLI (Google account), Junie (JetBrains managed Gemini 3 Flash) are all independent.

27. **Qwen Code CLI broken:** npm install succeeds but CLI crashes with tiktoken_bg.wasm error. Bug is upstream in qwen-code package. Qwen Code works ONLY via PyCharm AI chat panel (not terminal). Viable as backup builder for chat-based tasks only.

28. **Codex needs OpenAI API key:** Not viable for FREE pipeline. SKIP.

29. **Brave is not a plugin:** Brave search exists only inside Junie (ctrl+b toggle). No standalone Brave plugin for PyCharm.

30. **10+ FREE models on OpenRouter:** StepFun 3.5 Flash, Nemotron 3 Super (1M ctx), Nemotron Nano VL (vision), Arcee Trinity Large (agent), Qwen3 Coder 480B, and more. All $0/M input+output. Balance $9.95 for paid models — preserve for emergency.

31. **PyCharm AI Chat image method:** Click attachment area → "Image..." → browse file. NOT drag-and-drop, NOT Ctrl+V paste. Only way to send images to AI Chat.

32. **Gemini 2.5 Flash cannot read images via OpenRouter:** Error when image attached. Nemotron VL is the only confirmed FREE vision model that works in PyCharm AI Chat.
