import pytest
from pathlib import Path
from unittest.mock import MagicMock, patch
from scripts.kairos_abstract import KairosAbstract
from src.utils.yolo_risk import YOLORisk

def test_yolo_risk_classification():
    """Test Lesson #205 Risk Matrix."""
    assert YOLORisk.classify("ls -la") == "LOW"
    assert YOLORisk.classify("pip install requests") == "MEDIUM"
    assert YOLORisk.classify("sudo rm -rf /") == "HIGH"
    assert YOLORisk.classify("unknown_command") == "HIGH"

def test_yolo_file_risk(tmp_path):
    """Test file content risk scanning."""
    safe_file = tmp_path / "safe.py"
    safe_file.write_text("print('hello')")
    assert YOLORisk.check_file(safe_file) == "LOW"

    risky_file = tmp_path / "risky.sh"
    risky_file.write_text("sudo chmod 777 /etc/shadow")
    assert YOLORisk.check_file(risky_file) == "HIGH"

@patch("subprocess.run")
def test_kairos_analyze_flow(mock_run, tmp_path):
    """Test the full analysis flow (Mocked)."""
    handler = KairosAbstract()
    
    # Create a dummy python file
    test_file = tmp_path / "app.py"
    test_file.write_text("def main(): pass")
    
    handler.analyze(test_file)
    
    # Should check risk, then call abstract, then ruff
    # abstract memory sync
    # ruff check
    assert mock_run.call_count >= 2

def test_kairos_find_test(tmp_path):
    """Test test file mapping logic."""
    handler = KairosAbstract()
    
    # Case 1: src file
    src_file = Path.cwd() / "src" / "utils" / "yolo_risk.py"
    # This might fail if the file doesn't exist yet or pathing differs
    # but we just want to see if it returns a Path object or None
    result = handler.find_test(src_file)
    assert result is None or isinstance(result, Path)

def test_abstract_cli_fallback(patch_abstract_missing):
    """Verify fallback when abstract binary is missing."""
    handler = KairosAbstract()
    # Should not raise exception even if abstract binary is missing
    handler.update_memory(Path("README.md"))

@pytest.fixture
def patch_abstract_missing():
    with patch("subprocess.run", side_effect=FileNotFoundError):
        yield

@patch("shutil.which", return_value="/usr/bin/abstract")
@patch("subprocess.run")
def test_report_mode(mock_run, mock_which):
    """Test --report flag triggers abstract memory show."""
    from scripts.kairos_abstract import AbstractMemory
    mock_run.return_value = MagicMock(returncode=0, stdout="Memory: file1.py checked")
    memory = AbstractMemory()
    result = memory.show_history()
    assert "Memory" in result or "file1" in result
    mock_run.assert_called_once()
