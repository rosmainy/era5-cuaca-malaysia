import re
from pathlib import Path

def sync_ideas():
    """Syncs completed ideas from TASK_BOARD.md to agent_comms/ideas-board.md.
    
    Identifies IDEA-XXX tags in completed task blocks in TASK_BOARD.md and
    updates their status in ideas-board.md to ADOPTED ✅ + DONE.
    """
    task_board_path = Path("TASK_BOARD.md")
    ideas_board_path = Path("agent_comms/ideas-board.md")
    
    if not task_board_path.exists() or not ideas_board_path.exists():
        print("Error: TASK_BOARD.md or agent_comms/ideas-board.md not found.")
        return

    # 1. Parse TASK_BOARD.md for completed IDEA tags
    task_board_content = task_board_path.read_text(encoding="utf-8")
    
    # Extract current session number (look for "Session XX COMPLETE" at the top)
    session_match = re.search(r"Session (\d+) COMPLETE", task_board_content)
    current_session = session_match.group(1) if session_match else "Unknown"

    # Find blocks marked with ✅ DONE or ✅ COMPLETE and look for IDEA-XXX
    # We look for blocks like:
    # ### Session XX: ...
    # - Status: ✅ COMPLETE
    # ... IDEA-XXX ...
    
    # Or simple matches anywhere in the file that are near a DONE/COMPLETE marker
    # For now, let's collect all IDEA-XXX that appear in sections marked DONE/COMPLETE
    
    completed_ideas = set()
    
    # Regex to find sections and their status
    # This matches Markdown headers and content until the next header
    sections = re.split(r'\n(?=### )', task_board_content)
    for section in sections:
        if "✅ DONE" in section or "✅ COMPLETE" in section:
            idea_tags = re.findall(r"IDEA-\d+", section)
            completed_ideas.update(idea_tags)

    if not completed_ideas:
        print("0 ideas found to sync from TASK_BOARD.md.")
        return

    # 2. Parse and update ideas-board.md
    ideas_content = ideas_board_path.read_text(encoding="utf-8")
    updated_ideas_content = ideas_content
    sync_count = 0

    for idea_id in completed_ideas:
        # Match IDEA header and follow to its status
        # We look for:
        # ### IDEA-XXX
        # ...
        # **Status:** [Current Status]
        
        pattern = rf"(### {idea_id}.*?\*\*Status:\*\* )(?!.*DONE)(.*?)(?=\n\n|\n###|\Z)"
        
        # Check if the idea exists and is not already marked as DONE
        match = re.search(pattern, updated_ideas_content, re.DOTALL)
        if match:
            # We found an idea that needs updating
            replacement = f"{match.group(1)}ADOPTED ✅ + DONE (Session {current_session})"
            updated_ideas_content = re.sub(pattern, replacement, updated_ideas_content, flags=re.DOTALL)
            sync_count += 1
            print(f"Synced {idea_id} -> DONE")

    if sync_count > 0:
        ideas_board_path.write_text(updated_ideas_content, encoding="utf-8")
        print(f"Success: {sync_count} ideas synced to agent_comms/ideas-board.md")
    else:
        print("No new ideas to sync. ideas-board.md is already up to date.")

if __name__ == "__main__":
    sync_ideas()
