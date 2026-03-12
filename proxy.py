from http.server import HTTPServer, BaseHTTPRequestHandler
import json, urllib.request, ssl, os

TARGET_MODEL = "stepfun/step-3.5-flash:free"

class ProxyHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))
        
        print(f"[REQ] Got request for model: {body.get('model','?')}")
        print(f"[REQ] Swapping to: {TARGET_MODEL}")
        
        openai_body = json.dumps({
            "model": TARGET_MODEL,
            "messages": body.get("messages", []),
            "max_tokens": body.get("max_tokens", 4096),
            "stream": False,
        }).encode()
        
        api_key = os.environ.get("REAL_API_KEY", "")
        
        req = urllib.request.Request(
            "https://openrouter.ai/api/v1/chat/completions",
            data=openai_body,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            }
        )
        
        try:
            ctx = ssl.create_default_context()
            resp = urllib.request.urlopen(req, context=ctx)
            result = json.loads(resp.read())
            
            content = result["choices"][0]["message"]["content"]
            
            anthropic_resp = json.dumps({
                "id": result.get("id", "msg_001"),
                "type": "message",
                "role": "assistant",
                "content": [{"type": "text", "text": content}],
                "model": body.get("model", "claude-sonnet-4-20250514"),
                "stop_reason": "end_turn",
                "usage": {"input_tokens": 100, "output_tokens": 200}
            }).encode()
            
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(anthropic_resp)
            print(f"[OK] {content[:100]}...")
            
        except Exception as e:
            error_resp = json.dumps({"error": str(e)}).encode()
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(error_resp)
            print(f"[ERROR] {e}")
    
    def log_message(self, format, *args):
        pass

port = 4000
print(f"=== OpenRouter Proxy v2 ===")
print(f"Listening on http://localhost:{port}")
print(f"All requests -> {TARGET_MODEL}")
print(f"Press Ctrl+C to stop")
HTTPServer(("localhost", port), ProxyHandler).serve_forever()
