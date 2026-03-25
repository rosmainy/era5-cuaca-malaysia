"""
tests/test_pattern_aware_builder.py — Unit tests for pattern_aware_builder.py

Test coverage: initialization, pattern loading, search, dependencies, apply_pattern
"""

import pytest
from pathlib import Path
from src.utils.pattern_aware_builder import PatternAwareBuilder


class TestPatternAwareBuilder:
    """Test suite for PatternAwareBuilder"""

    def test_init_loads_patterns(self):
        """Test that initialization loads patterns from vault"""
        builder = PatternAwareBuilder()

        assert isinstance(builder.patterns, dict)
        assert len(builder.patterns) >= 1
        # Should have pipeline-v2-6
        assert "pipeline-v2-6" in builder.patterns

    def test_get_pattern_success(self):
        """Test retrieving an existing pattern"""
        builder = PatternAwareBuilder()
        pattern = builder.get_pattern("pipeline-v2-6")

        assert isinstance(pattern, dict)
        assert "error" not in pattern
        assert "body" in pattern
        assert "frontmatter" in pattern
        assert "links" in pattern

    def test_get_pattern_missing(self):
        """Test retrieving a non-existent pattern returns empty dict"""
        builder = PatternAwareBuilder()
        pattern = builder.get_pattern("nonexistent-pattern")

        assert pattern == {}

    def test_list_available_patterns(self):
        """Test listing all available patterns"""
        builder = PatternAwareBuilder()
        patterns = builder.list_available_patterns()

        assert isinstance(patterns, list)
        assert len(patterns) >= 1
        assert all(isinstance(p, str) for p in patterns)
        # Should be sorted
        assert patterns == sorted(patterns)

    def test_list_patterns_matches_loaded(self):
        """Test that list matches internal patterns dict"""
        builder = PatternAwareBuilder()
        listed = set(builder.list_available_patterns())
        loaded = set(builder.patterns.keys())

        assert listed == loaded

    def test_search_patterns_by_keyword(self):
        """Test searching patterns with keyword"""
        builder = PatternAwareBuilder()
        results = builder.search_patterns("pipeline")

        assert isinstance(results, list)
        assert "pipeline-v2-6" in results

    def test_search_patterns_case_insensitive(self):
        """Test case-insensitive search"""
        builder = PatternAwareBuilder()
        upper = builder.search_patterns("PIPELINE")
        lower = builder.search_patterns("pipeline")

        assert upper == lower

    def test_search_patterns_no_results(self):
        """Test search with no matching results"""
        builder = PatternAwareBuilder()
        results = builder.search_patterns("xyznonexistentpattern123")

        assert results == []

    def test_get_pattern_dependencies(self):
        """Test extracting linked patterns from a pattern"""
        builder = PatternAwareBuilder()
        deps = builder.get_pattern_dependencies("pipeline-v2-6")

        assert isinstance(deps, list)
        # pipeline-v2-6 should link to agent profiles and lesson-51
        expected = ["claude-code-builder", "gemini-cli-researcher", "junie-editor", "lesson-51"]
        for link in expected:
            if link in builder.patterns:
                assert link in deps, f"Expected dependency {link} not found"

    def test_get_pattern_dependencies_filters_external(self):
        """Test that dependencies filter out external links (not in patterns)"""
        builder = PatternAwareBuilder()
        deps = builder.get_pattern_dependencies("pattern-injection")

        # pattern-injection links to lesson-58 which is NOT in vault (it's in tasks/lessons.md)
        # So lesson-58 should NOT appear in dependencies
        assert "lesson-58" not in deps

    def test_get_pattern_dependencies_missing_pattern(self):
        """Test dependencies for non-existent pattern returns empty"""
        builder = PatternAwareBuilder()
        deps = builder.get_pattern_dependencies("nonexistent")

        assert deps == []

    def test_apply_pattern_success(self):
        """Test applying a pattern generates code with headers"""
        builder = PatternAwareBuilder()

        context = {
            "target_file": "src/example.py",
            "function_name": "example_function",
            "purpose": "Demonstrate pattern application",
            "requirements": ["Handle errors", "Add logging"]
        }

        code = builder.apply_pattern("pipeline-v2-6", context)

        assert isinstance(code, str)
        assert len(code) > 0
        # Should reference pattern in header
        assert "[[pipeline-v2-6]]" in code
        assert "Generated using pattern" in code
        assert context["function_name"] in code
        assert "TODO: Implement" in code or "TODO: Fill" in code

    def test_apply_pattern_missing_required_keys(self):
        """Test apply_pattern raises error if context missing required keys"""
        builder = PatternAwareBuilder()

        # Missing target_file
        with pytest.raises(ValueError, match="Missing required context keys"):
            builder.apply_pattern("pipeline-v2-6", {
                "function_name": "test_func",
                "purpose": "test"
            })

        # Missing function_name
        with pytest.raises(ValueError, match="Missing required context keys"):
            builder.apply_pattern("pipeline-v2-6", {
                "target_file": "test.py",
                "purpose": "test"
            })

        # Missing purpose
        with pytest.raises(ValueError, match="Missing required context keys"):
            builder.apply_pattern("pipeline-v2-6", {
                "target_file": "test.py",
                "function_name": "test_func"
            })

    def test_apply_pattern_missing_pattern(self):
        """Test apply_pattern raises error for non-existent pattern"""
        builder = PatternAwareBuilder()

        context = {
            "target_file": "test.py",
            "function_name": "test_func",
            "purpose": "test"
        }

        with pytest.raises(ValueError, match="Pattern 'nonexistent' not found"):
            builder.apply_pattern("nonexistent", context)

    def test_apply_pattern_includes_dependencies(self):
        """Test that generated code includes linked pattern references"""
        builder = PatternAwareBuilder()

        context = {
            "target_file": "test.py",
            "function_name": "test_func",
            "purpose": "test"
        }

        # Use pattern-injection which has links in its body
        code = builder.apply_pattern("pattern-injection", context)

        # Should mention related patterns
        assert "Related patterns:" in code or "pattern body preview" in code.lower()

    def test_apply_pattern_includes_version(self):
        """Test that generated code includes pattern version"""
        builder = PatternAwareBuilder()

        context = {
            "target_file": "test.py",
            "function_name": "test_func",
            "purpose": "test"
        }

        code = builder.apply_pattern("pipeline-v2-6", context)

        # Should include version from frontmatter
        assert "v2.6" in code

    def test_pattern_structure(self):
        """Test that loaded patterns have required keys"""
        builder = PatternAwareBuilder()

        for name, pattern in builder.patterns.items():
            assert "filename" in pattern
            assert "body" in pattern
            assert "frontmatter" in pattern
            assert "links" in pattern
            assert pattern["filename"] == name

    def test_vault_integration(self):
        """Integration test: verify all vault patterns are readable"""
        builder = PatternAwareBuilder()

        for name in builder.list_available_patterns():
            note = builder.reader.read_note(f"30-engine/{name}")
            assert "error" not in note, f"Pattern {name} unreadable: {note.get('error')}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])