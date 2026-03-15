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
