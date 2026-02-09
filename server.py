#!/usr/bin/env python3
import http.server
import socketserver
import os
from pathlib import Path

# Change to current script directory
os.chdir(Path(__file__).parent)

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Disable caching for HTML files
        if self.path.endswith('.html'):
            self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()
    
    def do_GET(self):
        # Handle favicon.ico silently
        if self.path == '/favicon.ico':
            self.send_response(204)
            self.end_headers()
            return
        super().do_GET()

PORT = 8080
Handler = MyHTTPRequestHandler

# Force IPv4
socketserver.TCPServer.allow_reuse_address = True
httpd = socketserver.TCPServer(("127.0.0.1", PORT), Handler)

url = f"http://localhost:{PORT}"
print(f"\n✓ Server running at {url}")
print(f"✓ Serving files from: {os.getcwd()}")
print(f"✓ Files: index.html, model.glb")
print(f"✓ Press Ctrl+C to stop\n")

try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\n✓ Server stopped")
    httpd.server_close()

