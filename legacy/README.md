# Legacy tree (frozen)

This folder is the old project layout, kept for recovery and audit. It is **not**
imported by the active weather app. The active code is `src/cuaca/` and the
root shims `app.py`, `weather_now.py`, and `met_forecast.py`.

## What moved here

- `src/` — old `data_sources`, `processing`, `visualization`, `utils`, and the
  AI OS/agent layer (`agent_comms`, `knowledge`, `marketing`, scripts).
- `tests/` — old tests, including the OS-layer tests that were removed from the
  active suite.
- `docs/archive/` — older documentation.
- `data/` — old processed/raw data, including the Sentinel-1 TIFF and visual
  inbox.
- `root_files/` — the old root scripts and backups:
  `app_cli_old.py`, `weather_now_old.py`, `streamlit_app.py`,
  `env-backup-2026-03-28.zip`, `kairos.log`, and other snapshots.

## Why keep it

The restructure was done in one branch with a snapshot commit. Keeping the old
tree lets us:

- compare old and new behavior;
- recover a file that an import fix accidentally changed;
- verify that the new active package is self-contained;
- roll back if the migration is wrong.

## How to use it

Do not run it as the current app. If you need the old behavior, inspect it or
restore a specific file:

```powershell
git log --oneline -- legacy/src
git checkout <commit> -- legacy/src/path/to/file.py
```

To move a file back:

```powershell
git mv legacy/src/path/to/file.py src/path/to/file.py
```

Then run `python -m pytest tests -q` and fix any imports before using it.

## What is not here

The active `tests/` suite (95 tests) is separate. The legacy tests are not
included in that count. The old `data/raw` NetCDF files are still used by the
active ERA5 pipeline; only the legacy agent/OS directories and old source
modules were moved.

## When to delete

Delete this folder only after:

1. The active tree is committed and pushed to GitHub.
2. The three entry points and the full active suite pass.
3. You no longer need the old OS-agent layer or the old root scripts.