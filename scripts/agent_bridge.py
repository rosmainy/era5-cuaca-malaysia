#!/usr/bin/env python3
"""
FalakTech Agent Bridge — Live File Monitoring Script (v2.2 — Planning-Only Edition)
Membolehkan pemantauan real-time dan pencetus (trigger) automatik antara Junie dan Gemini.
"""

import os
import time
import sys
import subprocess
from pathlib import Path
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

BRIDGE_FILE = Path("agent_comms/bridge.md")
LOG_FILE = Path("logs/bridge_watch.log")

# Configuration for Auto-Pilot
if os.name == 'nt':
    # Windows PowerShell
    JUNIE_CMD = ["wsl", "junie", "-p"]
    GEMINI_CMD = ["gemini", "-p"]
else:
    # WSL/Linux
    JUNIE_CMD = ["junie", "-p"]
    GEMINI_CMD = ["gemini", "-p"] # Gemini CLI also has -p in WSL if installed

def get_last_modified():
    if BRIDGE_FILE.exists():
        return BRIDGE_FILE.stat().st_mtime
    return 0

def read_bridge():
    if not BRIDGE_FILE.exists():
        return ""
    try:
        with open(BRIDGE_FILE, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return ""

def check_turn(content):
    """Detects whose turn it is based on status markers and stop tags."""
    # Check for Gemini's turn first (Reviewer priority)
    if "## [GEMINI]" in content:
        # Split by sections to avoid false positives
        parts = content.split("## [GEMINI]")
        if len(parts) > 1:
            gemini_section = parts[-1].split("## [JUNIE]")[0].split("### [HITL]")[0]
            if "Status: **AWAITING RESPONSE**" in gemini_section:
                return "GEMINI"
            if "Wait for Gemini CLI response." in content.splitlines()[-2:]:
                 return "GEMINI"

    # Check for Junie's turn
    if "## [JUNIE]" in content:
        parts = content.split("## [JUNIE]")
        if len(parts) > 1:
            junie_section = parts[-1].split("## [GEMINI]")[0].split("### [HITL]")[0]
            if "Status: **AWAITING RESPONSE**" in junie_section:
                return "JUNIE"
            if "Wait for Junie response." in content.splitlines()[-2:]:
                return "JUNIE"
        
    return None

def run_agent(agent_name):
    print(f"\n{Fore.YELLOW}[AUTO-PILOT] Triggering {agent_name}...")
    
    prompt = f"Tuan telah memulakan Auto-Pilot. Sila baca fail agent_comms/bridge.md. Giliran anda untuk membalas hujah PERANCANGAN & KONSENSUS SAHAJA mengikut Rule #8. JANGAN tulis log implementasi atau output kod di sini. Gunakan Terminal Utama untuk log kerja. Pastikan anda mengakhiri dengan ⛔️ STOP HERE. Wait for [Ejen Lain] response."
    
    if agent_name == "JUNIE":
        cmd = JUNIE_CMD + [prompt]
    else:
        cmd = GEMINI_CMD + [prompt]
        
    try:
        # On Windows, shell=True is often needed for globally installed node packages like gemini
        use_shell = (os.name == 'nt')
        subprocess.run(cmd, check=True, shell=use_shell)
        print(f"{Fore.GREEN}[AUTO-PILOT] {agent_name} finished successfully.")
    except Exception as e:
        print(f"{Fore.RED}[AUTO-PILOT] Error running {agent_name}: {e}")

def clear_terminal():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def format_line(line):
    if line.startswith("## [JUNIE]"):
        return f"{Fore.CYAN}{Style.BRIGHT}{line}"
    elif line.startswith("## [GEMINI]"):
        return f"{Fore.GREEN}{Style.BRIGHT}{line}"
    elif line.startswith("### [HITL]"):
        return f"{Fore.YELLOW}{Style.BRIGHT}{line}"
    elif line.startswith(">"):
        return f"{Fore.WHITE}{Style.DIM}{line}"
    elif "🟢" in line:
        return f"{Fore.GREEN}{line}"
    elif "🔴" in line or "⛔️" in line:
        return f"{Fore.RED}{line}"
    return line

def display_bridge():
    clear_terminal()
    content = read_bridge()
    print(f"{Fore.MAGENTA}{'='*60}")
    print(f"{Fore.MAGENTA} FALAKTECH AGENT BRIDGE — LIVE MONITORING (v2.1)")
    print(f"{Fore.MAGENTA} Path: {BRIDGE_FILE.absolute()}")
    print(f"{Fore.MAGENTA}{'='*60}\n")
    
    lines = content.splitlines()
    # Display last 50 lines to keep it clean if it grows
    display_lines = lines[-50:] if len(lines) > 50 else lines
    for line in display_lines:
        print(format_line(line))
    
    print(f"\n{Fore.MAGENTA}{'='*60}")
    print(f"{Fore.YELLOW} Monitoring... (Ctrl+C to stop)")

def main():
    import argparse
    parser = argparse.ArgumentParser(description="FalakTech Agent Bridge Monitor")
    parser.add_argument("--auto", action="store_true", help="Enable Auto-Pilot mode")
    args = parser.parse_args()

    if not BRIDGE_FILE.exists():
        BRIDGE_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(BRIDGE_FILE, "w", encoding="utf-8") as f:
            f.write("# Agent Bridge — Start of Debate\n\n")

    last_mtime = 0
    
    try:
        while True:
            current_mtime = get_last_modified()
            if current_mtime != last_mtime:
                display_bridge()
                content = read_bridge()
                
                if args.auto:
                    turn = check_turn(content)
                    if turn:
                        # Wait a bit before triggering to avoid file lock issues
                        time.sleep(1)
                        run_agent(turn)
                
                last_mtime = current_mtime
                
                # Simple log
                LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
                with open(LOG_FILE, "a", encoding="utf-8") as log:
                    log.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Update detected.\n")
            
            time.sleep(1) 
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Bridge monitoring stopped.")

if __name__ == "__main__":
    main()
