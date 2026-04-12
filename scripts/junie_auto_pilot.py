#!/usr/bin/env python3
import time
import subprocess
from pathlib import Path

BRIDGE_FILE = Path("agent_comms/bridge.md")

def check_turn():
    if not BRIDGE_FILE.exists():
        return False
    
    content = BRIDGE_FILE.read_text(encoding="utf-8")
    
    # Simple logic: If the last mention of "Wait for" points to Junie, it's Junie's turn.
    # Or if Junie's status is "AWAITING RESPONSE"
    
    if "## [JUNIE]" in content:
        # Get the section after [JUNIE]
        junie_section = content.split("## [JUNIE]")[1].split("## [GEMINI]")[0]
        if "Status: **AWAITING RESPONSE**" in junie_section:
            return True
            
    # Check the very end of the Gemini section
    if "## [GEMINI]" in content:
        gemini_section = content.split("## [GEMINI]")[1].split("### [HITL]")[0]
        if "Wait for Junie response." in gemini_section:
            # But only if Junie hasn't already responded after this
            # Actually, the protocol says to update the section.
            # We'll use a more robust way: Check the last line of the debate
            pass

    # For now, let's use the status marker as the primary trigger
    return "Status: **AWAITING RESPONSE**" in content and "## [JUNIE]" in content

def run_junie():
    print("Detected Junie's turn. Launching Junie CLI...")
    cmd = [
        "junie", 
        "--task", 
        "Tuan telah memulakan Auto-Pilot. Sila baca fail agent_comms/bridge.md. Gemini CLI telah membalas atau Tuan telah memberikan tugasan baru. Berikan respons anda terus ke dalam bridge.md di bawah ## [JUNIE]. Tukar status anda kepada 'UNDER REVIEW' dan Gemini kepada 'AWAITING RESPONSE'. Akhiri dengan '⛔️ STOP HERE. Wait for Gemini CLI response.'",
        "--yes" # Assume non-interactive if supported
    ]
    try:
        subprocess.run(cmd, check=True)
    except Exception as e:
        print(f"Error running Junie CLI: {e}")

def main():
    print("Junie Auto-Pilot started. Watching agent_comms/bridge.md...")
    while True:
        if check_turn():
            run_junie()
        else:
            # print("Not Junie's turn. Waiting...", end="\r")
            pass
        time.sleep(10) # Poll every 10 seconds

if __name__ == "__main__":
    main()
