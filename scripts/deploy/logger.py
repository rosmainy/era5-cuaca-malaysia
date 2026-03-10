"""
Simple logging utility for forecast automation
"""

import json
from datetime import datetime
from pathlib import Path

LOG_DIR = Path(__file__).parent.parent.parent / "data" / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

def log_event(event_type, message, details=None):
    """
    Log forecast events to JSON file
    
    Args:
        event_type: 'INFO', 'SUCCESS', 'WARNING', 'ERROR'
        message: Short description
        details: Additional data (dict)
    """
    timestamp = datetime.now().isoformat()
    date_str = datetime.now().strftime("%Y%m%d")
    
    log_file = LOG_DIR / f"events_{date_str}.json"
    
    entry = {
        "timestamp": timestamp,
        "type": event_type,
        "message": message,
        "details": details or {}
    }
    
    # Append to JSON log
    logs = []
    if log_file.exists():
        with open(log_file, 'r') as f:
            try:
                logs = json.load(f)
            except:
                logs = []
    
    logs.append(entry)
    
    with open(log_file, 'w') as f:
        json.dump(logs, f, indent=2)
    
    # Also print to console
    emoji = {
        'INFO': 'ℹ️',
        'SUCCESS': '✅',
        'WARNING': '⚠️',
        'ERROR': '❌'
    }.get(event_type, '📝')
    
    print(f"{emoji} [{timestamp}] {message}")
    if details:
        print(f"   Details: {details}")


if __name__ == "__main__":
    # Test logging
    log_event("INFO", "Logging system initialized")
    log_event("SUCCESS", "Test log entry created")
    print(f"\n✅ Log file: {LOG_DIR / f'events_{datetime.now().strftime('%Y%m%d')}.json'}")