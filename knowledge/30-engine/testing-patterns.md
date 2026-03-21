---
title: Testing Patterns
tags: [engine, patterns, testing, pytest, quality]
status: active
created: 2026-03-20
session: 24C
links: [pipeline-v2-6]
---

# Testing Patterns

## 1. Arrange-Act-Assert (AAA)
A standard structure for every unit test to ensure clarity.

```python
def test_download():
    # Arrange: Set up inputs and state
    downloader = ERA5Downloader(bbox=TEST_BBOX)
    
    # Act: Perform the action being tested
    result = downloader.download(date=TEST_DATE)
    
    # Assert: Verify the outcome
    assert result.exists()
```

## 2. Test Fixtures
**When:** Setup and teardown logic is required before and after tests.

```python
@pytest.fixture
def temp_file():
    # Setup
    f = create_temp()
    yield f  # Test runs here
    # Teardown
    f.cleanup()
```

## 3. Parametrize
**When:** The same test logic needs to be run against multiple input/output scenarios.

```python
@pytest.mark.parametrize("input_val, expected", [
    (1, 2), (2, 4), (3, 6)
])
def test_double(input_val, expected):
    assert double(input_val) == expected
```

## 4. Mock External Dependencies
**When:** You want to isolate the unit from network calls, databases, or third-party APIs.

```python
from unittest.mock import patch

@patch('requests.post')
def test_api(mock_post):
    # Mocking the status code to 200 (Success)
    mock_post.return_value.status_code = 200
    # Conduct test without real network calls
```

## 5. Test Coverage ≠ Quality
**Remember:** 100% code coverage can still harbor logical bugs. Focus on testing **behavior** and **edge cases**, not just executing every line of code.

**Reference:** [[pattern-testing-research]] (full research data)
