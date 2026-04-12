#!/usr/bin/env python3
import hashlib
import sys
from pathlib import Path

def calculate_checksum(file_path):
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def main():
    files_to_check = [
        "scripts/agent_bridge.py",
        "agent_comms/bridge.md",
        "src/processing/radar_processor.py",
        "knowledge/30-engine/SOP-GIS.md",
        "knowledge/30-engine/SOP-ERA5.md",
        "tasks/lessons.md",
        "tests/test_radar_ascension.py"
    ]
    
    print("### [SESSION 66] HANDOVER CHECKSUM REPORT")
    print("| File Path | SHA-256 Checksum |")
    print("|-----------|------------------|")
    
    all_content = ""
    for file_name in files_to_check:
        p = Path(file_name)
        if p.exists():
            checksum = calculate_checksum(p)
            print(f"| {file_name} | `{checksum}` |")
            all_content += checksum
        else:
            print(f"| {file_name} | *NOT FOUND* |")
            
    # Session Token (Hash of all checksums)
    session_token = hashlib.sha256(all_content.encode()).hexdigest()
    print(f"\n**Session Integrity Token:** `{session_token}`")

if __name__ == "__main__":
    main()
