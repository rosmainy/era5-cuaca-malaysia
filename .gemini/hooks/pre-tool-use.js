#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

/**
 * pre-tool-use.js
 * Injects relevant vault context and reminders before a tool is executed.
 */

try {
    // 1. Read input from stdin
    const input = JSON.parse(fs.readFileSync(0, 'utf-8'));
    const { tool_name, tool_input, cwd } = input;

    let response = {
        decision: 'allow'
    };

    // 2. Add custom logic based on tool_name
    if (tool_name === 'write_file' || tool_name === 'replace') {
        const lessonsPath = path.join(cwd, 'tasks/lessons.md');
        if (fs.existsSync(lessonsPath)) {
            // Remind the model about lessons.md
            response.systemMessage = "🔍 Reminder: Ensure your changes follow all rules in tasks/lessons.md.";
        }
    }

    // 3. Inject Vault context (Conceptual)
    // In a full implementation, we would search the vault here.
    // For now, we'll just inject a reminder to check the patterns in 30-engine/.
    if (tool_name === 'write_file') {
        response.systemMessage += "\n📜 Vault Check: Consider using patterns from .gemini/skills/ before implementation.";
    }

    // 4. Return the decision
    console.log(JSON.stringify(response));

} catch (error) {
    console.error('Error in pre-tool-use hook:', error);
    process.exit(0); // Exit gracefully
}
