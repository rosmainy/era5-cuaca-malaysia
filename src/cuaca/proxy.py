import logging
import random
import time
from typing import List, Optional, Dict, Any

logger = logging.getLogger(__name__)

class ProxyManager:
    """
    Manager for rotating proxies to ensure robust scraping and API calls.
    
    Standard: AI OS v6.0 (Autonomy Engine - Trinity).
    """
    
    def __init__(self, proxies: Optional[List[str]] = None):
        """
        Initialize the ProxyManager.
        
        Args:
            proxies: A list of proxy URLs (e.g., ["http://user:pass@host:port", ...]).
        """
        self.proxies = proxies or []
        self._current_index = 0
        if self.proxies:
            logger.info(f"ProxyManager initialized with {len(self.proxies)} proxies.")
        else:
            logger.warning("ProxyManager initialized with NO proxies. Direct connection will be used.")

    def get_proxy(self) -> Optional[Dict[str, str]]:
        """
        Get the next proxy in a round-robin fashion.
        
        Returns:
            A dictionary compatible with 'requests' proxies parameter, or None if no proxies.
        """
        if not self.proxies:
            return None
            
        proxy_url = self.proxies[self._current_index]
        self._current_index = (self._current_index + 1) % len(self.proxies)
        
        return {
            "http": proxy_url,
            "https": proxy_url
        }

    def get_random_proxy(self) -> Optional[Dict[str, str]]:
        """
        Get a random proxy from the list.
        
        Returns:
            A dictionary compatible with 'requests' proxies parameter, or None if no proxies.
        """
        if not self.proxies:
            return None
            
        proxy_url = random.choice(self.proxies)
        return {
            "http": proxy_url,
            "https": proxy_url
        }

    def wrap_request(self, func, *args, **kwargs):
        """
        Wrap a request function with automatic proxy rotation on failure.
        
        Args:
            func: The request function (e.g., requests.get).
            *args: Arguments for the function.
            **kwargs: Keyword arguments for the function.
            
        Returns:
            The result of the function call.
        """
        max_retries = min(len(self.proxies) + 1, 3)
        last_exception = None
        
        for attempt in range(max_retries):
            proxy = self.get_proxy()
            if proxy:
                kwargs['proxies'] = proxy
                logger.debug(f"Attempt {attempt + 1} using proxy: {proxy['http']}")
            else:
                logger.debug(f"Attempt {attempt + 1} using direct connection")
                
            try:
                return func(*args, **kwargs)
            except Exception as e:
                logger.error(f"Request failed on attempt {attempt + 1}: {e}")
                last_exception = e
                time.sleep(1) # Simple backoff
                
        raise last_exception

if __name__ == "__main__":
    # Quick test
    logging.basicConfig(level=logging.INFO)
    pm = ProxyManager(["http://proxy1.com", "http://proxy2.com"])
    print(f"Next proxy: {pm.get_proxy()}")
    print(f"Next proxy: {pm.get_proxy()}")
    print(f"Next proxy: {pm.get_proxy()}")
