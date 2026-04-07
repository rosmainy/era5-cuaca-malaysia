"""
OpenRouter Proxy v3 (with Tool Use)
Converts Anthropic-style requests to OpenAI-style for OpenRouter.
"""

import json
import os
import ssl
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any, Dict, List

TARGET_MODEL = "qwen/qwen3.6-plus:free"


class ProxyHandler(BaseHTTPRequestHandler):
    """Handler for OpenRouter proxy requests."""

    def do_POST(self) -> None:
        """Handle POST requests by converting Anthropic format to OpenAI and back."""
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))

        model_requested = body.get("model", "")
        print(f"[REQ] {model_requested} -> {TARGET_MODEL}")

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
                continue

            if isinstance(content, list):
                text_parts = []
                tool_calls = []
                tool_results = []

                for block in content:
                    block_type = block.get("type", "")

                    if block_type == "text":
                        text_parts.append(block.get("text", ""))

                    elif block_type == "tool_use":
                        tool_calls.append({
                            "id": block.get("id", ""),
                            "type": "function",
                            "function": {
                                "name": block.get("name", ""),
                                "arguments": json.dumps(block.get("input", {}))
                            }
                        })

                    elif block_type == "tool_result":
                        result_content = block.get("content", "")
                        if isinstance(result_content, list):
                            result_content = " ".join(
                                b.get("text", "") for b in result_content
                                if b.get("type") == "text"
                            )
                        tool_results.append({
                            "role": "tool",
                            "tool_call_id": block.get("tool_use_id", ""),
                            "content": str(result_content)
                        })

                if tool_calls:
                    openai_messages.append({
                        "role": "assistant",
                        "content": " ".join(text_parts) if text_parts else None,
                        "tool_calls": tool_calls
                    })
                elif tool_results:
                    for tr in tool_results:
                        openai_messages.append(tr)
                elif text_parts:
                    openai_messages.append({"role": role, "content": " ".join(text_parts)})

        system_msg = body.get("system", "")
        if isinstance(system_msg, list):
            system_msg = " ".join(s.get("text", "") for s in system_msg if isinstance(s, dict))
        if system_msg:
            openai_messages.insert(0, {"role": "system", "content": system_msg})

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

        req = urllib.request.Request(
            "https://openrouter.ai/api/v1/chat/completions",
            data=json.dumps(openai_body).encode(),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/falaktech", # OpenRouter requirement
                "X-Title": "FalakTech-Agent",
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            }
        )

        try:
            ctx = ssl.create_default_context()
            resp = urllib.request.urlopen(req, context=ctx, timeout=120)
            result = json.loads(resp.read())

            choice = result["choices"][0]
            message = choice.get("message", {})
            finish_reason = choice.get("finish_reason", "end_turn")

            anthropic_content = []

            if message.get("content"):
                anthropic_content.append({
                    "type": "text",
                    "text": message["content"]
                })

            if message.get("tool_calls"):
                for tc in message["tool_calls"]:
                    try:
                        args = json.loads(tc["function"]["arguments"])
                    except Exception:
                        args = {}
                    anthropic_content.append({
                        "type": "tool_use",
                        "id": tc.get("id", f"toolu_{os.urandom(12).hex()}"),
                        "name": tc["function"]["name"],
                        "input": args
                    })
                finish_reason = "tool_use"

            if not anthropic_content:
                anthropic_content.append({"type": "text", "text": "OK"})

            stop_reason_map = {
                "stop": "end_turn",
                "tool_calls": "tool_use",
                "tool_use": "tool_use",
                "length": "max_tokens",
            }
            stop_reason = stop_reason_map.get(finish_reason, "end_turn")

            anthropic_resp = json.dumps({
                "id": result.get("id", f"msg_{os.urandom(12).hex()}"),
                "type": "message",
                "role": "assistant",
                "content": anthropic_content,
                "model": model_requested,
                "stop_reason": stop_reason,
                "stop_sequence": None,
                "usage": {
                    "input_tokens": result.get("usage", {}).get("prompt_tokens", 100),
                    "output_tokens": result.get("usage", {}).get("completion_tokens", 200),
                    "cache_creation_input_tokens": 0,
                    "cache_read_input_tokens": 0,
                }
            }).encode()

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(anthropic_resp)

            if message.get("tool_calls"):
                tools_used = [tc["function"]["name"] for tc in message["tool_calls"]]
                print(f"[TOOL] {', '.join(tools_used)}")
            elif message.get("content"):
                print(f"[OK] {message['content'][:100]}...")

        except Exception as e:
            import traceback
            traceback.print_exc()
            error_resp = json.dumps({
                "type": "error",
                "error": {"type": "api_error", "message": str(e)}
            }).encode()
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(error_resp)
            print(f"[ERROR] {e}")

    def log_message(self, format: str, *args: Any) -> None:
        """Silence default logging."""
        pass


if __name__ == "__main__":
    PORT = 4000
    print(f"=== OpenRouter Proxy v3 (with Tool Use) ===")
    print(f"Listening on http://localhost:{PORT}")
    print(f"Model: {TARGET_MODEL}")
    print(f"Tool Use: ENABLED")
    print(f"Press Ctrl+C to stop")
    HTTPServer(("localhost", PORT), ProxyHandler).serve_forever()
