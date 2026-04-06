# LEAD DIRECTIVES — Session 65 🛡️
## Meta
- Sprint: Session 65 — RAG & Architecture Audit
- Status: ✅ COMPLETE
- Strategy: Ground Truth Verification
- Executor: Junie (Builder B)
- Reviewer: Gemini (Reviewer)
- Reference: Lesson #220, #221, #222

## SPRINT CLOSED — Session 65 🛡️
- **Status:** ✅ COMPLETE
- **Outcome:** RAG optimized (REST API), Architecture audited, and Memory Layers defined (Dual-Memory Strategy).
- **Lessons:** Added #222 (Dual-Memory Layer Architecture).
- **Ready for:** Session 66 (ERA5 Production Run).

---

# LEAD DIRECTIVES — Session 66 🟢
## Meta
- Sprint: Session 66 — ERA5 Production & Hybrid Memory
- Status: 🟢 READY
- Strategy: Production-Grade Stability
- Executor: Builder A (Trinity) / Builder B (Junie)
- Reviewer: Gemini (Reviewer)

## Objectives
1. **ERA5 Download:** Download NetCDF data from CDS API.
2. **Proxy Manager:** Build `src/utils/proxy_manager.py` for fallback scraping.
3. **Memvid SDK:** Integrate `memvid-sdk` for episodic memory.
4. **Data Agent:** Execute async production run.

## Constraints
- Follow Lesson #221 (Proxy security).
- Follow Lesson #222 (Memory distillation protocol).
- Use CPU-only Torch for WSL stability (Lesson #191).
