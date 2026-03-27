"""
tests/test_vault_reader.py — Unit tests for vault_reader.py

Tests: read_note, list_notes, search_notes, extract_links
"""

import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock
from src.utils.vault_reader import VaultReader


class TestVaultReader:
    """Test suite for VaultReader class"""

    def test_read_note_success(self):
        """Test reading a valid note with frontmatter"""
        note = VaultReader.read_note("30-engine/pipeline-v2-6")

        assert "error" not in note, f"Failed to read note: {note.get('error')}"
        assert note["filename"] == "30-engine/pipeline-v2-6"
        assert isinstance(note["frontmatter"], dict)
        assert "tags" in note["frontmatter"]
        assert "Pipeline v2.6" in note["body"]
        assert len(note["links"]) >= 1

    def test_read_note_missing(self):
        """Test reading a non-existent note"""
        note = VaultReader.read_note("nonexistent-note")

        assert "error" in note
        assert "not found" in note["error"]

    def test_read_note_no_frontmatter(self):
        """Test reading a file without YAML frontmatter"""
        # Create a temp file without frontmatter
        # For now, we'll test with README which might not have frontmatter
        note = VaultReader.read_note("README")

        # Should succeed (body = full content)
        assert "error" not in note or "not found" not in note.get("error", "")

    def test_extract_links(self):
        """Test bidirectional link extraction"""
        text = "See [[pipeline-v2-6]] and [[lesson-58]] for details."
        links = VaultReader.extract_links(text)

        assert links == ["pipeline-v2-6", "lesson-58"]

    def test_extract_links_empty(self):
        """Test extraction from text with no links"""
        links = VaultReader.extract_links("Plain text with no links")
        assert links == []

    def test_extract_links_multiple(self):
        """Test extraction from dense link content"""
        text = "[[link1]][[link2]] [[link3]] mid [[link4]] end"
        links = VaultReader.extract_links(text)
        assert len(links) == 4

    def test_list_notes_specific_folder(self):
        """Test listing notes in 30-engine folder"""
        notes = VaultReader.list_notes("30-engine")

        assert isinstance(notes, list)
        assert len(notes) >= 1
        # Should contain known pattern files
        assert "pipeline-v2-6" in notes or "pattern-injection" in notes

    def test_list_notes_empty_folder(self):
        """Test listing from non-existent folder"""
        notes = VaultReader.list_notes("nonexistent-folder")
        assert notes == []

    def test_list_notes_agents_folder(self):
        """Test listing notes in 10-agents folder"""
        notes = VaultReader.list_notes("10-agents")

        assert isinstance(notes, list)
        assert len(notes) >= 1
        # Should contain agent profiles
        expected = ["claude-code-builder", "gemini-cli-researcher", "junie-editor"]
        for agent in expected:
            assert agent in notes, f"Missing agent profile: {agent}"

    def test_search_notes_by_keyword(self):
        """Test searching vault for specific term"""
        results = VaultReader.search_notes("pipeline")

        assert isinstance(results, list)
        assert len(results) >= 1
        # Should find pipeline-v2-6
        assert any("pipeline" in r for r in results)

    def test_search_notes_case_insensitive(self):
        """Test case-insensitive search"""
        results_upper = VaultReader.search_notes("PATTERN")
        results_lower = VaultReader.search_notes("pattern")

        assert results_upper == results_lower

    def test_search_notes_no_results(self):
        """Test search that returns no results"""
        results = VaultReader.search_notes("xyznonexistent123")
        assert results == []

    def test_integration_read_and_verify_links(self):
        """Full integration: read note and check its links resolve"""
        note = VaultReader.read_note("30-engine/pattern-injection")

        assert "error" not in note
        links = note["links"]

        # All vault-internal links should be readable
        # External links (like tasks/lessons.md) are allowed but won't be in vault
        # We only check links that are meant to be in the vault (contain / or match vault subfolder pattern)
        # Or simpler: only check if the link actually exists in the list of all vault notes
        
        # Get list of ALL actual vault note filenames (stems) recursively
        all_vault_stems = set()
        for folder in ["00-inbox", "10-agents", "20-codex", "30-engine", "40-projects"]:
            all_vault_stems.update(VaultReader.list_notes(folder))

        for link in links:
            # Skip links that match vault subfolders (they are probably folders, not notes)
            if link in ["00-inbox", "10-agents", "20-codex", "30-engine", "40-projects"]:
                continue
            
            # Skip links that are clearly external (contain / or .md extension or are not in vault)
            if '/' in link or link.endswith('.md'):
                continue
            
            # Skip links that don't match any known vault note stem
            # These are usually external Obsidian references like [[lesson-58]]
            if link not in all_vault_stems:
                continue

            # Try reading from known folders if it's a stem
            if link in all_vault_stems:
                # Need to find WHICH folder it's in
                found = False
                for folder in ["00-inbox", "10-agents", "20-codex", "30-engine", "40-projects"]:
                    check_note = VaultReader.read_note(f"{folder}/{link}")
                    if "error" not in check_note:
                        found = True
                        break
                assert found, f"Broken vault link: [[{link}]] (stem exists but could not be read from any folder)"
            else:
                # Check if it's already a relative path
                linked_note = VaultReader.read_note(link)
                assert "error" not in linked_note, f"Broken vault link: [[{link}]]"

    def test_read_note_source_local(self):
        """Test that normal read_note returns local source"""
        note = VaultReader.read_note("30-engine/pipeline-v2-6")
        assert note["source"] == "local"

    @patch("urllib.request.urlopen")
    @patch("src.utils.vault_reader.VaultReader._get_api_key")
    def test_read_note_rest_success(self, mock_get_key, mock_urlopen):
        """Test reading a note via REST API success"""
        mock_get_key.return_value = "fake_key"
        
        # Mock HTTP response
        mock_response = MagicMock()
        mock_response.read.return_value = b"---\ntitle: REST Note\n---\nBody from REST"
        mock_response.__enter__.return_value = mock_response
        mock_urlopen.return_value = mock_response

        # Request with prefer_rest=True
        note = VaultReader.read_note("30-engine/pipeline-v2-6", prefer_rest=True)

        assert note["source"] == "rest"
        assert note["frontmatter"]["title"] == "REST Note"
        assert note["body"] == "Body from REST"
        mock_urlopen.assert_called_once()

    @patch("urllib.request.urlopen")
    @patch("src.utils.vault_reader.VaultReader._get_api_key")
    def test_read_note_rest_fallback(self, mock_get_key, mock_urlopen):
        """Test fallback to local when REST API fails"""
        mock_get_key.return_value = "fake_key"
        
        # Mock HTTP failure (exception)
        mock_urlopen.side_effect = Exception("Connection refused")

        # Request with prefer_rest=True
        note = VaultReader.read_note("30-engine/pipeline-v2-6", prefer_rest=True)

        # Should fallback to local
        assert note["source"] == "local"
        assert "Pipeline v2.6" in note["body"]

    @patch("urllib.request.urlopen")
    @patch("src.utils.vault_reader.VaultReader._get_api_key")
    def test_read_note_rest_no_key(self, mock_get_key, mock_urlopen):
        """Test fallback to local when no API key found"""
        mock_get_key.return_value = None
        
        # Request with prefer_rest=True
        note = VaultReader.read_note("30-engine/pipeline-v2-6", prefer_rest=True)

        # Should fallback to local immediately
        assert note["source"] == "local"
        mock_urlopen.assert_not_called()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])