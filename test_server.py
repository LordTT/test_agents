"""
Tests for OpenHands Server API endpoints
"""

import unittest
import json
import tempfile
import os
from unittest.mock import patch, MagicMock
from server import OpenHandsRequestHandler
from agent import OpenHandsAgent, create_agent


class TestOpenHandsServer(unittest.TestCase):
    """Test cases for OpenHands server API endpoints."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        # Create a mock request handler
        self.handler = OpenHandsRequestHandler(
            MagicMock(), 
            MagicMock(), 
            MagicMock()
        )
        
    def test_configure_endpoint_success(self):
        """Test successful agent configuration via /configure endpoint."""
        # Mock the POST data
        test_data = {
            'name': 'TestAgent',
            'model': 'gpt-4',
            'maxTokens': 1000
        }
        
        # Mock the request
        self.handler.rfile = MagicMock()
        self.handler.rfile.read.return_value = json.dumps(test_data).encode('utf-8')
        self.handler.headers = {'Content-Length': str(len(json.dumps(test_data)))}
        self.handler.path = '/configure'
        
        # Mock the response writing
        self.handler.wfile = MagicMock()
        
        # Call the POST handler
        self.handler.do_POST()
        
        # Check that response was written
        self.handler.wfile.write.assert_called_once()
        
    def test_execute_endpoint_without_agent(self):
        """Test task execution when no agent is configured."""
        # Mock the POST data
        test_data = {
            'task': 'test task'
        }
        
        # Mock the request
        self.handler.rfile = MagicMock()
        self.handler.rfile.read.return_value = json.dumps(test_data).encode('utf-8')
        self.handler.headers = {'Content-Length': str(len(json.dumps(test_data)))}
        self.handler.path = '/execute'
        
        # Mock the response writing
        self.handler.wfile = MagicMock()
        
        # Call the POST handler
        self.handler.do_POST()
        
        # Should return error response
        self.handler.wfile.write.assert_called_once()
        
    def test_execute_endpoint_with_agent(self):
        """Test task execution when agent is configured."""
        # Mock the POST data
        test_data = {
            'task': 'test task'
        }
        
        # Mock the request
        self.handler.rfile = MagicMock()
        self.handler.rfile.read.return_value = json.dumps(test_data).encode('utf-8')
        self.handler.headers = {'Content-Length': str(len(json.dumps(test_data)))}
        self.handler.path = '/execute'
        
        # Mock the response writing
        self.handler.wfile = MagicMock()
        
        # Mock the agent
        with patch('server.agent', create_agent({'name': 'TestAgent'})):
            # Call the POST handler
            self.handler.do_POST()
            
            # Should succeed
            self.handler.wfile.write.assert_called_once()


if __name__ == '__main__':
    unittest.main()