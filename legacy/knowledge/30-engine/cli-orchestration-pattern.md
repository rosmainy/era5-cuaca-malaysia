---
title: CLI Step-Orchestration Pattern
tags: [engine, cli, argparse, orchestration, ux]
status: active
created: 2026-03-28
source: pattern-mining-session-35
reference: app.py
links: [[error-handling-patterns]], [[logging-patterns]], [[pytest-parametrize-pattern]]
---

# CLI Step-Orchestration Pattern

## Context
Design CLI applications as orchestrated steps rather than monolithic scripts.

## Problem
Complex CLI scripts often:
- Mix argument parsing with business logic
- Have unclear failure points
- Difficult to test individual steps
- Poor error messages ("something went wrong")
- No progress indication

## Solution
**Step-Orchestration Pattern:**
```
CLI Entry Point (app.py)
↓
Argument Parsing (validate early)
↓
Step 1: Setup (create dirs, validate config)
↓
Step 2: Data Acquisition (download, load)
↓
Step 3: Processing (transform, validate)
↓
Step 4: Output (render, export)
↓
Cleanup (close connections, log summary)
```

Each step is:
- ✅ Isolated function
- ✅ Single responsibility
- ✅ Clear success/failure
- ✅ Testable independently

## Example (Before/After)

### Before (Monolithic):
```python
# app.py - BAD
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--date', required=True)
args = parser.parse_args()

# Everything in one function
data = download_era5(args.date)
processed = process_data(data)
map_obj = create_map(processed)
map_obj.save('output.html')
print("Done")
```

**Problems:**
- No error handling at step boundaries
- Can't test individual steps
- Unclear which step failed
- No progress indication

### After (Orchestrated):
```python
# app.py - GOOD (from ERA5 project)

def run_pipeline(args: argparse.Namespace) -> int:
    """Execute the complete ERA5 → processing → visualization pipeline."""
    logger = logging.getLogger(__name__)
    generated_files = []

    try:
        # 1. Setup logging
        setup_logging(verbose=args.verbose)
        logger.info("ERA5 Cuaca Malaysia Pipeline Started")

        # 2. Validate date
        try:
            target_date = datetime.strptime(args.date, "%Y-%m-%d").date()
        except ValueError:
            logger.error(f"Invalid date format: {args.date}. Use YYYY-MM-DD")
            return 1

        logger.info(f"Target date: {target_date}")

        # 3. Download ERA5 data
        logger.info("Step 1/5: Downloading ERA5 data...")
        downloader = ERA5Downloader(output_dir=Path("data/raw"))
        netcdf_path = downloader.download(target_date)
        logger.info(f"Downloaded: {netcdf_path}")

        # 4. Process radar data
        logger.info("Step 2/5: Processing radar data...")
        processor = RadarProcessor()
        state_data = processor.process(netcdf_path)
        logger.info(f"Processed data for {len(state_data)} states")

        # 5. Filter states if requested
        if args.states:
            filtered = {s: state_data[s] for s in args.states if s in state_data}
            state_data = filtered
            logger.info(f"Filtered to {len(state_data)} states")

        # 6. Generate output
        logger.info("Step 3/5: Loading GeoJSON boundaries...")
        geo_handler = GeoJSONHandler()

        logger.info("Step 4/5: Generating HTML map...")
        map_gen = MapGenerator(GEOJSON_PATH)
        folium_map = map_gen.create_precipitation_map(state_data)

        logger.info("Step 5/5: Generating PNG map...")
        exporter = StaticExporter(output_dir=args.output_dir)
        png_path = exporter.export_png(state_data=state_data, timestamp=datetime.now())

        # 7. Summary
        logger.info(f"Pipeline completed successfully")
        logger.info(f"Generated {len(generated_files)} file(s):")

        return 0

    except KeyboardInterrupt:
        logger.warning("Pipeline interrupted by user")
        return 130
    except Exception as e:
        logger.exception(f"Pipeline failed: {e}")
        return 1
```

## Key Principles

