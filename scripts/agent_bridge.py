#!/usr/bin/env python3
"""
FalakTech Agent Bridge — Live File Monitoring Script (Sesi 66 ASCENSION)
Membolehkan pemantauan real-time bagi perdebatan antara Junie (WSL) dan Gemini CLI (Windows).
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
# Jika dijalankan di Windows PowerShell:
if os.name == 'nt':
    JUNIE_CMD = ["wsl", "junie", "-p"]
    GEMINI_CMD = ["gemini", "-p"]
else:
    # Jika dijalankan di WSL/Linux:
    JUNIE_CMD = ["junie", "-p"]
    GEMINI_CMD = ["gemini.exe", "-p"] # Panggil .exe dari WSL

def get_last_modified():
    if BRIDGE_FILE.exists():
        return BRIDGE_FILE.stat().st_mtime
    return 0

def read_bridge():
    if not BRIDGE_FILE.exists():
        return ""
    with open(BRIDGE_FILE, "r", encoding="utf-8") as f:
        return f.read()

def check_turn(content):
    """Detects whose turn it is based on status markers and stop tags."""
    if "## [JUNIE]" in content:
        junie_section = content.split("## [JUNIE]")[1].split("## [GEMINI]")[0]
        if "Status: **AWAITING RESPONSE**" in junie_section:
            return "JUNIE"
            
    if "## [GEMINI]" in content:
        gemini_section = content.split("## [GEMINI]")[1].split("### [HITL]")[0]
        if "Status: **AWAITING RESPONSE**" in gemini_section:
            return "GEMINI"
            
    # Also check stop tags if status is not explicitly "AWAITING RESPONSE"
    if "Wait for Junie response." in content:
        return "JUNIE"
    if "Wait for Gemini CLI response." in content:
        return "GEMINI"
        
    return None

def run_agent(agent_name):
    print(f"\n{Fore.YELLOW}[AUTO-PILOT] Triggering {agent_name}...")
    
    prompt = f"Tuan telah memulakan Auto-Pilot. Sila baca fail agent_comms/bridge.md. Giliran anda untuk membalas hujah. Sila tulis respons anda terus ke dalam bridge.md. Pastikan anda mengakhiri dengan ⛔️ STOP HERE. Wait for [Ejen Lain] response."
    
    if agent_name == "JUNIE":
        # Run in WSL if needed, but since we are in WSL usually, just run cmd
        cmd = JUNIE_CMD + [prompt]
    else:
        cmd = GEMINI_CMD + [prompt]
        
    try:
        # Use shell=True for Gemini if it's a global command in Windows
        subprocess.run(cmd, check=True, shell=(os.name == 'nt'))
        print(f"{Fore.GREEN}[AUTO-PILOT] {agent_name} finished successfully.")
    except Exception as e:
        print(f"{Fore.RED}[AUTO-PILOT] Error running {agent_name}: {e}")

def clear_terminal():
    # for windows
    if os.name == 'nt':
        os.system('cls')
    # for mac and linux(here, os.name is 'posix')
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
    return line

def display_bridge():
    clear_terminal()
    content = read_bridge()
    print(f"{Fore.MAGENTA}{'='*60}")
    print(f"{Fore.MAGENTA} FALAKTECH AGENT BRIDGE — LIVE MONITORING")
    print(f"{Fore.MAGENTA} Path: {BRIDGE_FILE.absolute()}")
    print(f"{Fore.MAGENTA}{'='*60}\n")
    
    lines = content.splitlines()
    for line in lines:
        print(format_line(line))
    
    print(f"\n{Fore.MAGENTA}{'='*60}")
    print(f"{Fore.YELLOW} Monitoring... (Ctrl+C to stop)")

def main():
    import argparse
    parser = argparse.ArgumentParser(description="FalakTech Agent Bridge Monitor")
    parser.add_argument("--auto", action="store_true", help="Enable Auto-Pilot mode (trigger agents automatically)")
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
                
                # Auto-Pilot Logic
                if args.auto:
                    turn = check_turn(content)
                    if turn:
                        run_agent(turn)
                
                last_mtime = current_mtime
                
                # Simple log to file
                with open(LOG_FILE, "a", encoding="utf-8") as log:
                    log.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Bridge file updated.\n")
            
            time.sleep(2) # Poll every 2 seconds
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Bridge monitoring stopped.")

if __name__ == "__main__":
    main()
