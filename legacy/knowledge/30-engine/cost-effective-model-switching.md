---
tags: [pattern, production, infrastructure, connectivity]
created: 2026-03-30
updated: 2026-04-11
status: active
version: 3.9
source: lessons #128, #258
---

# Cost-Effective Model Switching

## Context
When building complex code, switch to a more capable model (e.g., MiniMax M2.5) via the OpenRouter proxy. For daily operations, use the `openrouter/free` router (v3.9) to maintain $0 cost with up to 200K context support.

## Problem
Free models have capability limits. Using only free models means:
- Slower code generation
- More iterations to get working code
- Missed architectural optimizations

## Solution
Use `proxy_v3.py` (v3.9) as a model router that sits between the agent (specifically Claude Code/Builder A) and OpenRouter. The proxy:
1. Accepts requests from any OpenAI-compatible client (or Anthropic-compatible via conversion).
2. Routes to a configurable `TARGET_MODEL` (currently `openrouter/free`).
3. Maintains full tool-use capability.
4. Logs all requests for traceability.
5. **SICA Optimization (v3.9):** Increased context pruning limit to 100,000 characters to support 200K token models.

Switch models by editing one line:
```python
# proxy_v3.py line 13
TARGET_MODEL = "openrouter/free"  # Latest 200K Free Router (Sesi 64)
# or
TARGET_MODEL = "minimax/minimax-m2.5"  # High-capability SWE-bench
```

## Code Example
```python
# proxy_v3.py lines 12-26 (excerpt)
from typing import Any, Dict, List

TARGET_MODEL = "minimax/minimax-m2.5"  # Switch here

class ProxyHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(length))
        model_requested = body.get("model", "")
        print(f"[REQ] {model_requested} -> {TARGET_MODEL}")

        openai_body = {
            "model": TARGET_MODEL,  # Override to chosen model
            "messages": openai_messages,
            # ... forward to OpenRouter
        }
```

## Evidence
- Lesson #128: MiniMax M2.5 deployed successfully via proxy_v3.py
- Session 33: +5.8% SWE-bench improvement (74.4% → 80.2%)
- Session 64: Transitioned to `openrouter/free` (v3.9) with 200K context after StepFun removal.
- Result: Native architect behavior at $0 cost with expanded context.

## Related Patterns
- [[pre-sprint-analyst-pattern]]
- [[junie-backup-builder]]