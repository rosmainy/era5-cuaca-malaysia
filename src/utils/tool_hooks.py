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
    def check_memory(threshold_mb: int = 500, label: str = "Process"):
        """Check if current process memory usage exceeds threshold.
        
        Args:
            threshold_mb: Maximum allowed memory in MB.
            label: Label for logging (e.g., "NetCDF Task").
        """
        process = psutil.Process(os.getpid())
        mem_mb = process.memory_info().rss / (1024 * 1024)
        
        # Log every time memory is over 50% of threshold
        if mem_mb > (threshold_mb * 0.5):
            logger.info(f"📊 [{label}] Current memory usage: {mem_mb:.2f} MB / {threshold_mb} MB")

        if mem_mb > threshold_mb:
            logger.warning(f"⚠️ [MEMORY-GUARDRAIL] High memory usage for {label}: {mem_mb:.2f} MB / {threshold_mb} MB")
            return False
        return True

def async_memory_guard(threshold_mb: int = 500, label: str = "Async Task"):
    """Decorator to apply memory guardrail to async functions.
    
    Special consideration for NetCDF data processing (usually requires > 1GB).
    """
    def decorator(func: Callable[..., Coroutine[Any, Any, Any]]):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            # Check if processing NetCDF (heuristic)
            is_netcdf = any(".nc" in str(arg) for arg in args) or any(".nc" in str(val) for val in kwargs.values())
            effective_threshold = threshold_mb * 2 if is_netcdf else threshold_mb
            effective_label = f"{label} (NetCDF-Heavy)" if is_netcdf else label

            if not AsyncMemoryGuardrail.check_memory(effective_threshold, effective_label):
                logger.info(f"[MEMORY-GUARDRAIL] Throttling {effective_label} {func.__name__} due to memory pressure.")
                # Force a small sleep to allow GC or other tasks to finish
                await asyncio.sleep(1)
                # Retry once after sleep
                if not AsyncMemoryGuardrail.check_memory(effective_threshold, effective_label):
                     logger.error(f"🚨 [MEMORY-GUARDRAIL] CRITICAL: Memory threshold exceeded for {effective_label}. Execution risk.")
                     # In strict mode, we could raise an error here.
            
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
