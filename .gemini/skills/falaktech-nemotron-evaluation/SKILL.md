---
name: falaktech-nemotron-evaluation
description: Benchmark-driven model selection and integration decisions for large MoE models.
---
# SKILL: FalakTech Nemotron Evaluation
**Version:** 1.0.0
**Status:** ARCHIVED
**Pattern:** Benchmark-driven model selection and integration decisions.

## 1. Goal
Evaluate large MoE models like Nemotron-3-Super for complex refactoring tasks using real-world benchmarks.

## 2. Evaluation Results
- **Model:** nvidia/nemotron-3-super-120b-a12b.
- **Result:** FAILED (Analysis only, no executable code generated).
- **Decision:** SKIP integration (Tier 2 not justified).
- **Rationale:** Thinking traces do not guarantee high-quality code generation.

## 3. When to Use
- Deciding on new model integrations.
- Benchmarking Tier 2 vs Tier 1 models.
- Evaluating complex prompt-engineering requirements.

## 4. Key Lessons
- "Thinking traces" ≠ code quality.
- Step 3.5 Flash remains sufficient for all coding tasks.

## 5. Links
- [[nemotron-evaluation]]
- [[strategic-research-nvidia-vs-ollama]]
- [[benchmark-nemotron-vs-step35]]
