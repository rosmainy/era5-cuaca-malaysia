---
title: Pydantic Schema Validation Pattern
tags: [engine, validation, pydantic, data-quality]
status: active
created: 2026-03-28
source: pattern-mining-session-35
links: [[error-handling-patterns]], [[api-design-patterns]]
---

# Pydantic Schema Validation Pattern

## Context
Replace manual dict validation with Pydantic models for type-safe data processing.

## Problem
Current codebase uses manual validation in `src/processing/geojson_handler.py`:
- Dict key checking: `if 'field' not in data`
- Type casting: `float(value)` with try/except
- Error messages are generic
- No IDE autocomplete for data structures

## Solution
Use Pydantic `BaseModel` for declarative, type-safe data validation.

From Gemini's report:
> "Pydantic is the most widely used data validation library for Python... Master Pydantic to write cleaner, faster code."

## Example (Before/After)

### Before (Manual Validation)
```python
def process_weather_data(data: dict):
    if 'temperature' not in data:
        raise ValueError("Missing temperature")

    try:
        temp = float(data['temperature'])
    except ValueError:
        raise ValueError("Temperature must be numeric")

    if temp < -100 or temp > 100:
        raise ValueError("Temperature out of range")

    return temp
```

### After (Pydantic)
```python
from pydantic import BaseModel, Field, ValidationError

class WeatherData(BaseModel):
    temperature: float = Field(ge=-100, le=100)
    humidity: float = Field(ge=0, le=100)
    pressure: float = Field(gt=0)

    class Config:
        validate_assignment = True

# Usage
try:
    data = WeatherData(temperature=25.5, humidity=60, pressure=1013.25)
    print(data.temperature)  # IDE autocomplete works!
except ValidationError as e:
    print(e.json())  # Structured error messages
```

## Benefits

| Aspect | Manual | Pydantic |
|--------|--------|----------|
| Type safety | Runtime only | Static + runtime |
| Error messages | Generic | Detailed JSON |
| IDE support | No autocomplete | Full autocomplete |
| Validation logic | Scattered | Centralized in model |
| Code lines | ~20 per field | ~3 per field |

## When to Use

**Use Pydantic when:**
- Processing external data (API responses, config files)
- Data has complex validation rules (ranges, regex, dependencies)
- Multiple functions need same data structure
- Building APIs (FastAPI integration)

**Don't use when:**
- Simple internal data (use dataclasses)
- Performance critical tight loops (validation overhead)
- Legacy code with minimal validation needs

## Integration Points

### Config Files (config.py)
```python
from pydantic import BaseModel, Field, validator
from pathlib import Path

class ERA5Config(BaseModel):
    api_key: str = Field(min_length=32)
    bbox: dict[str, float]
    output_dir: Path

    @validator('bbox')
    def validate_bbox(cls, v):
        required = ['north', 'south', 'east', 'west']
        if not all(k in v for k in required):
            raise ValueError(f"bbox must have {required}")
        return v
```

### API Responses (era5_api.py)
```python
class ERA5Response(BaseModel):
    variables: list[str]
    time_range: tuple[datetime, datetime]
    file_path: Path

    class Config:
        arbitrary_types_allowed = True  # For Path type
```

### GeoJSON Validation (geojson_handler.py)
```python
from pydantic import BaseModel, validator
from typing import List

class StateGeometry(BaseModel):
    name: str
    coordinates: List[List[List[float]]]
    state_code: str = Field(min_length=2, max_length=3)

    @validator('coordinates')
    def validate_coordinates(cls, v):
        if not v or not v[0]:
            raise ValueError("Coordinates cannot be empty")
        return v
```

## Migration Strategy

1. **Identify** high-risk validation (user input, external APIs)
2. **Create** Pydantic models for those data structures
3. **Replace** manual checks with model instantiation
4. **Add** validators for complex business rules
5. **Update** tests to use Pydantic's ValidationError

## Related Patterns

- [[error-handling-patterns]] — How to handle ValidationError
- [[api-design-patterns]] — Pydantic + FastAPI integration

## References

- Pydantic docs: https://docs.pydantic.dev/latest/
- Lesson #89 (Pattern curation for API design)
- GitHub validation: `AI-Execute-Services` uses Pydantic for all input

## Performance Notes

- Validation adds ~5-10% overhead vs manual checks
- Use `model_validate()` for better performance on trusted data
- Consider caching models in tight loops
- Lesson: Add `pydantic` to requirements.txt when first used

## Industry Validation

- [Tavily 2026]: "Pydantic is the most widely used data validation library for Python... Master Pydantic to write cleaner, faster code."
- GitHub Examples: `AI-Execute-Services` (top repo) uses Pydantic for all input validation
- 2026 Status: CURRENT (Industry gold standard for type-safe validation)