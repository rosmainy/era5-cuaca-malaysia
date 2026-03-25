---
title: NVIDIA Build API Access Research
tags: [research, nvidia, nemotron, cloud, api, credits]
status: research
created: 2026-03-20
session: 24B
links: [strategic-research-nvidia-vs-ollama, nemotron-integration]
---

## Current Status (2026)
NVIDIA Build (formerly NVIDIA NIM/API Catalog) has transitioned from a fixed-credit system to a rate-limited free tier for developers and researchers.

- **URL:** [build.nvidia.com](https://build.nvidia.com/)
- **Status:** Operational and FREE for prototyping and non-commercial development.

## Nemotron Model Availability
- **Model Identifier:** `nvidia/nemotron-3-super-120b-a12b`
- **Variant:** 120B LatentMoE (Hybrid Mamba-2 + Transformer) with 12B active parameters.
- **Release Date:** March 11, 2026.

## Access Method
### Signup Process
1. Register at [build.nvidia.com](https://build.nvidia.com/) with an NVIDIA Developer account.
2. Generate an API Key from the dashboard.
3. No credit card required for the free development tier.

### API Details
- **Endpoint:** `https://integrate.api.nvidia.com/v1`
- **Authentication:** API Key (Header: `Authorization: Bearer $API_KEY`).
- **SDK:** `pip install nvidia-ai-endpoint` or use standard OpenAI-compatible libraries.

### Example Call (cURL)
```bash
curl https://integrate.api.nvidia.com/v1/chat/completions \
  -H "Authorization: Bearer $NVIDIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "nvidia/nemotron-3-super-120b-a12b",
    "messages": [{"role": "user", "content": "How do I optimize NetCDF processing?"}],
    "enable_thinking": true
  }'
```

## Credit System
- **Allocation:** Unlimited "tokens" for development.
- **Rate Limit:** **~40 Requests Per Minute (RPM)** per model.
- **Renewal:** Automatic. No manual credit top-up needed for the free tier.
- **Monitoring:** Real-time usage dashboard available at NVIDIA Build.

## Technical Specifications
- **Context Window:** Supports up to **1,000,000 tokens** (confirmed). However, the public API Catalog endpoint may default to 131k or 262k for stability.
- **Thinking Traces:** Supported via `enable_thinking: true`. This allows the agent to show its internal reasoning chain before providing the final answer.
- **Latency:** Extremely low (sub-second TTFT) due to the 12B active parameter MoE architecture.

## Recommendation
**PRIMARY CHOICE**
- **Rationale:** The high rate limit (40 RPM), stable OpenAI-compatible API, and native support for "Thinking" traces make this the superior choice for a Tier 2 Architect agent. The automatic renewal and lack of "session timeouts" provide the reliability needed for complex architectural mapping.
