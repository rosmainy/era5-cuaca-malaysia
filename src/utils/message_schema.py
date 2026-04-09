from dataclasses import dataclass, field, asdict
from typing import Dict, Any, Optional, List
from datetime import datetime
import json
import logging

logger = logging.getLogger(__name__)

@dataclass
class AgentMessage:
    """Zero Trust Message Schema for FalakTech Multi-Agent Communication.
    
    Ensures every message between agents is structured, validated, 
    and resistant to adversarial injection.
    
    Replaced Pydantic with standard dataclasses (Lesson #246) for environment stability.
    """
    sender: str
    recipient: str
    message_type: str
    payload: Dict[str, Any]
    timestamp: datetime = field(default_factory=datetime.now)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        """Validate fields after initialization."""
        allowed_roles = ['junie', 'gemini', 'antigravity', 'claude-code', 'system']
        if self.sender.lower() not in allowed_roles:
            raise ValueError(f"Role '{self.sender}' is not recognized.")
        if self.recipient.lower() not in allowed_roles:
            raise ValueError(f"Role '{self.recipient}' is not recognized.")
        
        self.sender = self.sender.lower()
        self.recipient = self.recipient.lower()

    def to_json(self) -> str:
        """Convert message to JSON string with custom datetime handling."""
        data = asdict(self)
        data['timestamp'] = self.timestamp.isoformat()
        return json.dumps(data)

def validate_agent_message(message_data: Dict[str, Any]) -> Optional[AgentMessage]:
    """Validates a dictionary against the AgentMessage schema."""
    try:
        # Check for unexpected extra fields (Zero Trust Principle)
        expected_fields = {'sender', 'recipient', 'message_type', 'payload', 'timestamp', 'metadata'}
        for key in message_data.keys():
            if key not in expected_fields:
                logger.error(f"🚨 [ZERO-TRUST-FAILURE] Unexpected field '{key}' rejected.")
                return None

        # Clean up data before instantiation
        clean_data = {k: v for k, v in message_data.items() if k in expected_fields}
        
        if 'timestamp' in clean_data and isinstance(clean_data['timestamp'], str):
            clean_data['timestamp'] = datetime.fromisoformat(clean_data['timestamp'])
            
        return AgentMessage(**clean_data)
    except Exception as e:
        logger.error(f"🚨 [ZERO-TRUST-FAILURE] Message validation failed: {e}")
        return None

def parse_markdown_message(content: str) -> Optional[AgentMessage]:
    """Extracts and validates JSON payload from a markdown message."""
    import re
    json_match = re.search(r'```json\s+(.*?)\s+```', content, re.DOTALL)
    if json_match:
        try:
            data = json.loads(json_match.group(1))
            return validate_agent_message(data)
        except json.JSONDecodeError:
            logger.error("🚨 [ZERO-TRUST-FAILURE] Invalid JSON block in markdown message.")
    return None

if __name__ == "__main__":
    # Test valid message
    valid_data = {
        "sender": "junie",
        "recipient": "gemini",
        "message_type": "report",
        "payload": {"status": "success", "utility_score": 0.95}
    }
    msg = validate_agent_message(valid_data)
    if msg:
        print(f"✅ Message Valid: {msg.to_json()}")
    
    # Test invalid message (extra field)
    invalid_data = {
        "sender": "junie",
        "recipient": "gemini",
        "message_type": "report",
        "payload": {},
        "extra_poison": "malicious code"
    }
    msg = validate_agent_message(invalid_data)
    if not msg:
        print("✅ Correctly rejected invalid message with extra field.")
