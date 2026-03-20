---
title: "Testing Patterns Research"
tags: [pattern, research, inbox]
created: 2026-03-20
session: 23
source: github-mcp-research
status: raw
---

# Testing Patterns

## Sources
- **pytest-dev/pytest**: Master-level fixture management, automatic cleanup, and `conftest.py` organization.
- **pypa/pip**: Functional CLI testing using `PipTestEnvironment`.

## Key Patterns

### 1. Global Fixtures in `conftest.py`
Define frequently used mocks, environments, and data paths in a central file.
```python
@pytest.fixture(autouse=True)
def mock_network(monkeypatch):
    """Prevent accidental network access in all tests."""
    monkeypatch.delattr("requests.sessions.Session.request")
```

### 2. Parametrized Functional Tests
Use `pytest.mark.parametrize` to run the same test logic against multiple inputs/scenarios.
```python
@pytest.mark.parametrize("command", ["install", "list", "check"])
def test_cli_help(script, command):
    result = script.run(command, "--help")
    assert "usage:" in result.stdout
```

### 3. Isolated File System (Pytester)
Create temporary projects/files for each test to ensure complete isolation.
- Use `tmp_path` fixture for per-test directories.
- Use `script` wrappers to run CLI commands in isolated environments.

## Applicability to FalakTech
- **ERA5**: Currently has 45 tests. Standardizing the `MapGenerator` mock as a session-scoped fixture in `conftest.py` would reduce test runtime.
- **Junie**: Can automate the creation of these stubs when adding new files (CLOSER role).
- **Future products**: Mandatory `conftest.py` for ALL products to avoid test drift.

## Links
- [[pattern-injection]]
- [[pipeline-v2-6]]
