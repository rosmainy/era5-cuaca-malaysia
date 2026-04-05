---
title: WSL Performance Optimization
tags: [environment, performance, wsl]
status: production
created: 2026-04-03
---
# WSL Performance Optimization

## When to use
When configuring environments, installing new packages, or executing memory-heavy Python scripts inside the Windows Subsystem for Linux (WSL). 

## Pattern / Rules
1. **CPU-only Python Wheels:** Default `pip install torch` downloads ~1.1GB of CUDA packages that dramatically increase WSL I/O load leading to severe timeouts. 
   - **Always Use:** `--index-url https://download.pytorch.org/whl/cpu`
2. **Native Linux Filesystem:** Avoid reading/writing heavy binaries or models from Windows mounted drives (`/mnt/c/`).
   - Store caches locally: `export HF_HOME=/home/$USER/.cache/huggingface`
3. **Consistent Path APIs:** Use the `pathlib.Path` standard library exclusively to avoid platform-specific discrepancies (rather than `os.path`).

## Reference
- Lesson #191: Torch WSL installation — CPU-only mandatory.
- Lesson #194: WSL I/O Bottleneck and Hugging Face Cache timeouts.
- Lesson #206: Pathlib Enforcement cross-platform.
