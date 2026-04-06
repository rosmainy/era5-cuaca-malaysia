import functools
import logging
import os
import sys
import psutil
import asyncio
from typing import Callable, Any, Dict, Optional, Coroutine
from src.utils.yolo_risk import YOLORisk

logger = logging.getLogger(__name__)

class ToolHookError(Exception):
    """Exception raised for tool hook errors."""
    pass

class AsyncMemoryGuardrail:
    """Monitor memory usage during asynchronous operations."""
    
    @staticmethod
    def check_memory(threshold_mb: int = 500):
        """Check if current process memory usage exceeds threshold."""
        process = psutil.Process(os.getpid())
        mem_mb = process.memory_info().rss / (1024 * 1024)
        if mem_mb > threshold_mb:
            logger.warning(f"⚠️ [MEMORY-GUARDRAIL] High memory usage: {mem_mb:.2f} MB")
            return False
        return True

def async_memory_guard(threshold_mb: int = 500):
    """Decorator to apply memory guardrail to async functions."""
    def decorator(func: Callable[..., Coroutine[Any, Any, Any]]):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            if not AsyncMemoryGuardrail.check_memory(threshold_mb):
                logger.info(f"[MEMORY-GUARDRAIL] Throttling async task {func.__name__} due to memory pressure.")
                # Force a small sleep to allow GC or other tasks to finish
                await asyncio.sleep(1)
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator

def pre_tool_use_hook(func: Callable) -> Callable:
    """Decorator to intercept and validate tool usage before execution.
    
    This hook checks the risk level of the operation using YOLORisk matrix.
    If the risk is HIGH, it prompts for a 'Check Interruption' (logs a warning 
    in this automated context, or could be extended to block).
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        # Determine the command or action being performed
        command = ""
        if args and isinstance(args[0], str):
            command = args[0]
        elif 'command' in kwargs:
            command = kwargs['command']
        
        # Classify risk
        risk_level = YOLORisk.classify(command)
        
        if risk_level == "HIGH":
            logger.warning(f"⚠️ [PRE-TOOL-USE] HIGH RISK DETECTED: {command}")
            # In a real lead-agent scenario, we would trigger an interruption here.
            # For Junie/Builder B, we log and proceed if allowed by environment,
            # or we could raise an error to force a manual check.
            
            # Check for explicit bypass or environment flag
            if os.getenv("JUNIE_YOLO_BYPASS") != "true":
                logger.info("[PRE-TOOL-USE] Interruption triggered. Review command carefully.")
                # We could raise an exception here to stop execution:
                # raise ToolHookError(f"High risk command blocked: {command}")
        
        return func(*args, **kwargs)
    
    return wrapper

def validate_git_operation(op: str, branch: str) -> bool:
    """Validates git operations specifically."""
    if op == "push" and branch in ["main", "master", "production"]:
        logger.error(f"❌ Direct push to {branch} is FORBIDDEN. Use PR.")
        return False
    return True

if __name__ == "__main__":
    # Test the hook
    logging.basicConfig(level=logging.INFO)
    
    @pre_tool_use_hook
    def execute_bash(command: str):
        print(f"Executing: {command}")
        
    execute_bash("ls -la") # LOW
    execute_bash("rm -rf /") # HIGH
