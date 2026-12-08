---
title: KAIROS v2.0 Abstract Integration SOP
date: 2026-04-05
session: 62
tags: [kairos, abstract-cli, yolo, autonomy, diagnostics]
lesson_ref: 210
---

### 1. Architecture
KAIROS v2.0 combines three components:
- **Abstract CLI** (~20ms Rust binary): Speed layer for background tasks
- **YOLO Risk Matrix**: Risk assessment before tool execution
- **Memory Graph**: Cross-session diagnostic history

### 2. Integration Pattern

```python
import shutil
from src.utils.yolo_risk import classify_risk

def run_kairos_check(command: str) -> dict:
    """Run diagnostic with risk-aware gating."""
    risk = classify_risk(command)
    
    if risk == "HIGH":
        return {"blocked": True, "reason": "HIGH risk — manual approval needed"}
    
    # Prefer Rust binary for speed; fallback to Python
    abstract_path = shutil.which("abstract")
    if abstract_path:
        # Use Rust binary (~20ms)
        return _run_abstract(abstract_path, command)
    else:
        # Python fallback (~200ms)
        return _run_python_fallback(command)
```

### 3. Fallback Strategy
**Rule:** When integrating external binaries, ALWAYS provide a pure-Python fallback:

```python
if shutil.which("abstract"):
    # Fast path: Rust binary
    result = subprocess.run(["abstract", "memory"], capture_output=True)
else:
    # Slow path: Python equivalent
    result = python_memory_graph()
```

### 4. YOLO Risk Classification
| Risk Level | Action | Example |
|-----------|--------|---------|
| LOW | Auto-execute | `ruff check`, `pytest --co` |
| MEDIUM | Log + execute | `git add`, `pip install` |
| HIGH | Block + notify | `git push`, `rm -rf`, `drop table` |

### 5. Evidence
- Session 53: 6/6 tests pass after path + class fixes
- YOLO regex-based classification: $0 cost (no LLM calls)
- Abstract binary: ~20ms vs Python: ~200ms (10x speedup)

### 6. References
- Lesson #210
- `scripts/kairos_abstract.py`
- `src/utils/yolo_risk.py`
- `tests/test_kairos_abstract.py`
