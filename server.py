#!/usr/bin/env python3
"""
Simple CTF flag server using http.server module.
Returns a flag in JSON format for any endpoint starting with /flag.
"""

from datetime import datetime
import json
import http.server
import socketserver
from urllib.parse import urlparse

class FlagHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        """Handle GET requests"""
        self.handle_request()
    
    def do_POST(self):
        """Handle POST requests"""
        self.handle_request()
    
    def do_PUT(self):
        """Handle PUT requests"""
        self.handle_request()
    
    def do_DELETE(self):
        """Handle DELETE requests"""
        self.handle_request()
    
    def do_HEAD(self):
        """Handle HEAD requests"""
        self.handle_request()
    
    def do_OPTIONS(self):
        """Handle OPTIONS requests"""
        self.handle_request()
    
    def handle_request(self):
        """Handle all HTTP requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # Check if the path starts with /flag
        if path.startswith('/flag'):
            # Current date in YYYY-MM-DD format
            current_date = datetime.now().strftime('%Y-%m-%d')
            # Create response data
            response_data = {
                "flag": f"CTF{{ssrf_flag_server_{current_date}}}",
                "message": "Congratulations! You found the flag!",
                "request_headers": dict(self.headers),
                "request_path": path,
                "request_method": self.command
            }
            
            # Send response
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, HEAD, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', '*')
            self.end_headers()
            
            # Send JSON response
            response_json = json.dumps(response_data, indent=2)
            self.wfile.write(response_json.encode('utf-8'))
        else:
            # Return 404 for non-flag endpoints
            self.send_response(404)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'404 - Not Found. Try /flag or /flag/something')

def run_server(port=8000):
    """Run the server on the specified port"""
    with socketserver.TCPServer(("", port), FlagHandler) as httpd:
        print(f"CTF Flag Server running on port {port}")
        print(f"Try: http://localhost:{port}/flag")
        print(f"Or: http://localhost:{port}/flag/anything")
        print("Press Ctrl+C to stop the server")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

if __name__ == "__main__":
    import sys
    port = 8000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print("Invalid port number. Using default port 8000.")
    
    run_server(port)
