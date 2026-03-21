"""Benchmark: Nemotron refactors era5_api.py"""

import os
import time
from datetime import datetime
import requests

# Manual .env loader (Windows CRLF safe)
def load_nvidia_api_key() -> str:
    """Load NVIDIA_API_KEY from .env file."""
    env_path = '.env'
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

API_KEY = load_nvidia_api_key()
ENDPOINT = "https://integrate.api.nvidia.com/v1/chat/completions"

# Read current era5_api.py
with open("src/data_sources/era5_api.py", "r", encoding="utf-8") as f:
    current_code = f.read()

# Prepare prompt for Nemotron
prompt = f"""Refactor this era5_api.py to use urllib3.Retry instead of manual retry loop.

CURRENT CODE:
{current_code}

REQUIREMENTS:
1. Replace manual retry loop (lines ~88-138) with urllib3.Retry
2. Use requests.Session with HTTPAdapter mounted with Retry
3. Modify get_cds_client() to accept optional session parameter
4. Keep existing error handling and file verification
5. Follow PEP 8, docstrings, type hints
6. Preserve logging and all functionality

Provide:
1. Your thinking process first (step-by-step reasoning)
2. Complete refactored code for:
   - src/config.py (modify get_cds_client signature and both return paths)
   - src/data_sources/era5_api.py (full file refactor)
3. Show exactly what changes you made and why

IMPORTANT: Keep the same class and method structure. Only change the retry mechanism.
"""

# Call Nemotron with thinking traces
print("=" * 80)
print("BENCHMARK: Nemotron-3-Super Refactor Task")
print("=" * 80)
print(f"Start time: {datetime.now().strftime('%H:%M:%S')}")
print(f"Sending prompt ({len(prompt):,} characters)...")
print("-" * 80)

start_time = time.time()

if not API_KEY:
    print("ERROR: NVIDIA_API_KEY not found in .env file")
    exit(1)

try:
    response = requests.post(
        ENDPOINT,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "nvidia/nemotron-3-super-120b-a12b",
            "messages": [{"role": "user", "content": prompt}],
            "enable_thinking": True,
            "max_tokens": 4000,
            "temperature": 0.2
        },
        timeout=180
    )
except requests.exceptions.RequestException as e:
    print(f"Network error during API call: {e}")
    exit(1)

end_time = time.time()
elapsed = end_time - start_time

print(f"\nAPI call completed in {elapsed:.2f} seconds")
print(f"Status code: {response.status_code}")

if response.status_code != 200:
    print(f"ERROR: API returned {response.status_code}")
    print(response.text[:500])
    exit(1)

# Extract response
try:
    result = response.json()
except ValueError:
    print("ERROR: Invalid JSON response")
    exit(1)

# Extract thinking traces (may be in different locations)
thinking = None
if "thinking" in result:
    thinking = result["thinking"]
elif "choices" in result and result["choices"]:
    message = result["choices"][0].get("message", {})
    thinking = message.get("reasoning") or message.get("thinking")

if not thinking:
    thinking = "No explicit thinking traces found in response."

# Extract refactored code (full response content)
refactored_code = ""
if "choices" in result and result["choices"]:
    refactored_code = result["choices"][0]["message"].get("content", "")

if not refactored_code:
    refactored_code = "No content found in response."

print("\n" + "=" * 80)
print("NEMOTRON THINKING TRACES")
print("=" * 80)
print(thinking.encode('cp1252', errors='replace').decode('cp1252'))

print("\n" + "=" * 80)
print("REFACTORED CODE OUTPUT")
print("=" * 80)
print(refactored_code.encode('cp1252', errors='replace').decode('cp1252'))

print(f"\n=== TIME: {elapsed:.2f}s ===")

# Save to file for manual review
output_file = "nemotron_refactor_output.txt"
with open(output_file, "w", encoding="utf-8") as f:
    f.write("=" * 80 + "\n")
    f.write("NEMOTRON THINKING\n")
    f.write("=" * 80 + "\n\n")
    f.write(thinking)
    f.write("\n\n" + "=" * 80 + "\n")
    f.write("REFACTORED CODE\n")
    f.write("=" * 80 + "\n\n")
    f.write(refactored_code)
    f.write(f"\n\n=== TIME: {elapsed:.2f}s ===\n")

print(f"\nNemotron output saved to {output_file}")
print("\nNext steps:")
print("1. Review the output manually")
print("2. Compare with Step 3.5 Flash's refactor (see git diff)")
print("3. Run tests on both versions")
print("4. Document comparison in agent_comms/benchmark-nemotron-vs-step35.md")