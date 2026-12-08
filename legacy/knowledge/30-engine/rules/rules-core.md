---
tags: [rules, core, development]
date: 2026-04-03
status: production
---

### Domain Rules: Core Development

Universal rules that ALWAYS apply regardless of the file being edited.

#### General Standards
- **#164: File Tree Abstraction.** Folder structure is NOT just storage. It IS the workflow. Non-negotiable.
- **#202: Metrics Sync.** When counting lessons programmatically, always find the HIGHEST "Lesson #N" number.
- **#203: Sourcemap Security.** ALWAYS include `*.map` in `.gitignore` and `.npmignore`.
- **#205: YOLO Risk Matrix.** Use risk classification (LOW/MEDIUM/HIGH) for tool actions.
- **#206: Portability.** ALWAYS use relative paths or Path.cwd() for script compatibility.
- **Kebab-case filenames.** Use `kebab-case.md` for all files in the vault.
- **UTF-8 without BOM.** Always save text files as UTF-8 without byte order mark.

#### Python Coding Style (PEP 8+)
- **Variable naming.** Consistent naming (e.g., don't mix `dataset` and `ds`). Use lowercase with underscores.
- **Constants.** Use constants from `src/utils/constants.py` instead of hardcoding values.
- **Type hints.** Provide type hints for all function signatures.
- **Docstrings.** Use Google-style docstrings for all functions and classes.
- **Logging.** Use the `logging` module, never `print()`.
- **Error Handling.** Use try/except blocks for robust error handling.
- **Security.** Never include API keys or credentials in the code.
- **Static Methods.** Mark methods as `@staticmethod` if they do not access `self`.

#### Geospatial Rules
- **#135: Enclave Sorting.** Federal territories (KL/PJY/LBN) are enclaves. Sort polygons by area ascending before checking.
