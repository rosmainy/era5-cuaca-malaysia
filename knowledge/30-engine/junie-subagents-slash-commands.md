---
title: Junie Subagents & Slash Commands SOP
date: 2026-04-05
session: 62
tags: [junie, subagents, slash-commands, delegation, autonomy]
lesson_ref: 211
---

### 1. Subagent Architecture
Junie CLI supports custom subagents in `.junie/agents/` for role-based task delegation with tool restrictions.

#### Directory Structure
```
.junie/
├── agents/
│   ├── lead-planner.md      # READ-ONLY tools (safety)
│   ├── code-reviewer.md     # Analysis tools only
│   └── vault-researcher.md  # Search + read tools
├── commands/
│   ├── sprint.md             # /sprint $goal
│   ├── audit.md              # /audit $target
│   └── sync.md               # /sync
└── AGENTS.md                 # Capability matrix
```

### 2. Subagent Definition Format

```markdown
---
name: lead-planner
description: Strategic planning with read-only access
tools:
  - read_file
  - list_files
  - search_text
  # NO write tools — architectural safety
---

## Role
Plan sprint sequences and validate task board status.

## Constraints
- READ-ONLY access to project files
- Cannot modify source code
- Cannot execute commands
```

### 3. Parameterized Slash Commands

```markdown
---
name: sprint
description: Execute a sprint with the given goal
args:
  - name: goal
    description: Sprint objective
    required: true
---

## Steps
1. Read `agent_comms/lead_directives.md`
2. Create sprint plan for: {{goal}}
3. Execute with safety gates
4. Run `python3 scripts/pipeline_doctor.py`
```

**Usage:** `/sprint "Fix hybrid search precision"`

### 4. Design Principles
- **Subagents = Role isolation** (planner=read-only, builder=full access)
- **Slash commands = Repeatable operations** (sprint, audit, sync)
- **Parameters = Flexibility** without prompt engineering
- **Tool restrictions = Architectural safety** gates

### 5. Impact
Junie Acting Lead capability: 78% → ~85% after subagent + command implementation.

### 6. References
- Lesson #211
- `.junie/AGENTS.md`
- `.junie/agents/lead-planner.md`
