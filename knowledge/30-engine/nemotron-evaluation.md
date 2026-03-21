---
title: Nemotron-3-Super Evaluation
tags: [engine, nemotron, benchmark, evaluation, decision, archived]
status: archived
created: 2026-03-20
session: 24B
decision: skip-integration
links: [pipeline-v2-6, rag-integration, strategic-research-nvidia-vs-ollama]
---

# Nemotron-3-Super Evaluation (Session 24B)

## Objective
Evaluate Nemotron-3-Super (120B MoE, 1M context, 85.6% PinchBench) as a potential Tier 2 Architect Agent for complex refactoring tasks. The goal was to determine if its high parameter count and reasoning capabilities could provide superior structural guidance compared to the Tier 1 model (Step 3.5 Flash).

## Research Phase (Tasks 1-2)
Two primary platforms were evaluated for accessing the Nemotron-3-Super model via the cloud at $0 cost:

### 1. Ollama Cloud
- **Model:** `nemotron-3-super:120b-cloud`
- **FREE tier:** 5-hour renewable sessions
- **Rate limit:** 10 RPM
- **Context:** 256K tokens (cloud tier)
- **Verdict:** Viable but LIMITED due to lower rate limits and manual session resets.
- **Reference:** [[research-ollama-cloud-access]]

### 2. NVIDIA Build (PRIMARY)
- **Model:** `nvidia/nemotron-3-super-120b-a12b`
- **FREE tier:** 40 RPM rate-limited, unlimited tokens
- **Context:** 1M tokens confirmed
- **"Thinking" traces:** Supported via `enable_thinking: true`
- **Verdict:** BEST option for integration due to higher RPM and stable OpenAI-compatible endpoint.
- **Reference:** [[research-nvidia-build-access]]

## Integration Test (Task 4)
A test script `tests/test_nemotron_api.py` was developed to verify connectivity and "Thinking" trace extraction.

**Results:**
- ✅ **Basic connection:** Working (Status 200)
- ✅ **"Thinking" traces:** Confirmed visible (successfully extracted `<think>` tags)
- ⚠️ **Response time:** 77.92s (slow but functional for non-interactive tasks)
- ✅ **API reliability:** Stable throughout 10+ trial calls
- **Conclusion:** API integration successful; technical capability confirmed.

## Benchmark Test (Task 5)
The test task was a real-world refactor of `era5_api.py` to use `urllib3.Retry` for improved reliability.

### Step 3.5 Flash (Tier 1)
- **Time:** 15 minutes (total task time)
- **Code output:** ✅ Full refactored file provided
- **Tests:** ✅ 12/12 passed (including mock retry scenarios)
- **Quality:** Production-ready, PEP 8 compliant, idiomatic
- **Result:** Success

### Nemotron-3-Super (Tier 2 candidate)
- **Time:** 142 seconds (API call duration)
- **Code output:** ❌ **NONE** (Analysis only, no executable code generated)
- **Tests:** ❌ Cannot run (No code generated to test)
- **Quality:** N/A
- **Root cause:** Prompt confusion. Nemotron analyzed the existing code and provided detailed reasoning in its "Thinking" trace but failed to generate the actual refactored Python code in the response body.

**Benchmark file:** [[benchmark-nemotron-vs-step35]]

## Decision (Task 9)
**VERDICT: Skip Nemotron Integration (Option C from benchmark)**

**Rationale:**
1. **No code generation:** An AI that analyzes without producing executable output is unusable for builder-centric tasks.
2. **Step 3.5 Flash sufficient:** The 15-minute refactor time for Step 3.5 Flash is acceptable and results in verified production code.
3. **Network latency:** The 77-142s response time from the NVIDIA Build API adds significant overhead without providing better output.
4. **Reliability concerns:** Prompt confusion during a standard refactoring task suggests brittleness in handling specific developer instructions.
5. **Cost/benefit:** Implementing a complex Tier 2 architecture (routing, dual agents, logic splitting) does not justify the minimal (or negative) gain from the current Nemotron model.

**Alternatives considered:**
- Keeping Nemotron for architecture research (non-coding) using Local Ollama if hardware permits.
- **Future stance:** Revisit if prompt engineering techniques improve or if newer model versions (e.g., Nemotron-4) are released on the API Catalog.

## Lessons Learned
1. **"Thinking traces" ≠ Code quality:** Visible reasoning is helpful for debugging but does not guarantee the model will follow through with the final output.
2. **Benchmark > Marketing:** The 85.6% PinchBench claim (higher than Step 3.5 Flash) was not validated in our real-world coding task.
3. **API working ≠ Integration viable:** A successful technical connection (200 OK) is only the first step; behavioral alignment is the true test of utility.
4. **Step 3.5 Flash proven:** The model has successfully completed 10+ MVP tasks and multiple refactors reliably. It remains the backbone of the Product Factory.
5. **Tier 2 not needed yet:** The current single-tier pipeline (Claude Code + Gemini + Junie) handles project complexity adequately for Phase 1.

## Files Created (Session 24B)
- **Research:**
    - `knowledge/00-inbox/research-ollama-cloud-access.md` (545 words)
    - `knowledge/00-inbox/research-nvidia-build-access.md` (532 words)
- **Testing:**
    - `tests/test_nemotron_api.py` (181 lines, working)
    - `benchmark_nemotron_refactor.py` (test script)
    - `nemotron_refactor_output.txt` (API response raw data)
- **Documentation:**
    - `agent_comms/benchmark-nemotron-vs-step35.md` (Full benchmark analysis)
    - `knowledge/30-engine/nemotron-evaluation.md` (This summary)
- **Code improvements (Side benefit):**
    - `src/data_sources/era5_api.py` — Now uses `urllib3.Retry` (Refactored by Step 3.5 Flash)
    - `src/config.py` — Optional session parameter added for better dependency injection

## Pipeline Impact
- **Before Session 24B:** Pipeline v2.7 — Claude Code (Step 3.5 Flash) → Gemini CLI → Junie. (Plus RAG from Session 24A).
- **After Session 24B:** **UNCHANGED** (v2.7 maintained).
- **Knowledge Base:** Nemotron research and evaluation archived for future reference.
- **Security/Reliability:** No regressions introduced; existing code improved during the benchmarking process.

## Future Considerations
If revisiting Nemotron or similar large MoE models:
- Test with stricter prompts: e.g., "Output ONLY code, no analysis or markdown text."
- Attempt smaller, more focused refactor tasks (single function vs. full file).
- Compare against newer industry benchmarks (Gemini 2.0, Claude 3.5 Sonnet) as they become available on free tiers.
- Evaluate primarily for non-coding tasks like architecture diagram synthesis or large-scale research summary.

## References
- [[pipeline-v2-6]] — Current pipeline foundation
- [[rag-integration]] — Session 24A success documenting semantic search
- [[strategic-research-nvidia-vs-ollama]] — Initial Session 23 research
- [[benchmark-nemotron-vs-step35]] — Full benchmark results
- [[research-ollama-cloud-access]] — Ollama Cloud details
- [[research-nvidia-build-access]] — NVIDIA Build details
