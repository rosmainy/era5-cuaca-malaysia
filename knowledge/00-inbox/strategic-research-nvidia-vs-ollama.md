---
title: "Strategic Research: NVIDIA Build vs Ollama Cloud for Nemotron-3-Super"
tags: [research, strategic, nvidia, ollama, nemotron, api-comparison]
created: 2026-03-20
session: 23
source: gemini-mcp-github
status: raw
priority: urgent
---

# Strategic Research: NVIDIA Build vs Ollama Cloud

## EXECUTIVE SUMMARY
NVIDIA Build (Official) and Ollama Cloud are **separate platforms** providing access to the same **Nemotron-3-Super (120B MoE)** model. NVIDIA Build is the "source" platform offering per-token credits, while Ollama Cloud is a "partner platform" offering subscription-based GPU time. For FalakTech's current needs, **Ollama Cloud Free Tier** is better for rapid testing, while **NVIDIA Build** is better for production-grade REST API integration.

---

## 1. Identity & Relationship
- **NVIDIA Build (NIM):** The official NVIDIA inference platform. It hosts the "source" model and provides API keys for developers.
- **Ollama Cloud:** A new cloud service (launched March 2026) that uses NVIDIA Blackwell infrastructure to run large models that don't fit in local VRAM. It acts as a bridge for the Ollama CLI to access cloud power.
- **The Model:** Both use **Nemotron-3-Super (120B MoE / 12B Active)**. They are essentially the same "brain" hosted on different front-ends.

---

## 2. Platform Comparison Table

| Feature | NVIDIA Build (NIM) | Ollama Cloud | Winner |
|---------|-------------------|--------------|--------|
| **Cost** | **FREE Credits** (1,000 - 5,000) | **Subscription** (Free/Pro/Max) | **NVIDIA** (True Free) |
| **Pricing Model** | Per-token / Credit-based | GPU Time / Session-based | **Ollama** (Predictable) |
| **API Access** | REST API (OpenAI compatible) | Ollama CLI / Local Bridge | **NVIDIA** (Standard) |
| **Usage Limits** | Token-limited (by credits) | Session-limited (resets 5h) | **Ollama** (Renewable) |
| **Speed** | Ultra-fast (NIM optimized) | High (Cloud-bridged) | **NVIDIA** (Native) |
| **Integration** | `proxy_v3.py` (via cURL/Python) | `ollama run` (CLI native) | **Ollama** (Simplicity) |
| **Context Window** | 1 Million Tokens | 1 Million Tokens (or 256K) | **Tie** |

---

## 3. NVIDIA Build (The "Source") Details

### API Key Process (Exact Steps):
1. Go to [build.nvidia.com](https://build.nvidia.com/).
2. Click **Login** (Create account if new).
3. **Verify:** Email (required) and Phone (highly recommended for credits).
4. **Claim Credits:** You get **1,000 credits** instantly. Use a business email to claim up to **5,000**.
5. Select **Nemotron-3-Super (120B A12B)** from the catalog.
6. Click **"Get API Key"** or **"Generate Key"**.
7. **PENTING:** Salin key (hanya keluar sekali). Jika hilang, kena generate baru.
8. **CC Required?** No. Credits are granted without a credit card for the development tier.

---

## 4. Ollama Cloud (The "Bridge") Details
- **How it works:** Ollama handles the auth and connection to NVIDIA's Blackwell servers behind the scenes. No manual API keys for the CLI.
- **Free Tier:** "Light usage" sessions. If you hit the cap, you wait ~5 hours for reset.
- **Claude Code Integration:** Native via `ollama launch claude --model nemotron-3-super:cloud`.

---

## 5. Strategic Recommendation

### Recommendation: Use BOTH (Redundancy)
- **Primary (Session 24 Testing):** **Ollama Cloud**. It is easier to launch with Claude Code and provides a "renewable" free tier that resets every few hours.
- **Secondary (Production/Scale):** **NVIDIA Build**. Use the 1,000 free credits for specialized high-volume tasks where a stable REST API endpoint (`https://integrate.api.nvidia.com/v1`) is required for `proxy_v3.py`.

### Why this matters for ERA5:
We can use Ollama Cloud to analyze the entire 64% of existing code in one 1M-token turn for **FREE**, then use NVIDIA Build to generate the complex remaining logic with the "thinking" reasoning traces.

### Strategic Fit:
This accelerates the **Product Factory** by removing token-cost barriers for large model reasoning.

---

## 6. Next Steps for Session 24:
1. **Tuan:** Register at `build.nvidia.com` and save the key to `.env` (MASUKKAN DALAM `NVIDIA_API_KEY`).
2. **Reviewer:** Test `ollama run nemotron-3-super:cloud` to verify cloud connectivity.
3. **Builder:** Update `proxy_v3.py` to support NVIDIA Base URL: `https://integrate.api.nvidia.com/v1`.
