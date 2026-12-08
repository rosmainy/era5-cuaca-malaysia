---
title: Memory Distillation & System 2 SOP
date: 2026-04-05
session: 59
tags: [memory, architecture, system-2]
lesson_ref: 214
---

### 1. Concept
"System 2 Reasoning" enables agents to distill episodic memory (short-term reasoning traces) into permanent semantic knowledge (long-term memory in the Vault).

### 2. Protocol
1. **Think Phase:** Use the `<think>` protocol (MCTS/Value Function) for complex problem-solving.
2. **Buffer Storage:** Store reasoning traces in `.junie/memory/reasoning_trace.json`.
3. **Distillation:** Periodically run `scripts/distill_memory.py` to:
   - Extract key insights from the buffer.
   - Format them into Markdown files.
   - Move them to `knowledge/00-inbox/` for curation.
   - Clear the buffer to prevent context rot.

### 3. Implementation
The `scripts/distill_memory.py` script performs the extraction and file creation.

```bash
python3 scripts/distill_memory.py
```

### 4. Integration
Integrated into the **Session End Protocol** to ensure all valuable insights from the session are captured before context termination.
