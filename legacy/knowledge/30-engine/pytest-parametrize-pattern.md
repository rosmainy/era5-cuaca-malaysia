---
title: Pytest Parametrize Pattern
tags: [engine, testing, pytest, parametrize]
status: active
created: 2026-03-28
source: pattern-mining-session-35
links: [[testing-patterns]], [[mock-isolation-pattern]]
---

# Pytest Parametrize Pattern

## Context
Reduce test duplication by using `pytest.mark.parametrize` for data-driven tests.

## Problem
Current codebase has 144+ tests, many using manual loops or duplicated test functions. This makes:
- Debugging harder (single failure in large test function)
- Adding new cases tedious (copy-paste pattern)
- Test output harder to read

## Solution
Replace manual iteration loops within test functions with the `@pytest.mark.parametrize` decorator to isolate failures and improve report readability.

## Example (Before/After)

### Before (Manual Loop)
```python
def test_state_mapping():
    states = [
        ("KL", "W.P. Kuala Lumpur"),
        ("SGR", "Selangor"),
        ("PHG", "Pahang"),
    ]
    for code, expected in states:
        result = processor.get_state(code)
        assert result == expected, f"Failed for {code}"
```

### After (Parametrize)
```python
@pytest.mark.parametrize("code,expected", [
    ("KL", "W.P. Kuala Lumpur"),
    ("SGR", "Selangor"),
    ("PHG", "Pahang"),
])
def test_state_mapping(code, expected):
    assert processor.get_state(code) == expected
```

## Benefits

| Benefit | Impact |
|---------|--------|
| Reduces test LOC | ~40% fewer lines |
| Isolated failures | One failure doesn't cascade |
| Easier to add cases | Just add tuple to list |
| Better failure messages | Shows exact input that failed |
| Clearer test output | Each param is separate test entry |

## When to Use

- Testing same logic with multiple inputs
- Data validation tests (boundary checks)
- Edge case coverage
- API response format variations
- Coordinate transformation tests

## When NOT to Use

- Tests with completely different logic per case (use separate tests)
- Tests that depend on execution order (parametrize runs in unknown order)
- Complex setup per case (use fixtures instead)

## Real-World Example from Project

From `tests/test_era5_api.py`:
```python
# BEFORE: Manual loop
def test_download_range():
    dates = ["20260101", "20260102", "20260103"]
    for date in dates:
        result = downloader.download(date)
        assert result is not None

# AFTER: Parametrize
@pytest.mark.parametrize("date", ["20260101", "20260102", "20260103"])
def test_download_range(date):
    result = downloader.download(date)
    assert result is not None
```

## Related Patterns

- [[mock-isolation-pattern]] — Use with parametrize for external API calls
- [[testing-patterns]] — General testing best practices

## References

- Pytest docs: https://docs.pytest.org/en/stable/parametrize.html
- Lesson #16 (manual loop parameterization identified as target)
- Lesson #125 (mock isolation best practices)

## ROI Estimate

- **Time Savings:** 10 min per test file (debugging isolated failures)
- **Maintenance:** ~40% less LOC to maintain
- **Reliability:** Better failure isolation