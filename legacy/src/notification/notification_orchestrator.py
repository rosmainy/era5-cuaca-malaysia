"""
Notification Orchestrator — FalakTech Layer 7 (Session 84)
Handles automated alerts and reports delivery via multiple channels (Email, Telegram).

Rules:
- Zero Trust Communication: Use AgentMessage (Lesson #247).
- Fail-safe: Support MockService if credentials are missing.
- Resilience: Use Dataclasses for messages (Lesson #246).
"""

import logging
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
from dataclasses import dataclass, field

from src.utils.message_schema import AgentMessage, validate_agent_message

logger = logging.getLogger(__name__)

@dataclass
class NotificationChannel:
    """Base class for notification channels."""
    name: str
    enabled: bool = True

    def send(self, message: str, subject: str = "FalakTech Alert") -> bool:
        """Send a notification. To be overridden by subclasses."""
        raise NotImplementedError("Subclasses must implement send().")

class EmailChannel(NotificationChannel):
    """Email notification channel."""
    def send(self, message: str, subject: str = "FalakTech Alert") -> bool:
        # Mock Email implementation
        logger.info(f"📧 [MOCK-EMAIL] To: admin@falaktech.com | Subject: {subject}")
        logger.info(f"Content: {message[:100]}...")
        return True

class TelegramChannel(NotificationChannel):
    """Telegram notification channel."""
    def send(self, message: str, subject: str = "FalakTech Alert") -> bool:
        # Mock Telegram implementation
        logger.info(f"📱 [MOCK-TELEGRAM] To: @FalakTech_Bot | Alert: {subject}")
        logger.info(f"Message: {message[:100]}...")
        return True

class NotificationOrchestrator:
    """
    Orchestrates notifications across multiple channels.
    Listens for high-risk alerts from ProductionOrchestrator.
    """
    
    def __init__(self, channels: Optional[List[NotificationChannel]] = None):
        """Initialize with a list of channels."""
        self.channels = channels or [EmailChannel("Email"), TelegramChannel("Telegram")]
        logger.info(f"NotificationOrchestrator initialized with {len(self.channels)} channels.")

    def process_alert(self, agent_message: AgentMessage) -> Dict[str, bool]:
        """
        Process an incoming AgentMessage alert.
        
        Args:
            agent_message: The alert message from another agent.
            
        Returns:
            Dictionary with channel names and success status.
        """
        if agent_message.message_type != "alert":
            logger.warning(f"Ignored non-alert message type: {agent_message.message_type}")
            return {}

        subject = agent_message.payload.get("subject", "FalakTech Weather Alert")
        body = agent_message.payload.get("body", "No content provided.")
        results = {}

        for channel in self.channels:
            if channel.enabled:
                try:
                    success = channel.send(body, subject)
                    results[channel.name] = success
                except Exception as e:
                    logger.error(f"Error sending to channel {channel.name}: {e}")
                    results[channel.name] = False
                    
        return results

    def dispatch_report(self, report_path: str, high_risk_states: List[str]):
        """
        Synthesize and dispatch a report alert.
        
        Args:
            report_path: Path to the markdown report.
            high_risk_states: List of states with high precipitation.
        """
        date_str = os.path.basename(report_path).replace("weather_summary_", "").replace(".md", "")
        
        if not high_risk_states:
            subject = f"✅ Weather Report: {date_str} (Normal)"
            body = f"The daily weather report for {date_str} is ready. No high risk areas detected."
        else:
            subject = f"🚨 HIGH RISK ALERT: {date_str}"
            states_str = ", ".join(high_risk_states)
            body = f"CRITICAL: High precipitation detected in {states_str} on {date_str}.\n"
            body += f"Full Report: {report_path}"

        msg = AgentMessage(
            sender="system",
            recipient="antigravity",
            message_type="alert",
            payload={"subject": subject, "body": body},
            metadata={"report_path": report_path}
        )
        
        return self.process_alert(msg)

if __name__ == "__main__":
    # Test notification
    logging.basicConfig(level=logging.INFO)
    notifier = NotificationOrchestrator()
    
    # Test Normal
    print("Testing Normal Report Dispatch...")
    notifier.dispatch_report("reports/daily/weather_summary_2021-12-18.md", [])
    
    # Test High Risk
    print("\nTesting High Risk Alert Dispatch...")
    notifier.dispatch_report("reports/daily/weather_summary_2021-12-19.md", ["Selangor", "Pahang"])
