---
name: falaktech-testing
description: Behavioral testing, mocks, and edge case strategies using pytest for quality assurance.
---
# SKILL: FalakTech Testing
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Behavioral testing, mocks, and edge cases.

## 1. Goal
Ensure logical correctness and prevent regressions through automated testing.

## 2. Patterns
- **Arrange-Act-Assert (AAA):** Consistent test structure.
- **Fixtures:** Modularize setup and teardown logic.
- **Parametrize:** Test multiple scenarios with single logic.
- **Mocking:** Isolate units by mocking external APIs, networks, or file systems.
- **Behavioral Focus:** Prioritize testing outcomes over individual lines of code.

## 3. Best Practices
```python
@pytest.mark.parametrize("state, expected_count", [
    ("Selangor", 5), ("W.P. Kuala Lumpur", 1)
])
def test_state_points(state, expected_count):
    # Arrange
    loader = GeoJSONLoader()
    # Act
    points = loader.get_points(state)
    # Assert
    assert len(points) == expected_count
```

## 4. Links
- [[testing-patterns]]
