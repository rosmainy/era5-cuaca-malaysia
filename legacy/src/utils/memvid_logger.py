import logging
import os
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, Any

try:
    from memvid_sdk import Memvid, use
    MEMVID_AVAILABLE = True
except ImportError:
    MEMVID_AVAILABLE = False
    Memvid = None
    use = None

logger = logging.getLogger(__name__)

class MemvidLogger:
    """
    Logger for episodic memory using memvid-sdk.
    
    Standard: AI OS v6.0 (Autonomy Engine - Trinity).
    """
    
    def __init__(self, memory_file: str = "logs/episodic_memory.mv2"):
        """
        Initialize the MemvidLogger.
        
        Args:
            memory_file: Path to the .mv2 memory file.
        """
        self.memory_file = Path(memory_file)
        self.memory_file.parent.mkdir(parents=True, exist_ok=True)
        self.mv: Optional[Any] = None
        
        if not MEMVID_AVAILABLE:
            logger.warning("memvid-sdk NOT available. Episodic memory will not be recorded.")
            return
            
        try:
            # Using 'basic' mode.
            from memvid_sdk import create as mv_create
            # If using 'create', it might not like existing file or might handle it.
            # Some versions of memvid-sdk use 'use' as the primary entry point.
            self.mv = use("basic", str(self.memory_file))
            logger.info(f"Memvid episodic memory initialized: {self.memory_file}")
        except Exception as e:
            logger.debug(f"Initial use failed, trying create: {e}")
            try:
                from memvid_sdk import create as mv_create
                self.mv = mv_create(str(self.memory_file))
                logger.info(f"Memvid memory file created: {self.memory_file}")
            except Exception as e2:
                logger.error(f"Failed to initialize Memvid: {e2}")

    def log_event(self, text: str, label: str = "event", metadata: Optional[Dict[str, Any]] = None):
        """
        Log an event to the episodic memory.
        
        Args:
            text: Event description.
            label: Event category.
            metadata: Additional structured data.
        """
        if not self.mv:
            return
            
        try:
            data = {
                "text": text,
                "label": label,
                "metadata": metadata or {},
                "timestamp": datetime.now().isoformat()
            }
            # Log using different signature if needed
            if hasattr(self.mv, "put"):
                try:
                    # Try keyword 'text'
                    self.mv.put(text=text, label=label, metadata=metadata)
                except TypeError:
                    # Try positional if keyword fails
                    self.mv.put(text, label, metadata)
            logger.debug(f"Episodic memory logged: {label}")
        except Exception as e:
            logger.error(f"Failed to log to Memvid: {e}")

    def search_memory(self, query: str, top_k: int = 5):
        """
        Search previous memories.
        
        Args:
            query: Semantic search query.
            top_k: Number of results.
        """
        if not self.mv:
            return []
            
        try:
            # find() usually returns a list of hits
            results = self.mv.find(query, k=top_k)
            return results.get("hits", []) if isinstance(results, dict) else results
        except Exception as e:
            logger.error(f"Failed to search Memvid: {e}")
            return []

    def seal(self):
        """Commit writes and close the memory file."""
        if self.mv:
            try:
                self.mv.seal()
                logger.info("Memvid memory file sealed.")
            except Exception as e:
                logger.error(f"Failed to seal Memvid: {e}")

    def __del__(self):
        """Ensure memory is sealed on deletion."""
        self.seal()

if __name__ == "__main__":
    # Test stub
    logging.basicConfig(level=logging.INFO)
    mem_logger = MemvidLogger()
    mem_logger.log_event("Started Session 66", label="system_event")
    print(f"Memvid available: {MEMVID_AVAILABLE}")
