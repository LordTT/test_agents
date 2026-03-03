"""
Unit tests for web API endpoints
"""

import unittest
from unittest.mock import patch, MagicMock
import json
from web.app import app
from agent import OpenHandsAgent


class TestWebAPI(unittest.TestCase):
    """Test cases for web API endpoints."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.app = app.test_client()
        self.app_context = app.app_context()
        self.app_context.push()
        
    def tearDown(self):
        """Clean up after each test method."""
        self.app_context.pop()
        
    def test_index_route(self):
        """Test that the index route returns the correct page."""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'OpenHands SDK', response.data)
        
    def test_create_agent_post(self):
        """Test POST /api/agent endpoint."""
        # Test with valid configuration
        config_data = {
            'config': {
                'name': 'TestAgent',
                'model': 'gpt-4'
            }
        }
        
        response = self.app.post('/api/agent',
                                data=json.dumps(config_data),
                                content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'success')
        self.assertIn('agent_id', data)
        self.assertEqual(data['agent_name'], 'TestAgent')
        # Verify that agent_id is a UUID-like string
        self.assertTrue(len(data['agent_id']) > 10)  # UUIDs are reasonably long
        
    def test_create_agent_post_without_config(self):
        """Test POST /api/agent endpoint without configuration."""
        response = self.app.post('/api/agent',
                                data=json.dumps({}),
                                content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'success')
        self.assertIn('agent_id', data)
        # Default name should be 'OpenHandsAgent'
        self.assertEqual(data['agent_name'], 'OpenHandsAgent')
        
    def test_execute_task_post(self):
        """Test POST /api/agent/<agent_id>/execute endpoint."""
        # First create an agent to get an ID
        config_data = {
            'config': {
                'name': 'TestAgent',
                'model': 'gpt-4'
            }
        }
        
        create_response = self.app.post('/api/agent',
                                       data=json.dumps(config_data),
                                       content_type='application/json')
        
        self.assertEqual(create_response.status_code, 200)
        create_data = json.loads(create_response.data)
        agent_id = create_data['agent_id']
        
        # Now test executing a task with the created agent
        task_data = {
            'task': 'Test task execution'
        }
        
        response = self.app.post(f'/api/agent/{agent_id}/execute',
                                data=json.dumps(task_data),
                                content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'success')
        self.assertIn('result', data)
        self.assertIn('Test task execution', data['result']['result'])
        
    def test_execute_task_post_nonexistent_agent(self):
        """Test POST /api/agent/<agent_id>/execute with nonexistent agent."""
        task_data = {
            'task': 'Test task execution'
        }
        
        response = self.app.post('/api/agent/nonexistent-agent-id/execute',
                                data=json.dumps(task_data),
                                content_type='application/json')
        
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'error')
        
    def test_execute_task_post_empty_task(self):
        """Test POST /api/agent/<agent_id>/execute with empty task."""
        # First create an agent to get an ID
        config_data = {
            'config': {
                'name': 'TestAgent',
                'model': 'gpt-4'
            }
        }
        
        create_response = self.app.post('/api/agent',
                                       data=json.dumps(config_data),
                                       content_type='application/json')
        
        self.assertEqual(create_response.status_code, 200)
        create_data = json.loads(create_response.data)
        agent_id = create_data['agent_id']
        
        task_data = {
            'task': ''
        }
        
        response = self.app.post(f'/api/agent/{agent_id}/execute',
                                data=json.dumps(task_data),
                                content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'success')
        self.assertIn('result', data)
        
    def test_execute_task_post_missing_task(self):
        """Test POST /api/agent/<agent_id>/execute with missing task."""
        # First create an agent to get an ID
        config_data = {
            'config': {
                'name': 'TestAgent',
                'model': 'gpt-4'
            }
        }
        
        create_response = self.app.post('/api/agent',
                                       data=json.dumps(config_data),
                                       content_type='application/json')
        
        self.assertEqual(create_response.status_code, 200)
        create_data = json.loads(create_response.data)
        agent_id = create_data['agent_id']
        
        response = self.app.post(f'/api/agent/{agent_id}/execute',
                                data=json.dumps({}),
                                content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'success')
        self.assertIn('result', data)


if __name__ == '__main__':
    unittest.main()