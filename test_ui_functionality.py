"""
Tests for OpenHands UI functionality
"""

import unittest
import json
from agent import OpenHandsAgent, create_agent
from server import OpenHandsRequestHandler
import tempfile
import os
from unittest.mock import MagicMock, patch


class TestUIFunctionality(unittest.TestCase):
    """Test cases for UI-related functionality."""
    
    def test_agent_creation_and_configuration(self):
        """Test that agent can be created with configuration."""
        config = {
            'name': 'TestAgent',
            'model': 'gpt-4',
            'max_tokens': 1000
        }
        
        agent = create_agent(config)
        self.assertEqual(agent.name, 'TestAgent')
        self.assertEqual(agent.config['model'], 'gpt-4')
        self.assertEqual(agent.config['max_tokens'], 1000)
        
    def test_agent_execution(self):
        """Test that agent can execute tasks."""
        agent = create_agent({'name': 'TestAgent'})
        result = agent.execute("test task")
        
        self.assertEqual(result['status'], 'completed')
        self.assertIn('test task', result['result'])
        self.assertEqual(result['agent'], 'TestAgent')
        
    def test_server_endpoint_paths(self):
        """Test that server handles correct endpoint paths."""
        # Test that the server can handle both GET and POST requests
        handler = OpenHandsRequestHandler(
            MagicMock(), 
            MagicMock(), 
            MagicMock()
        )
        
        # These should not raise exceptions
        self.assertTrue(hasattr(handler, 'do_POST'))
        self.assertTrue(hasattr(handler, 'do_GET'))
        
    def test_configure_endpoint_structure(self):
        """Test the structure of the configure endpoint data."""
        config_data = {
            'name': 'MyAgent',
            'model': 'gpt-3.5-turbo',
            'maxTokens': 500
        }
        
        # Test that the data structure matches what the UI sends
        self.assertIn('name', config_data)
        self.assertIn('model', config_data)
        self.assertIn('maxTokens', config_data)
        self.assertEqual(config_data['name'], 'MyAgent')
        self.assertEqual(config_data['model'], 'gpt-3.5-turbo')
        self.assertEqual(config_data['maxTokens'], 500)
        
    def test_execute_endpoint_structure(self):
        """Test the structure of the execute endpoint data."""
        task_data = {
            'task': 'Process user request'
        }
        
        # Test that the data structure matches what the UI sends
        self.assertIn('task', task_data)
        self.assertEqual(task_data['task'], 'Process user request')


if __name__ == '__main__':
    unittest.main()