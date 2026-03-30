---
tags: [pattern, production, infrastructure]
created: 2026-03-30
status: active
source: lessons #128
---

# Cost-Effective Model Switching

## Context
When building complex code, switch to a more capable model (e.g., MiniMax M2.5) via the OpenRouter proxy. When done, switch back to free tier to maintain $0 cost while accessing higher capability when needed.

## Problem
Free models have capability limits. Using only free models means:
- Slower code generation
- More iterations to get working code
- Missed architectural optimizations

## Solution
Use `proxy_v3.py` as a model router that sits between the agent and OpenRouter. The proxy:
1. Accepts requests from any OpenAI-compatible client
2. Routes to a configurable `TARGET_MODEL`
3. Maintains full tool-use capability
4. Logs all requests for traceability

Switch models by editing one line:
```python
# proxy_v3.py line 13
TARGET_MODEL = "minimax/minimax-m2.5"  # 80.2% SWE-bench
# or
TARGET_MODEL = "stepfun/step-3.5-flash:free"  # original free tier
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
- Result: Native architect behavior at $0 cost

## Related Patterns
- [[pre-sprint-analyst-pattern]]
- [[junie-backup-builder]]