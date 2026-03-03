#!/usr/bin/env python3
"""
Integration tests for OpenHands SDK UI functionality
"""

import unittest
import subprocess
import sys
import time
import requests
import threading
import json
from app import app, agents


class TestUIIntegration(unittest.TestCase):
    """Integration tests for UI functionality."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures before all tests."""
        cls.app_context = app.app_context()
        cls.app_context.push()
        
        # Clear agents for clean testing
        global agents
        agents.clear()
        
        # Start Flask app in test mode
        cls.server_process = subprocess.Popen([
            sys.executable, '-c', 
            '''
from app import app
app.run(debug=False, host="127.0.0.1", port=5001)
            '''
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait for server to start
        time.sleep(2)
    
    @classmethod
    def tearDownClass(cls):
        """Clean up after all tests."""
        cls.server_process.terminate()
        cls.app_context.pop()
    
    def setUp(self):
        """Set up test fixtures before each test."""
        global agents
        agents.clear()
    
    def test_full_ui_workflow(self):
        """Test complete UI workflow: create agent -> execute task -> get status."""
        # Test 1: Create agent
        agent_config = {
            'name': 'IntegrationTestAgent',
            'model': 'gpt-4',
            'max_tokens': 1000
        }
        
        response = requests.post('http://127.0.0.1:5001/api/agents', 
                               json={'config': agent_config})
        self.assertEqual(response.status_code, 201)
        data = response.json()
        agent_id = data['id']
        self.assertIn('id', data)
        self.assertEqual(data['agent']['name'], 'IntegrationTestAgent')
        
        # Test 2: Get agent status
        response = requests.get(f'http://127.0.0.1:5001/api/agents/{agent_id}')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['name'], 'IntegrationTestAgent')
        self.assertEqual(data['status'], 'active')
        
        # Test 3: Execute task
        response = requests.post(f'http://127.0.0.1:5001/api/agents/{agent_id}/execute',
                               json={'task': 'Test integration task'})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['task'], 'Test integration task')
        self.assertEqual(data['status'], 'completed')
        self.assertIn('Test integration task', data['result'])
        
        # Test 4: List all agents
        response = requests.get('http://127.0.0.1:5001/api/agents')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data['agents']), 1)
        self.assertEqual(data['agents'][0]['name'], 'IntegrationTestAgent')
    
    def test_multiple_agents_workflow(self):
        """Test workflow with multiple agents."""
        # Create first agent
        agent1_config = {'name': 'Agent1', 'model': 'gpt-3.5'}
        response1 = requests.post('http://127.0.0.1:5001/api/agents', 
                                json={'config': agent1_config})
        self.assertEqual(response1.status_code, 201)
        agent1_id = response1.json()['id']
        
        # Create second agent
        agent2_config = {'name': 'Agent2', 'model': 'gpt-4'}
        response2 = requests.post('http://127.0.0.1:5001/api/agents', 
                                json={'config': agent2_config})
        self.assertEqual(response2.status_code, 201)
        agent2_id = response2.json()['id']
        
        # Verify both agents exist
        response = requests.get('http://127.0.0.1:5001/api/agents')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data['agents']), 2)
        
        # Execute tasks on both agents
        response1 = requests.post(f'http://127.0.0.1:5001/api/agents/{agent1_id}/execute',
                                json={'task': 'Task for Agent1'})
        self.assertEqual(response1.status_code, 200)
        
        response2 = requests.post(f'http://127.0.0.1:5001/api/agents/{agent2_id}/execute',
                                json={'task': 'Task for Agent2'})
        self.assertEqual(response2.status_code, 200)
        
        # Verify both tasks completed
        result1 = response1.json()
        result2 = response2.json()
        self.assertEqual(result1['task'], 'Task for Agent1')
        self.assertEqual(result2['task'], 'Task for Agent2')


def main():
    """Run the integration tests."""
    print("Running OpenHands SDK UI Integration Tests")
    print("=" * 50)
    
    # Run tests
    unittest.main(verbosity=2)


if __name__ == '__main__':
    main()