import json
import os

config_path = "/mnt/c/Users/rosma/.claude.json"
project_key = "C:/Users/rosma/github/era5-cuaca-malaysia"
vault_path = "C:\\Users\\rosma\\github\\era5-cuaca-malaysia\\knowledge"

def update_config():
    with open(config_path, 'r') as f:
        config = json.load(f)

    if "projects" not in config:
        print("Error: 'projects' key not found in config.")
        return

    if project_key not in config["projects"]:
        print(f"Error: Project {project_key} not found in config.")
        return

    project = config["projects"][project_key]
    
    # Add obsidian to mcpServers
    if "mcpServers" not in project:
        project["mcpServers"] = {}
    
    project["mcpServers"]["obsidian"] = {
        "command": "npx",
        "args": ["-y", "obsidian-mcp", vault_path],
        "description": "Obsidian knowledge vault access"
    }

    # Add "obsidian" to enabledMcpjsonServers array
    if "enabledMcpjsonServers" not in project:
        project["enabledMcpjsonServers"] = []
    
    if "obsidian" not in project["enabledMcpjsonServers"]:
        project["enabledMcpjsonServers"].append("obsidian")
    
    # Remove from disabled if present
    if "disabledMcpjsonServers" in project and "obsidian" in project["disabledMcpjsonServers"]:
        project["disabledMcpjsonServers"].remove("obsidian")

    # Validate JSON string
    json_output = json.dumps(config, indent=2)
    json.loads(json_output) # Final validation

    with open(config_path, 'w') as f:
        f.write(json_output)
    
    print("Config updated successfully.")

if __name__ == "__main__":
    update_config()
