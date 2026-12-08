---
tags: [sop, pattern, production, 30-engine]
created: 2026-03-28
status: active
lesson: [#125]
---

# Mock Isolation External-Only

## Context
When writing automated tests for systems that interact with external services (APIs, databases, networks) and local project files (GeoJSON, CSV, constants).

## Problem
Over-mocking (mocking internal project files or data) hides real integration issues and results in tests that pass but fail in production because the underlying data changed. Conversely, not mocking external services makes tests slow, flaky, and dependent on network availability.

## Solution
Apply the "Mock Isolation" rule: Mock ONLY external dependencies. Use REAL data for internal project files (like GeoJSON files in the project repository) to ensure that the code correctly handles the actual data it will encounter in production.

```python
import pytest
from unittest.mock import patch
from src.processing.map_generator import PointInState

def test_point_in_state_with_real_data():
    # External API: MOCK (to avoid network call)
    with patch("src.data_sources.era5_api.CDSClient") as mock_client:
        mock_client.return_value.retrieve.return_value = "mock_data"
        
        # Internal Data: REAL (GeoJSON file in the repo)
        finder = PointInState()
        # Test a coordinate in W.P. Kuala Lumpur
        state = finder.get_state(3.139, 101.686) 
        assert state == "W.P. Kuala Lumpur"

# The GeoJSON data is NOT mocked, only the API client.
```

## Benefits
- **High Fidelity**: Tests catch issues with real data structures and values.
- **Reliability**: Tests are not affected by external service downtime.
- **Maintainability**: No need to update complex mock objects when internal data files change.

## Anti-patterns
- **Mocking internal constants**: Creating fake constants in tests that differ from production constants.
- **Mocking GeoJSON files**: Copy-pasting a small fragment of GeoJSON into the test instead of reading the real file.

## References
- Lesson #125 (Mock isolation scope)
- [[knowledge/30-engine/testing-patterns.md]]
- [[tests/test_point_in_state.py]]
