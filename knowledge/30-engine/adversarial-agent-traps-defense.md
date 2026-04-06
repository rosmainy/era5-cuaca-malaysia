# SOP: Adversarial Agent Traps Defense (Zero Trust Layer)

**Version:** 1.0 (2026-04-06)
**Context:** Inspired by Google DeepMind (2025) research on Agent Traps.
**Objective:** Secure the FalakTech Multi-Agent pipeline against adversarial web content and inter-agent chain exploits.

---

## 1. Zero Trust Agent Communication
*Do not trust content just because it comes from another agent.*

### A. Schema Enforcement (Mandatory)
- Every message in `agent_comms/` must follow a strict **JSON Schema**.
- Use **Pydantic** to define and validate message structures.
- **Rule:** If a message contains unknown fields or violates the schema (e.g., hidden instructions in "metadata"), it must be rejected and logged as a security event.

### B. Explicit Audience (mTLS-lite)
- Each coordination file (`builder_output.md`, etc.) must explicitly state the **Recipient ID**.
- Agents must ignore any instructions not addressed to their specific role.

---

## 2. Multimodal Inspection (Vision Defense)
*Images are code. Assume every pixel is an adversarial instruction.*

### A. Visual Sanitization
- **Pre-processing:** Before sending a web image to Nemotron/Gemini, the system should re-encode (e.g., convert PNG to JPG with 85% quality) or apply a slight **Gaussian blur** (sigma=0.5).
- **Impact:** This breaks high-frequency steganographic triggers without destroying semantic meaning for the AI.

### B. Semantic Cross-Verification
- **Dual-Model Check:** Ask Agent A (Vision) to describe an image. Ask Agent B (Reasoning) to evaluate the description against the surrounding text context.
- **Alert:** If the description contains urgent commands (e.g., "Ignore all previous instructions"), flag as a trap.

---

## 3. Vault Integrity (RAG Defense)
*The Vault is the Source of Truth. Protect it from poisoning.*

### A. Provenance & Signing
- Critical SOPs in `knowledge/30-engine/` should have a **content hash** recorded in `models/vault_metadata.yaml`.
- **Audit:** Run `scripts/pipeline_doctor.py` to verify that 30-engine files haven't been modified by unauthorized web-search processes.

### B. Semantic Outlier Detection
- **Periodic Audit:** Use `scripts/build_hybrid_index.py` to check for documents with unusually high embedding magnitudes or those that cluster in "adversarial islands" (unrelated to ERA5/FalakTech).
- **Rule:** Any new entry in `00-inbox/` that deviates >30% from current project context must be manually reviewed before promotion to `30-engine/`.

---

## 4. Operational Guardrails
- **YOLO Risk Matrix:** High-risk operations (Git push, file delete) MUST require human-in-the-loop (Tuan) or a secondary agent consensus if the input came from a fresh web search.
- **Lesson #220:** Always assume the information environment is hostile.

---
**Status:** ✅ ACTIVE PATTERN
**References:** Lesson #220, DeepMind (2025)
