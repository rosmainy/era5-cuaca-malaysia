"""Test script for Nemotron-3-Super API via NVIDIA Build."""

import os
import time
import pytest
from typing import Dict, Any, Optional
import requests


# Load .env file manually to handle Windows CRLF
def load_nvidia_api_key() -> str:
    """Load NVIDIA_API_KEY from .env file."""
    project_root = os.path.dirname(os.path.dirname(__file__))
    env_path = os.path.join(project_root, '.env')
    try:
        with open(env_path, 'r', encoding='utf-8-sig') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    if key.strip() == 'NVIDIA_API_KEY':
                        return value.strip()
    except FileNotFoundError:
        pass
    return os.getenv('NVIDIA_API_KEY', '')


API_KEY: str = load_nvidia_api_key()
ENDPOINT: str = "https://integrate.api.nvidia.com/v1/chat/completions"
MODEL: str = "nvidia/nemotron-3-super-120b-a12b"


def _get_headers() -> Dict[str, str]:
    """Build request headers with authorization."""
    return {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }


def _build_payload(message: str, enable_thinking: bool = False, max_tokens: int = 500) -> Dict[str, Any]:
    """Build request payload for Nemotron API."""
    payload: Dict[str, Any] = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": message}
        ],
        "max_tokens": max_tokens
    }
    if enable_thinking:
        payload["enable_thinking"] = True
    return payload


@pytest.mark.skip(reason="NVIDIA API is frequently slow or times out")
def test_basic_connection() -> None:
    """Test basic API connection with simple prompt."""
    if not API_KEY:
        raise ValueError("NVIDIA_API_KEY not found in .env file. Please set it before running tests.")

    prompt: str = "Say hello in one sentence."
    try:
        response = requests.post(
            ENDPOINT,
            headers=_get_headers(),
            json=_build_payload(prompt, enable_thinking=False),
            timeout=30
        )
    except requests.exceptions.Timeout:
        raise RuntimeError("Request timed out after 30 seconds. The API may be slow or unreachable.")
    except requests.exceptions.ConnectionError:
        raise RuntimeError("Cannot connect to NVIDIA API. Check network connection or firewall settings.")
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Network error: {e}")

    if response.status_code == 401:
        raise RuntimeError("API key invalid or missing. Check NVIDIA_API_KEY in .env file.")
    elif response.status_code == 429:
        raise RuntimeError("Rate limit exceeded. Please wait before retrying.")
    elif response.status_code != 200:
        raise RuntimeError(f"API request failed: {response.status_code} - {response.text[:200]}")

    try:
        data: Dict[str, Any] = response.json()
    except ValueError:
        raise RuntimeError("Invalid JSON response from API")

    if "choices" not in data or not data["choices"]:
        raise RuntimeError("Malformed response: missing choices array")
    if "message" not in data["choices"][0]:
        raise RuntimeError("Malformed response: missing message in choice")

    content: str = data["choices"][0]["message"].get("content", "")
    output = f"Response received: {content[:100]}..." if len(content) > 100 else f"Response received: {content}"
    print(output.encode('cp1252', errors='replace').decode('cp1252'))

    usage = data.get('usage', {})
    if usage:
        print(f"Token usage: {usage}")


@pytest.mark.skip(reason="NVIDIA API is frequently slow or times out for thinking traces")
def test_thinking_traces() -> None:
    """Test 'thinking' traces feature (visible reasoning)."""
    if not API_KEY:
        raise ValueError("NVIDIA_API_KEY not found in .env file.")

    prompt: str = "Explain the retry pattern with exponential backoff in Python. Show your reasoning step by step."
    start_time: float = time.time()

    try:
        response = requests.post(
            ENDPOINT,
            headers=_get_headers(),
            json=_build_payload(prompt, enable_thinking=True, max_tokens=500),
            timeout=60
        )
    except requests.exceptions.Timeout:
        raise RuntimeError("Request timed out after 60 seconds. The API may be slow or unreachable.")
    except requests.exceptions.ConnectionError:
        raise RuntimeError("Cannot connect to NVIDIA API. Check network connection.")
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Network error: {e}")

    elapsed: float = time.time() - start_time
    print(f"Response time: {elapsed:.2f} seconds")

    if response.status_code == 401:
        raise RuntimeError("API key invalid or missing. Check NVIDIA_API_KEY in .env file.")
    elif response.status_code == 429:
        raise RuntimeError("Rate limit exceeded. Please wait before retrying.")
    elif response.status_code != 200:
        raise RuntimeError(f"API request failed: {response.status_code} - {response.text[:200]}")

    try:
        data: Dict[str, Any] = response.json()
    except ValueError:
        raise RuntimeError("Invalid JSON response from API")

    if "choices" not in data or not data["choices"]:
        raise RuntimeError("Malformed response: missing choices array")
    message: Dict[str, Any] = data["choices"][0]["message"]

    # Check for thinking traces (NVIDIA API may include reasoning in content or separate field)
    content: str = message.get("content") or ""
    reasoning: Optional[str] = message.get("reasoning") or message.get("thinking")

    if reasoning:
        print("\nThinking Traces:")
        print(reasoning.encode('cp1252', errors='replace').decode('cp1252'))
    else:
        print("\nNote: No explicit thinking field found. Full content follows:")
        print(content[:500].encode('cp1252', errors='replace').decode('cp1252') + ("..." if len(content) > 500 else ""))

    preview = content[:150] + "..." if len(content) > 150 else content
    print(f"\nFinal response: {preview.encode('cp1252', errors='replace').decode('cp1252')}")


def main() -> None:
    """Run all tests."""
    print("=== Nemotron-3-Super API Tests ===\n")

    try:
        print("Test 1: Basic Connection")
        test_basic_connection()
        print("Test 1 PASSED\n")
    except Exception as e:
        print(f"Test 1 FAILED: {e}\n")
        return

    try:
        print("Test 2: Thinking Traces")
        test_thinking_traces()
        print("Test 2 PASSED\n")
    except Exception as e:
        print(f"Test 2 FAILED: {e}\n")
        return

    print("=== All Tests PASSED ===")


if __name__ == "__main__":
    main()