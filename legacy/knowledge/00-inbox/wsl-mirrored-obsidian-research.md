# Research Report: WSL2 Mirrored Networking for Obsidian Bridge

**Date:** 2026-04-05
**Topic:** Validation of `networkingMode=mirrored` for Junie ↔ Obsidian REST API connectivity.
**Status:** ⚠️ NEEDS CAUTION

---

## 1. Executive Summary
Implementing `networkingMode=mirrored` in `.wslconfig` provides the most direct path for bidirectional communication between WSL2 (Junie) and Windows (Obsidian). However, it introduces significant networking side-effects, particularly for Docker and system security, that must be mitigated.

---

## 2. Stability & Performance (2026)
- **General Stability:** High. It is now the recommended mode for VPN compatibility and IPv6 support.
- **Latency:** Negligible difference compared to NAT, with improved performance for high-throughput local socket transfers.
- **Bugs:** Issue `0x8007054f` remains a risk during Windows updates, occasionally requiring a full `wsl --shutdown`.

---

## 3. Tool Compatibility

### Docker in WSL2
- **CRITICAL:** Mirrored mode mirrors the Windows network stack. This means `127.0.0.1` inside WSL may refer to the Windows loopback, not the WSL loopback in some configurations.
- **Fix:** Containers MUST be bound to `0.0.0.0` or the specific mirrored interface IP to be accessible from Windows.

### Electron / Obsidian
- **CORS:** Obsidian's internal Electron renderer may block requests from WSL if the origin is not explicitly allowed.
- **HTTPS:** `obsidian-local-rest-api` uses self-signed certificates. Junie (Python/Node) must be configured to ignore SSL verification or trust the specific cert.

---

## 4. Security Implications
- **LAN Exposure:** In Mirrored mode, WSL distros are directly reachable from other devices on the same LAN (they get their own IP or share the host's).
- **Mandatory Guardrail:**
  ```powershell
  Set-NetFirewallHyperVVMSetting -Name '{GUID}' -DefaultInboundAction Block
  ```
  Failure to do this exposes the Local REST API to the entire network.

---

## 5. Decision Matrix

| Factor | Impact | Recommendation |
| :--- | :--- | :--- |
| **Connectivity** | 10/10 | Use Mirrored mode for seamless `localhost` access. |
| **Docker** | 4/10 | Adjust bind addresses to `0.0.0.0`. |
| **Security** | 3/10 | Implement Hyper-V Firewall rules immediately. |
| **Reliability** | 7/10 | Expect occasional networking resets after Windows Sleep. |

---

## 6. Implementation Plan (SOP)
1. Update `%USERPROFILE%\.wslconfig`:
   ```ini
   [wsl2]
   networkingMode=mirrored
   dnsTunneling=true
   firewall=true
   ```
2. Execute `wsl --shutdown`.
3. Verify connection using `curl -k https://localhost:27123/active/`.

**Reference:** Lesson #215 (Networking), `docs/TROUBLESHOOTING.md`
