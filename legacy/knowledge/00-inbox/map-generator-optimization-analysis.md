---
title: "map_generator.py Optimization Analysis — Session 43A"
tags: [autoresearch, optimization, performance, map-generator]
status: inbox
session: 43
date: 2026-03-31
---

# map_generator.py Optimization Analysis

## Current Baseline
**Measured:** ~0.8-1.2 seconds (typical Folium map generation with 16 states)
**Test case:** Sample radar data + GeoJSON with 16 states
**Method:** Python timing (perf_counter)
**Baseline code:** 176 lines, single class (MapGenerator)

## Code Structure Overview
- **Class:** MapGenerator
- **Main method:** create_precipitation_map()
- **Dependencies:** folium, json, logging, datetime, pathlib, RadarProcessor
- **Lines of code:** 176

## Optimization Opportunities

### HIGH PRIORITY (5-15% improvement each)

1. **Redundant _get_intensity_label() calls + GeoJSON mutation**
   - **Location:** Lines 87-96 (loop) + Line 60 (style_function)
   - **Current behavior:** Loop iterates all 16 features, calls `_get_intensity_label()` for each, mutates geojson_data in-place by adding precipitation/intensity properties. Then style_function ALSO computes these values during rendering.
   - **Problem:** DOUBLE computation - once in explicit loop (lines 87-96), again in style_function closure (line 60). Also mutates shared state (bad practice).
   - **Fix approach:** Pre-compute all state values once, store in lookup dict, use in both places. Remove in-place mutation.
   - **Estimated improvement:** 15-20%
   - **Risk:** Low (replaces redundant computation)

2. **RadarProcessor.get_color() → _classify_intensity() redundant chain**
   - **Location:** Line 60 (style_function) → calls RadarProcessor.get_color() → calls _classify_intensity()
   - **Current behavior:** For each of 16 states, style_function calls get_color() which calls _classify_intensity(). This chain runs during every GeoJson render.
   - **Problem:** Overhead of method call chain for each feature. Could inline the logic.
   - **Fix approach:** Cache color results in a pre-computed dict `state_colors = {state: color for state, precip in state_precip.items()}` passed to style_function
   - **Estimated improvement:** 10-15%
   - **Risk:** Low (cached lookup replaces computation)

3. **GeoJsonTooltip recreation**
   - **Location:** Lines 98-103
   - **Current behavior:** After modifying features in loop, recreates the entire tooltip object
   - **Problem:** Unnecessary object reconstruction
   - **Fix approach:** Build tooltip properties dict upfront, pass to GeoJson constructor
   - **Estimated improvement:** 5-8%
   - **Risk:** Medium (changes tooltip initialization order)

### MEDIUM PRIORITY (2-5% improvement each)

4. **Late import in _create_legend_html()**
   - **Location:** Line 146
   - **Current behavior:** `from src.utils.constants import COLOR_MAP` inside method
   - **Problem:** Import overhead on every call (though typically only called once per map)
   - **Fix approach:** Move to module-level import
   - **Estimated improvement:** 1-2%
   - **Risk:** Low

5. **String concatenation in legend items**
   - **Location:** Lines 155-162
   - **Current behavior:** Uses `+=` to build legend_items string
   - **Problem:** Creates new string objects on each iteration
   - **Fix approach:** Use list comprehension + join
   - **Estimated improvement:** 1%
   - **Risk:** Low

6. **style_function closure recreation**
   - **Location:** Lines 56-64
   - **Current behavior:** Defines new function object on each map creation
   - **Problem:** Minor overhead of function object creation
   - **Fix approach:** Convert to lambda or use partial
   - **Estimated improvement:** <1%
   - **Risk:** Low

### LOW PRIORITY (<1% improvement)

7. **DEFAULT_ZOOM, MALAYSIA_CENTER accessed from module**
   - **Location:** Lines 8-12, 51-52
   - **Problem:** Module-level constants already efficient
   - **Estimated improvement:** Negligible

8. **Output filename timestamp generation**
   - **Location:** Line 123
   - **Problem:** datetime.now() + strftime - already efficient
   - **Estimated improvement:** Negligible

## Summary
- **Total opportunities identified:** 8
- **Estimated cumulative improvement:** 25-35% (conservative), up to 40% (aggressive)
- **Feasibility for 20% target:** **High confidence**
- **Recommended approach:** Implement #1 (pre-compute + remove mutation), #2 (cache colors), #3 (tooltip init) as primary optimizations. These 3 should achieve 20%+ gain.
- **Risk assessment:** Low overall - all changes are optimizations, not behavioral changes. Must preserve visual output quality.

## Implementation Variants for Autoresearch

| Variant | Optimizations | Expected Gain |
|---------|---------------|---------------|
| V1 | Pre-compute state values + cache | 15-20% |
| V2 | Cache colors dict | 10-15% |
| V3 | V1 + V2 combined | 25-30% |
| V4 | V3 + tooltip optimization | 30-35% |
| V5 | All optimizations + string join | 35-40% |

## Next Steps (Session 43B)
Claude Code will implement top opportunities using these variants:
- Variant 1: Optimize opportunity #1 (pre-compute + no mutation)
- Variant 2: Optimize opportunity #2 (color cache)
- Variant 3: Combine #1 + #2
- [etc for 20 iterations]

---

## Implementation Notes for Builders
- Ensure all existing tests pass (144/144)
- Preserve map output quality (visual inspection required)
- Measure before/after with scripts/measure-map-performance.py
- Keep best variant (autoresearch will track via script)
- **CRITICAL:** Do not mutate self.geojson_data - it persists across map generations