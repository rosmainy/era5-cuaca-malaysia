---
title: torch WSL CPU Installation Fix
date: 2026-04-01
session: 45A
tags: [wsl, torch, installation, fix]
status: active-issue
---

# torch WSL Installation — CPU-Only Fix

## Problem
Default pip install torch downloads CUDA packages:
- nvidia_cudnn_cu13: 366MB
- nvidia_nccl_cu13: 196MB  
- torch itself: 530MB
- Total: ~1.1GB

WSL pip timeout = 300 seconds
At 1-2.5 MB/s → times out before completion

## Root Cause
pip resolves torch with CUDA support by default
WSL2 does not need CUDA (no GPU passthrough in dev)

## Solution
Use PyTorch CPU-only wheel index:

python -m pip install torch \
  --index-url https://download.pytorch.org/whl/cpu \
  --no-cache-dir

CPU torch size: ~180MB
Completes in ~2-3 minutes (within timeout)
No CUDA packages downloaded

## What Was Installed Successfully
- faiss-cpu==1.9.0 ✅
- sentence-transformers==5.2.0 --no-deps ✅
- torch (CPU): IN PROGRESS

## References
- Session 45A FAISS RAG
- Lesson #191
- [[faiss-rag-pattern]] (pending)

## Golden Rule
> "CUDA packages = WSL enemy 🔥"
> "CPU-only = WSL friend ✅"

Apply to ANY large ML package in WSL:
- torch ✅
- torchvision ✅  
- torchaudio ✅
Always check: does this package have +cpu variant?