### 1. Early Validation
```python
def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    """Parse and validate ALL arguments before processing."""
    parser = argparse.ArgumentParser(
        description="ERA5 Cuaca Malaysia - Radar precipitation pipeline"
    )
    parser.add_argument(
        '--date',
        type=str,
        required=True,
        help='Date for data download in YYYY-MM-DD format'
    )
    parser.add_argument(
        '--format',
        choices=['html', 'png', 'both'],
        default='both',
        help='Output format: html, png, or both'
    )
    parser.add_argument(
        '--states',
        type=str,
        nargs='*',
        help='Filter specific states (default: all states)'
    )

    args = parser.parse_args(argv)

    # Validate date format immediately
    try:
        datetime.strptime(args.date, '%Y-%m-%d')
    except ValueError:
        parser.error(f"Invalid date format: {args.date}")

    return args
```

### 2. Progress Logging
```python
# Use logger.info() at step boundaries
logger.info("Step 1/5: Downloading data...")
logger.info("Step 2/5: Processing...")
# User sees: clear progress indication
```

### 3. Graceful Failures
```python
# Specific errors, actionable messages
except KeyboardInterrupt:
    logger.warning("Pipeline interrupted by user")
    return 130
except Exception as e:
    logger.exception(f"Pipeline failed: {e}")
    logger.error("Pipeline failed. Check logs for details.")
    return 1
```

### 4. Testability
```python
# Each step is pure function - easy to test
def test_download_step():
    result = download_era5_data(date)
    assert result.exists()

def test_process_step():
    result = process_radar(netcdf_path, states=['KL'])
    assert 'KL' in result
```

## Benefits

| Aspect | Monolithic | Orchestrated |
|--------|------------|--------------|
| Debugging | Print everywhere | Logger at boundaries |
| Testing | Mock entire script | Test each step |
| Error msgs | Generic | Specific + actionable |
| Progress | Silent or verbose | Clear step indication |
| Maintenance | Modify carefully | Swap/add steps easily |

## CLI UX Patterns

### Flag Design
```python
# ✅ GOOD: Clear, predictable flags
--date 2026-03-28        # Required, clear format
--format html            # Choices enforced
--states KL SGR          # Optional, multiple values
--output-dir ./maps      # Clear purpose
--verbose                # Boolean, no value needed

# ❌ BAD: Cryptic or ambiguous
-d 20260328              # Unclear format
-f 1                     # What does 1 mean?
-s "KL,SGR"              # Why comma-separated string?
```

### Help Text
```python
parser = argparse.ArgumentParser(
    description="Clear one-line summary",
    epilog="Examples section with REAL commands user can copy-paste"
)
# Users run --help frequently - make it useful!
```

## When to Use

**Use Step-Orchestration when:**
- CLI has 3+ distinct operations
- Any step can fail independently
- Users need progress indication
- Multiple output formats/modes
- Integration with other tools (scriptable)

**Don't use when:**
- Simple one-shot utility (<50 lines total)
- Interactive TUI (different pattern)
- Web service (use API framework)

## Integration with Testing

```python
# tests/test_app.py
def test_full_workflow(tmp_path):
    """Integration test - orchestrates all steps."""
    args = Namespace(
        date='2026-03-28',
        format='html',
        output_dir=tmp_path,
        states=['KL'],
        verbose=False
    )

    # Mock only external calls (download)
    with patch('app.ERA5Downloader') as mock_dl:
        mock_dl.return_value.download.return_value = Path('fixtures/sample.nc')

        result = run_pipeline(args)

        assert result == 0
        assert (tmp_path / 'map.html').exists()
```

## Related Patterns

- [[error-handling-patterns]] — How to handle step failures
- [[logging-patterns]] — Step boundary logging
- [[pytest-parametrize-pattern]] — Test multiple CLI flag combinations
- [[testing-patterns]] — General testing best practices

## Real-World Evidence

ERA5 app.py metrics:
- 6 orchestrated steps (logging, validation, download, process, render, summary)
- 45+ tests passing
- Clear error messages at each boundary
- Users report: "Easy to debug when fails"

## Anti-Patterns to Avoid

### ❌ Silent failures
```python
try:
    result = step()
except:
    pass  # User has no idea what happened
```

### ❌ Mixing concerns
```python
def download_and_process(date):
    data = download(date)  # Network I/O
    return process(data)   # Computation
    # Should be 2 separate steps!
```

### ❌ No progress indication
```python
# 5 minutes of silence, then output
# User thinks it's frozen
```

## Reference

- app.py — Full reference implementation (ERA5 project)
- Lesson #127 (Max 1 file per command)
- [Tavily 2026]: "argparse is a solid choice for complex CLIs... Orchestration decoupling allows easy testing."