---
tags: [rules, data, ingestion]
date: 2026-04-03
status: production
---

### Domain Rules: Data Ingestion

Rules for editing files in `src/data_sources/`.

#### API Integration
- **proxy_v3.py.** This is an AI API proxy (e.g., StepFun, OpenRouter), NOT a climate data proxy.
- **ERA5 API.** Use `urllib3.Retry` pattern for robust API requests.
- **Credentials.** CDS API credentials should be loaded from `.cdsapirc` or environment variables.

#### Filesystem Operations
- **Idempotency.** Use `pathlib.Path.mkdir(parents=True, exist_ok=True)` for directory setup.
- **File Validation.** Always verify the file's purpose before referencing it in scripts.

#### External Services
- **Environment.** Set `HF_HOME` before importing `sentence-transformers` for ML data storage.
- **Dependency Isolation.** Check for environment-specific packages (e.g., PyYAML) after setup.
