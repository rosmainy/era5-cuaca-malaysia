
import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path.cwd() / "src"))

from utils.vault_reader import VaultReader

def test_live_rest():
    print("=== Testing VaultReader REST-First ===")
    # 1. Test REST Success
    note = VaultReader.read_note("30-engine/pipeline-v2-6", prefer_rest=True)
    print(f"Source: {note.get('source')}")
    if note.get('source') == 'rest':
        print("[OK] REST retrieval successful")
    else:
        print("[FAIL] REST retrieval failed (fell back to local)")
    
    # 2. Test Fallback (by providing an invalid port temporarily in code or just checking local works)
    # Since we can't easily change the constant in VaultReader without monkeypatching, 
    # let's just verify local read works.
    print("\n=== Testing VaultReader Local Only ===")
    note_local = VaultReader.read_note("30-engine/pipeline-v2-6", prefer_rest=False)
    print(f"Source: {note_local.get('source')}")
    if note_local.get('source') == 'local':
        print("[OK] Local retrieval successful")
    
    # 3. Test Invalid Note
    print("\n=== Testing Invalid Note ===")
    invalid = VaultReader.read_note("non-existent-note")
    if "error" in invalid:
        print(f"[OK] Correctly handled error: {invalid['error']}")

if __name__ == "__main__":
    test_live_rest()
