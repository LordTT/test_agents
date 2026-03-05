#!/usr/bin/env python3
"""
Simple HTTP server to serve the OpenHands UI with API endpoints

This module implements a simple HTTP server that serves the OpenHands web UI
and provides API endpoints for agent configuration and task execution.
"""

import http.server
import socketserver
import os
import json
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from agent import OpenHandsAgent, create_agent

# Set the port
PORT = 8000

# Get the directory of this script
script_dir = Path(__file__).parent.absolute()

# Global agent instance
agent = None

class OpenHandsRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom HTTP request handler for OpenHands API endpoints."""
    
    def do_POST(self):
        """Handle POST requests for API endpoints.
        
        Supported endpoints:
        - /configure: Configure the agent with provided settings
        - /execute: Execute a task using the configured agent
        
        Returns:
            JSON response with success/error information
        """
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # Read the request body
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            if path == '/configure':
                # Handle agent configuration
                data = json.loads(post_data.decode('utf-8'))
                global agent
                agent = create_agent({
                    'name': data.get('name', 'OpenHandsAgent'),
                    'model': data.get('model', 'gpt-4'),
                    'max_tokens': data.get('maxTokens', 1000)
                })
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = {'status': 'success', 'message': 'Agent configured'}
                self.wfile.write(json.dumps(response).encode())
                
            elif path == '/execute':
                # Handle task execution
                if agent is None:
                    self.send_response(400)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    response = {'error': 'Agent not configured. Please configure first.'}
                    self.wfile.write(json.dumps(response).encode())
                    return
                
                data = json.loads(post_data.decode('utf-8'))
                task = data.get('task', '')
                
                if not task:
                    self.send_response(400)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    response = {'error': 'No task provided'}
                    self.wfile.write(json.dumps(response).encode())
                    return
                
                # Execute the task using the agent
                result = agent.execute(task)
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(result).encode())
                
            else:
                # For unknown endpoints, return 404
                self.send_response(404)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = {'error': 'Endpoint not found'}
                self.wfile.write(json.dumps(response).encode())
                
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {'error': str(e)}
            self.wfile.write(json.dumps(response).encode())

    def do_GET(self):
        """Handle GET requests.
        
        Serves:
        - Static files (index.html, CSS, JS)
        - The main index.html page at root path
        """
        # Serve static files normally
        if self.path == '/' or self.path == '/index.html':
            # Set content type to HTML
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            
            # Read and serve the index.html file
            index_file = script_dir / 'index.html'
            if index_file.exists():
                with open(index_file, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_error(404, "File not found")
        else:
            # For other routes, fall back to default behavior
            super().do_GET()

# Create a handler to serve files from the current directory
Handler = OpenHandsRequestHandler
Handler.directory = script_dir

print(f"Starting server on port {PORT}")
print(f"Serving files from: {script_dir}")
print("Access the UI at: http://localhost:8000")

# Start the server
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Server running at http://localhost:{PORT}/")
    httpd.serve_forever()