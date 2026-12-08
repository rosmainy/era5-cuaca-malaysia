import re
from pathlib import Path

class YOLORisk:
    """YOLO Risk Matrix using Regex (Lesson #205)"""
    
    # Risk levels defined by regex patterns
    RISK_PATTERNS = {
        "HIGH": [
            r"rm\s+-rf",          # Force recursive removal
            r"sudo\s+",            # Superuser execution
            r"chmod\s+777",        # World-writable permissions
            r"curl\s+.*\s*\|\s*bash", # Pipe curl to bash
            r"git\s+push\s+--force", # Force push
            r"docker\s+system\s+prune", # Prune docker
            r"mkfs",               # Make filesystem
            r"dd\s+if="            # Data duplicator (dangerous)
        ],
        "MEDIUM": [
            r"pip\s+install",      # New package installation
            r"npm\s+install",      # New npm package
            r"git\s+push",         # Regular push
            r"git\s+commit\s+-m",  # Committing changes
            r"docker\s+run",       # Running containers
            r"kill\s+-9",          # Force kill process
            r"python\s+scripts/pipeline_doctor.py" # Pipeline check
        ],
        "LOW": [
            r"ls\s+",              # List directory
            r"cat\s+",             # Read file
            r"pytest",             # Run tests
            r"ruff\s+check",       # Run linter
            r"grep\s+",            # Search content
            r"git\s+status",       # Check git status
            r"pwd"                 # Print working directory
        ]
    }

    @classmethod
    def classify(cls, command: str) -> str:
        """Classify a command into LOW, MEDIUM, or HIGH risk."""
        for level, patterns in cls.RISK_PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, command, re.IGNORECASE):
                    return level
        return "HIGH" # Default to HIGH for unknown commands (Lesson #205)

    @classmethod
    def check_file(cls, path: Path) -> str:
        """Check file content for dangerous patterns."""
        if not path.exists() or not path.is_file():
            return "LOW"
            
        try:
            content = path.read_text(errors='ignore')
            # Check for high-risk patterns in content
            for pattern in cls.RISK_PATTERNS["HIGH"]:
                if re.search(pattern, content, re.IGNORECASE):
                    return "HIGH"
            return "LOW"
        except Exception:
            return "MEDIUM" # Risk on error reading
