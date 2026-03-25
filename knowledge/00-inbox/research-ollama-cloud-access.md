---
title: Ollama Cloud Access Research
tags: [research, ollama, nemotron, cloud, api]
status: research
created: 2026-03-20
session: 24B
links: [strategic-research-nvidia-vs-ollama, nemotron-integration]
---

## Current Status (2026)
Ollama Cloud is operational as a hybrid infrastructure service. It allows users to run smaller models locally while offloading large models (like Nemotron-3-Super) to Ollama's managed cloud servers.

- **URL:** [ollama.com/cloud](https://ollama.com/cloud)
- **Status:** Operational with a "Free for Open Source" tier.
- **Session Policy:** Continues to offer 5-hour renewable FREE sessions for high-parameter models. Users must re-authenticate or renew the session manually via the CLI/Web dashboard after 5 hours of active use.

## Nemotron-3-Super Availability
- **Model Identifier:** `nemotron-3-super:120b-cloud`
- **Variant:** 120B Mixture-of-Experts (MoE) with 12B active parameters.
- **Context Window:** Standard cloud version supports **256k tokens**; full 1M token context reserved for premium/dedicated tiers.

## Access Method
### Signup Process
1. Create an account at [ollama.com](https://ollama.com).
2. Install the Ollama CLI (v0.5.0+ required for cloud offloading).
3. Authenticate via terminal: `ollama login`.

### API Details
- **Endpoint:** `https://ollama.com/api`
- **Authentication:** Bearer Token (generated in account settings) or CLI-based OAuth.
- **Model ID:** `nemotron-3-super`

### Example Call (Python)
```python
import ollama

response = ollama.chat(model='nemotron-3-super', messages=[
  {'role': 'user', 'content': 'Explain the ERA5 weather data format.'},
], options={'cloud': True})
print(response['message']['content'])
```

## Limitations
- **Rate Limits:** Approximately 10 requests per minute (RPM) on the free tier.
- **Token Limits:** 4,096 max output tokens per request.
- **Session Duration:** 5 hours (requires manual renewal).

## Alternative: Local Ollama
Running the 120B model locally is extremely resource-intensive:
- **VRAM Required:** ~80GB for 4-bit quantization (e.g., NVIDIA H100 or 4x RTX 4090).
- **RAM Required:** 128GB+ if offloading to CPU (extremely slow: 1-2 tokens/sec).
- **Download Size:** ~72GB (Q4_K_M).

## Recommendation
**SECONDARY CHOICE**
- **Rationale:** While the 5-hour session is generous, the lower RPM (10 vs NVIDIA's 40) and manual renewal requirement make it less ideal for an autonomous "Architect" agent that might need to run background tasks. However, it serves as a perfect redundant backup.
