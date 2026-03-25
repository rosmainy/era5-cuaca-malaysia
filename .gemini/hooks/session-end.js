#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

/**
 * session-end.js
 * Appends a summary of the session to TASK_BOARD.md.
 */

try {
    // 1. Read input from stdin
    const input = JSON.parse(fs.readFileSync(0, 'utf-8'));
    const { transcript_path, cwd, reason } = input;

    if (!transcript_path || !fs.existsSync(transcript_path)) {
        process.exit(0);
    }

    // 2. Read transcript
    const transcript = JSON.parse(fs.readFileSync(transcript_path, 'utf-8'));
    
    // 3. Extract the last AI message (usually the summary)
    const messages = transcript.messages || [];
    const lastAiMessage = messages.reverse().find(m => m.role === 'assistant');

    if (!lastAiMessage || !lastAiMessage.content) {
        process.exit(0);
    }

    const summary = lastAiMessage.content.trim();
    const timestamp = new Date().toISOString().split('T')[0];

    // 4. Find TASK_BOARD.md
    const taskBoardPath = path.join(cwd, 'TASK_BOARD.md');
    if (fs.existsSync(taskBoardPath)) {
        let content = fs.readFileSync(taskBoardPath, 'utf-8');
        
        // Append to the DONE section
        const doneHeader = '## 📥 DONE';
        if (content.includes(doneHeader)) {
            const parts = content.split(doneHeader);
            const newEntry = `\n\n### Session Summary (${timestamp})\n${summary}\n`;
            content = parts[0] + doneHeader + newEntry + parts[1];
            fs.writeFileSync(taskBoardPath, content, 'utf-8');
        } else {
            // If no DONE section, just append to the end
            fs.appendFileSync(taskBoardPath, `\n\n## 📥 DONE\n\n### Session Summary (${timestamp})\n${summary}\n`);
        }
    }

    // 5. Success output
    console.log(JSON.stringify({
        systemMessage: `✅ Session summary appended to TASK_BOARD.md (${reason})`
    }));

} catch (error) {
    console.error('Error in session-end hook:', error);
    process.exit(0); // Exit gracefully
}
