import re
from pathlib import Path

def sync_guidelines():
    """
    Syncs the latest lessons from tasks/lessons.md to .junie/AGENTS.md.
    Only appends new lessons to the ## GENERATED LESSONS section.
    """
    lessons_path = Path("tasks/lessons.md")
    agents_path = Path(".junie/AGENTS.md")
    
    if not lessons_path.exists():
        print(f"Error: {lessons_path} not found.")
        return

    if not agents_path.exists():
        print(f"Error: {agents_path} not found.")
        return

    # 1. Extract latest lessons from lessons.md
    with open(lessons_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Match Lesson #N headers
    lesson_matches = re.finditer(r"### Lesson #(\d+) — (.*?)\n(.*?)(?=\n### Lesson #|\n---|\Z)", content, re.DOTALL)
    
    lessons = []
    for match in lesson_matches:
        num = int(match.group(1))
        title = match.group(2).strip()
        body = match.group(3).strip()
        lessons.append((num, title, body))
    
    # Sort by number descending to get latest
    lessons.sort(key=lambda x: x[0], reverse=True)
    
    # Take top 5 latest lessons for sync
    latest_lessons = lessons[:5]
    
    # 2. Prepare the generated section
    generated_section = "\n## GENERATED LESSONS (Latest 5)\n"
    for num, title, body in latest_lessons:
        generated_section += f"\n### Lesson #{num} — {title}\n{body}\n"

    # 3. Read AGENTS.md and find ## GENERATED LESSONS section
    with open(agents_path, "r", encoding="utf-8") as f:
        agents_content = f.read()

    if "## GENERATED LESSONS" in agents_content:
        # Split at the section header and replace the rest
        base_content = agents_content.split("## GENERATED LESSONS")[0]
        new_content = base_content + generated_section
    else:
        # Append to the end
        new_content = agents_content.strip() + "\n" + generated_section

    # 4. Write back to AGENTS.md
    with open(agents_path, "w", encoding="utf-8") as f:
        f.write(new_content)
    
    print(f"Successfully synced {len(latest_lessons)} lessons to {agents_path}")

if __name__ == "__main__":
    sync_guidelines()
