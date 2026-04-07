import time
import os
from pathlib import Path
from PIL import ImageGrab
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Constants
OUTPUT_DIR = Path("data/raw/visual_inbox")
OUTPUT_FILE = OUTPUT_DIR / "latest_clipboard.png"
CHECK_INTERVAL = 2.0  # seconds

def watch_clipboard():
    """
    Monitors the system clipboard for new images and saves them to a designated folder.
    Follows the Karpathy 'raw/' folder philosophy.
    """
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    logger.info(f"Clipboard Watcher started. Saving images to: {OUTPUT_FILE}")
    logger.info("Copy any image (Win+Shift+S) to trigger the save.")

    last_image_hash = None

    try:
        while True:
            # Grab image from clipboard
            img = ImageGrab.grabclipboard()
            
            if img:
                # Simple way to check if it's a new image (checking size/mode as a proxy for hash)
                current_hash = f"{img.size}-{img.mode}"
                
                if current_hash != last_image_hash:
                    img.save(OUTPUT_FILE, "PNG")
                    logger.info(f"✅ New image detected and saved: {OUTPUT_FILE}")
                    last_image_hash = current_hash
            
            time.sleep(CHECK_INTERVAL)
    except KeyboardInterrupt:
        logger.info("Clipboard Watcher stopped.")
    except Exception as e:
        logger.error(f"Error in Clipboard Watcher: {e}")

if __name__ == "__main__":
    watch_clipboard()
