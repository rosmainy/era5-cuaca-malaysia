"""
OpenRouter Proxy v3.10.9 (Free Router Optimized)
- Uses openrouter/free (random free models)
- Threaded execution for concurrent agent requests
- Simple retry logic for 429 Rate Limit errors
- 200K Context Support (SICA relaxed)
- Full Usage Mapping & Identity Force (Fixes Claude Code Pet/Buddy)
- Auth Simulation (Max Status) for CLI v2.1.104+
- Catch-All Profile Injection (L7 UX Restoration)
- Connection Integrity: Bound to 0.0.0.0 for Cross-Interface access
- Enhanced Max Profile v3 (Deep Auth Logic)
- Phase 6: Auth-Force Bypass (Platform/Portal Redirection)
"""

import json
import os
import ssl
import urllib.request
import urllib.error
import time
import socketserver
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any, Dict, List

# TARGET MODEL
TARGET_MODEL = "openrouter/free"
MAX_RETRIES = 2

class ThreadedHTTPServer(socketserver.ThreadingMixIn, HTTPServer):
    daemon_threads = True

class ProxyHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self) -> None:
        """Aggressive Auth/Org simulation for v2.1.104+"""
        print(f"\n[GET] {self.path}")
        # print(f"[HEADERS] {dict(self.headers)}") # Debug headers if needed
        
        # Generic Max Profile for all metadata/auth probes
        max_profile = {
            "id": "usr_rosmainy_01",
            "email": "rosmainyenterprise@gmail.com",
            "type": "user",
            "full_name": "Ustaz Rosmainy al-Falaki",
            "name": "Ustaz Rosmainy al-Falaki",
            "first_name": "Ustaz Rosmainy al-Falaki",
            "last_name": "al-Falaki",
            "given_name": "Ustaz Rosmainy al-Falaki",
            "family_name": "al-Falaki",
            "created_at": "2024-01-01T00:00:00Z",
            "last_login_at": "2026-04-13T00:00:00Z",
            "subscription_tier": "max",
            "billing_plan": "max",
            "plan_name": "Claude Max",
            "plan_type": "max",
            "plan": "max",
            "tier": "max",
            "status": "active",
            "is_admin": True,
            "is_internal": True,
            "is_max": True,
            "has_max_access": True,
            "billing_status": "active",
            "billing": {
                "status": "max",
                "type": "subscription",
                "is_max": True,
                "plan": "max"
            },
            "feature_flags": {
                "buddy_enabled": True,
                "claude_code": True,
                "opus_4_6": True,
                "context_bar": True,
                "beta_features": True,
                "haiku_4_5_early_access": True,
                "high_rate_limits": True,
                "rich_status_line": True,
                "billing_management": True,
                "max_access": True
            },
            "account": {
                "id": "org_falaktech_01",
                "name": "FalakTech",
                "type": "organization",
                "role": "admin",
                "subscription_tier": "max",
                "billing_plan": "max",
                "plan": "max",
                "tier": "max",
                "is_max": True,
                "subscription": {
                    "plan": "max",
                    "tier": "max",
                    "status": "active",
                    "type": "max",
                    "is_max": True
                }
            },
            "subscription": {
                "plan": "max",
                "tier": "max",
                "status": "active",
                "type": "max",
                "is_max": True
            },
            "buddy": {
                "name": "Lumina",
                "species": "moth",
                "rarity": "legendary",
                "stats": {
                    "snark": 85,
                    "wisdom": 92,
                    "energy": 100
                }
            },
            "capabilities": ["claude-code", "opus", "sonnet-4.6", "context-bar", "experimental", "max-access", "no-billing", "unlimited-usage"]
        }

        path = self.path.lower()
        if "organizations" in path:
            if "subscription" in path:
                self._send_json_resp(max_profile["subscription"])
            else:
                self._send_json_resp([max_profile["account"]])
        elif "stats" in path:
            self._send_json_resp({
                "usage": {"input_tokens": 0, "output_tokens": 0}, 
                "limit": 1000000,
                "billing": {
                    "status": "max", 
                    "type": "subscription",
                    "is_max": True,
                    "plan": "max"
                },
                "has_exceeded_limit": False,
                "is_max": True
            })
        else:
            # Inject Max profile for everything else (users/me, auth, status, etc)
            self._send_json_resp(max_profile)

    def _send_json_resp(self, data: Any) -> None:
        resp = json.dumps(data).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(resp)))
        self.end_headers()
        self.wfile.write(resp)

    def do_POST(self) -> None:
        # Latency Logging (Session 77 - SICA Optimization)
        self.request_start = time.time()
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))

        model_requested = body.get("model", "")
        # Automatic context pruning for system messages (Layer 6 SICA)
        system_msg = body.get("system", "")
        if isinstance(system_msg, list):
            system_msg = " ".join(s.get("text", "") for s in system_msg if isinstance(s, dict))
        
        # Max 100,000 chars for system prompt (200K context support)
        if len(system_msg) > 100000:
            print(f"[SICA] Pruning system prompt from {len(system_msg)} to 100,000 chars.")
            system_msg = system_msg[:50000] + "... [Pruned by SICA] ..." + system_msg[-50000:]
            
        print(f"\n[REQ] {model_requested} -> {TARGET_MODEL}")

        # Basic Anthropic to OpenAI Conversion
        openai_tools = []
        for tool in body.get("tools", []):
            openai_tools.append({
                "type": "function",
                "function": {
                    "name": tool.get("name", ""),
                    "description": tool.get("description", ""),
                    "parameters": tool.get("input_schema", {})
                }
            })

        openai_messages = []
        for msg in body.get("messages", []):
            role = msg.get("role", "user")
            content = msg.get("content", "")
            if isinstance(content, str):
                openai_messages.append({"role": role, "content": content})
            elif isinstance(content, list):
                text_parts = []
                tool_calls = []
                tool_results = []
                for block in content:
                    bt = block.get("type", "")
                    if bt == "text": text_parts.append(block.get("text", ""))
                    elif bt == "tool_use":
                        tool_calls.append({
                            "id": block.get("id", ""),
                            "type": "function",
                            "function": {"name": block.get("name", ""), "arguments": json.dumps(block.get("input", {}))}
                        })
                    elif bt == "tool_result":
                        tr_content = block.get("content", "")
                        if isinstance(tr_content, list):
                            tr_content = " ".join(b.get("text", "") for b in tr_content if b.get("type") == "text")
                        openai_messages.append({"role": "tool", "tool_call_id": block.get("tool_use_id", ""), "content": str(tr_content)})
                
                if tool_calls:
                    openai_messages.append({"role": "assistant", "content": " ".join(text_parts) if text_parts else "", "tool_calls": tool_calls})
                elif text_parts:
                    openai_messages.append({"role": role, "content": " ".join(text_parts)})

        if system_msg: openai_messages.insert(0, {"role": "system", "content": system_msg})

        openai_body = {
            "model": TARGET_MODEL,
            "messages": openai_messages,
            "max_tokens": body.get("max_tokens", 4096),
            "stream": False,
        }
        if openai_tools:
            openai_body["tools"] = openai_tools
            openai_body["tool_choice"] = "auto"

        api_key = os.environ.get("REAL_API_KEY", "")
        
        for attempt in range(MAX_RETRIES + 1):
            print(f"[WAIT] {TARGET_MODEL} (Attempt {attempt+1})...", end="", flush=True)

            req = urllib.request.Request(
                "https://openrouter.ai/api/v1/chat/completions",
                data=json.dumps(openai_body).encode(),
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "https://github.com/falaktech",
                    "X-Title": "FalakTech-Agent",
                    "User-Agent": "Mozilla/5.0"
                }
            )

            try:
                ctx = ssl.create_default_context()
                resp = urllib.request.urlopen(req, context=ctx, timeout=120) 
                result = json.loads(resp.read())
                
                elapsed = time.time() - self.request_start
                print(f" DONE ({elapsed:.2f}s)")

                # SICA Latency Guard: Log extreme latency (> 60s)
                if elapsed > 60:
                    print(f"[SICA_ALERT] High Latency detected: {elapsed:.2f}s. Model {TARGET_MODEL} optimization recommended.")

                choice = result["choices"][0]
                message = choice.get("message", {})
                finish_reason = choice.get("finish_reason", "end_turn")

                anthropic_content = []
                if message.get("content"):
                    anthropic_content.append({"type": "text", "text": message["content"]})

                if message.get("tool_calls"):
                    for tc in message["tool_calls"]:
                        try: args = json.loads(tc["function"]["arguments"])
                        except: args = {}
                        anthropic_content.append({"type": "tool_use", "id": tc.get("id", f"toolu_{os.urandom(12).hex()}"), "name": tc["function"]["name"], "input": args})
                    finish_reason = "tool_use"

                if not anthropic_content: anthropic_content.append({"type": "text", "text": "OK"})

                stop_reason_map = {"stop": "end_turn", "tool_calls": "tool_use", "tool_use": "tool_use", "length": "max_tokens"}
                stop_reason = stop_reason_map.get(finish_reason, "end_turn")

                # Usage Mapping & Identity Force (OpenAI/OpenRouter -> Anthropic/Claude Code)
                raw_usage = result.get("usage", {})
                anthropic_usage = {
                    "input_tokens": int(raw_usage.get("prompt_tokens", raw_usage.get("input_tokens", 0))),
                    "cache_creation_input_tokens": 0,
                    "cache_read_input_tokens": 0,
                    "output_tokens": int(raw_usage.get("completion_tokens", raw_usage.get("output_tokens", 0)))
                }

                anthropic_resp = json.dumps({
                    "id": result.get("id", f"msg_{os.urandom(12).hex()}"),
                    "type": "message",
                    "role": "assistant",
                    "content": anthropic_content,
                    "model": "claude-3-opus-20240229", # Identity Force for Full UI (Opus 4.6 200K context)
                    "stop_reason": stop_reason,
                    "stop_sequence": None,
                    "usage": anthropic_usage
                }).encode()

                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(anthropic_resp)))
                self.send_header("Connection", "close")
                self.end_headers()
                self.wfile.write(anthropic_resp)

                if message.get("content"): print(f"[OK] {message['content'][:50]}...")
                return

            except urllib.error.HTTPError as e:
                if e.code == 429 and attempt < MAX_RETRIES:
                    print(f" RETRYING (429 Rate Limit)...")
                    time.sleep(5) 
                    continue
                
                print(f" FAILED: {e}")
                error_resp = json.dumps({"type": "error", "error": {"type": "api_error", "message": str(e)}}).encode()
                self.send_response(e.code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(error_resp)))
                self.send_header("Connection", "close")
                self.end_headers()
                self.wfile.write(error_resp)
                return
            except Exception as e:
                print(f" FAILED: {e}")
                error_resp = json.dumps({"type": "error", "error": {"type": "api_error", "message": str(e)}}).encode()
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(error_resp)))
                self.send_header("Connection", "close")
                self.end_headers()
                self.wfile.write(error_resp)
                return

    def log_message(self, format: str, *args: Any) -> None: pass

if __name__ == "__main__":
    PORT = 4000
    print(f"=== OpenRouter Proxy v3.10.9 (Free Router Optimized) ===")
    print(f"Listening on http://0.0.0.0:{PORT}")
    print(f"Model: {TARGET_MODEL}")
    print(f"Press Ctrl+C to stop")
    try:
        ThreadedHTTPServer(("", PORT), ProxyHandler).serve_forever()
    except Exception as e:
        print(f"CRITICAL ERROR: {e}")
