import json
import pytest
from pathlib import Path
from unittest.mock import patch, mock_open, MagicMock
from scripts.distill_memory import distill_memory

def test_distill_memory_no_file(caplog):
    """Test when the input file does not exist."""
    input_path = Path("non_existent_file.json")
    with caplog.at_level("WARNING", logger="distill_memory"):
        with patch.object(Path, "exists", return_value=False):
            result = distill_memory(input_path=input_path)
    
    assert result is False
    assert f"Input file {input_path} does not exist" in caplog.text

def test_distill_memory_empty_traces(caplog):
    """Test when the trace file is an empty array."""
    input_path = Path("empty_trace.json")
    with caplog.at_level("INFO", logger="distill_memory"):
        with patch.object(Path, "exists", return_value=True):
            with patch("builtins.open", mock_open(read_data="[]")):
                result = distill_memory(input_path=input_path)
    
    assert result is True
    assert "No reasoning traces found to distill" in caplog.text

def test_distill_memory_success(tmp_path):
    """Test a successful distillation process."""
    # Setup paths using tmp_path
    input_file = tmp_path / "reasoning_trace.json"
    output_dir = tmp_path / "inbox"
    
    trace_data = [
        {
            "timestamp": "2026-04-04T18:00:00",
            "task": "Test Task",
            "trace": {
                "intent": "Processing test task",
                "links": ["file1.py", "file2.py"],
                "archive": "Technical logs here",
                "outcome": "Successfully processed task"
            }
        }
    ]
    
    # Create input file
    input_file.write_text(json.dumps(trace_data), encoding="utf-8")
    
    # Run distillation
    result = distill_memory(input_path=input_file, output_dir=output_dir)
    
    assert result is True
    
    # Check if Markdown file was created
    md_files = list(output_dir.glob("distilled_memory_*.md"))
    assert len(md_files) == 1
    
    md_content = md_files[0].read_text(encoding="utf-8")
    assert "type: distilled-memory" in md_content
    assert "**Atomic:** Processing test task" in md_content
    assert "**Associative:** file1.py, file2.py" in md_content
    assert "**Archive:** Technical logs here" in md_content
    assert "**Knowledge:** Successfully processed task" in md_content
    
    # Check if input file was reset
    reset_data = json.loads(input_file.read_text(encoding="utf-8"))
    assert reset_data == []

def test_distill_memory_json_error(caplog):
    """Test when the JSON file is corrupted."""
    input_path = Path("corrupted.json")
    with caplog.at_level("ERROR", logger="distill_memory"):
        with patch.object(Path, "exists", return_value=True):
            with patch("builtins.open", mock_open(read_data="invalid json")):
                result = distill_memory(input_path=input_path)
    
    assert result is False
    assert "Failed to decode JSON" in caplog.text

def test_distill_memory_exception(caplog):
    """Test handling of unexpected exceptions."""
    input_path = Path("error.json")
    with caplog.at_level("ERROR", logger="distill_memory"):
        with patch.object(Path, "exists", side_effect=Exception("Unexpected")):
            result = distill_memory(input_path=input_path)
    
    assert result is False
    assert "Disaster Failure" in caplog.text
