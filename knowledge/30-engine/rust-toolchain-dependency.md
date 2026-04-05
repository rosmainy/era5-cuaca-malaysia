---
title: Rust Toolchain Dependency SOP
date: 2026-04-05
session: 62
tags: [rust, environment, wsl, toolchain]
lesson_ref: 208
---

### 1. Problem
Building Rust-based tools (e.g., Cersei / Abstract CLI) in WSL fails silently when the C linker (`cc`) is missing. Additionally, external crate paths from cloned repositories are often invalid.

### 2. Pre-Flight Checklist
Before running `cargo install` or `cargo build`:

```bash
# Step 1: Verify linker exists
cc --version
# If missing:
sudo apt install build-essential

# Step 2: Verify Rust toolchain
rustc --version
cargo --version
```

### 3. Dependency Resolution
When `Cargo.toml` contains path-based dependencies from an external repo:

```toml
# BAD — path won't exist locally
some-crate = { path = "../some-crate" }

# GOOD — use crates.io version
some-crate = "0.5"
```

**Rule:** Always check if a `crates.io` version exists before attempting path-based builds from cloned repositories.

### 4. Evidence
- Session 52: `cargo check` passed after `build-essential` installation
- Cersei binary compiled successfully on WSL Ubuntu
- Startup benchmark: ~20ms (10x-25x faster than Node.js agents)

### 5. References
- Lesson #208
- `tools/cersei/Cargo.toml`
