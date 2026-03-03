"""
Unit tests for OpenHands SDK API endpoints
"""

import unittest
from unittest.mock import patch, MagicMock
import json
from app import app, agents


class TestAPIEndpoints(unittest.TestCase):
    """Test cases for API endpoints."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.app = app.test_client()
        self.app_context = app.app_context()
        self.app_context.push()
        
        # Clear agents for clean testing
        global agents
        agents.clear()
    
    def tearDown(self):
        """Clean up after each test."""
        self.app_context.pop()
    
    def test_health_check(self):
        """Test health check endpoint."""
        response = self.app.get('/api/health')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'healthy')
    
    def test_create_agent_success(self):
        """Test successful agent creation."""
        agent_config = {
            'name': 'TestAgent',
            'model': 'gpt-4',
            'max_tokens': 1000
        }
        
        response = self.app.post('/api/agents',
                                data=json.dumps({'config': agent_config}),
                                content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertIn('id', data)
        self.assertIn('agent', data)
        self.assertEqual(data['agent']['name'], 'TestAgent')
        self.assertEqual(len(agents), 1)
    
    def test_create_agent_missing_config(self):
        """Test agent creation with missing config."""
        response = self.app.post('/api/agents',
                                data=json.dumps({}),
                                content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_get_agents_empty(self):
        """Test getting agents when none exist."""
        response = self.app.get('/api/agents')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('agents', data)
        self.assertEqual(len(data['agents']), 0)
    
    def test_get_agents_with_agents(self):
        """Test getting agents when some exist."""
        # Create an agent first
        agent_config = {'name': 'TestAgent'}
        self.app.post('/api/agents',
                     data=json.dumps({'config': agent_config}),
                     content_type='application/json')
        
        response = self.app.get('/api/agents')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('agents', data)
        self.assertEqual(len(data['agents']), 1)
        self.assertEqual(data['agents'][0]['name'], 'TestAgent')
    
    def test_execute_task_success(self):
        """Test successful task execution."""
        # Create an agent first
        agent_config = {'name': 'TestAgent'}
        create_response = self.app.post('/api/agents',
                                       data=json.dumps({'config': agent_config}),
                                       content_type='application/json')
        agent_id = json.loads(create_response.data)['id']
        
        # Execute task
        task_data = {'task': 'Test task execution'}
        response = self.app.post(f'/api/agents/{agent_id}/execute',
                               data=json.dumps(task_data),
                               content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('task', data)
        self.assertIn('result', data)
        self.assertEqual(data['task'], 'Test task execution')
    
    def test_execute_task_agent_not_found(self):
        """Test task execution on non-existent agent."""
        task_data = {'task': 'Test task'}
        response = self.app.post('/api/agents/nonexistent/execute',
                               data=json.dumps(task_data),
                               content_type='application/json')
        
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_get_agent_status_success(self):
        """Test successful agent status retrieval."""
        # Create an agent first
        agent_config = {'name': 'TestAgent'}
        create_response = self.app.post('/api/agents',
                                       data=json.dumps({'config': agent_config}),
                                       content_type='application/json')
        agent_id = json.loads(create_response.data)['id']
        
        response = self.app.get(f'/api/agents/{agent_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['name'], 'TestAgent')
    
    def test_get_agent_status_not_found(self):
        """Test agent status retrieval for non-existent agent."""
        response = self.app.get('/api/agents/nonexistent')
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn('error', data)


if __name__ == '__main__':
    unittest.main()