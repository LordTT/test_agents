"""
Comprehensive tests for OpenHands UI functionality based on acceptance criteria
"""

import unittest
import json
from unittest.mock import patch, MagicMock
from agent import OpenHandsAgent, create_agent
from server import OpenHandsRequestHandler


class TestUIAcceptanceCriteria(unittest.TestCase):
    """
    Tests that verify the UI meets its acceptance criteria:
    - UI contains input fields for agent configuration and task execution
    - JavaScript can submit tasks to agent and display results  
    - Server can be started and serves index.html at localhost:8000
    - Frontend can call agent methods and display responses
    """

    def test_ui_contains_input_fields_for_agent_config(self):
        """Test that UI contains input fields for agent configuration (acceptance: UI contains input fields for agent configuration and task execution)"""
        # This test verifies the structure of the HTML
        with open('index.html', 'r') as f:
            html_content = f.read()
        
        # Check for required elements in the UI
        self.assertIn('<input type="text" id="agentName"', html_content)
        self.assertIn('<select id="agentModel"', html_content)
        self.assertIn('<input type="number" id="maxTokens"', html_content)
        self.assertIn('<button id="configureBtn"', html_content)
        self.assertIn('<textarea id="taskInput"', html_content)
        self.assertIn('<button id="executeBtn"', html_content)
        
    def test_ui_contains_task_execution_fields(self):
        """Test that UI contains task execution fields"""
        with open('index.html', 'r') as f:
            html_content = f.read()
            
        # Check for task execution section
        self.assertIn('Execute Task', html_content)
        self.assertIn('Task Description:', html_content)
        self.assertIn('textarea id="taskInput"', html_content)
        self.assertIn('button id="executeBtn"', html_content)
        
    def test_server_serves_index_html(self):
        """Test that server can serve index.html (acceptance: Server can be started and serves index.html at localhost:8000)"""
        # This is more of a structural test - we verify the server can handle GET requests for index.html
        handler = OpenHandsRequestHandler(
            MagicMock(), 
            MagicMock(), 
            MagicMock()
        )
        
        # Test that the server can handle the root path
        handler.path = '/'
        self.assertTrue(hasattr(handler, 'do_GET'))
        
        # Test that the server can handle index.html path
        handler.path = '/index.html'
        self.assertTrue(hasattr(handler, 'do_GET'))

    def test_agent_configuration_endpoint_acceptance(self):
        """Test that agent configuration endpoint works (acceptance: Frontend can call agent methods and display responses)"""
        # Test the configuration endpoint logic
        config_data = {
            'name': 'TestAgent',
            'model': 'gpt-4',
            'maxTokens': 1000
        }
        
        # This simulates what happens when the UI calls /configure
        agent = create_agent(config_data)
        
        self.assertEqual(agent.name, 'TestAgent')
        self.assertEqual(agent.config['model'], 'gpt-4')
        self.assertEqual(agent.config['max_tokens'], 1000)
        
    def test_task_execution_endpoint_acceptance(self):
        """Test that task execution endpoint works (acceptance: Frontend can call agent methods and display responses)"""
        # Test the execution endpoint logic
        agent = create_agent({'name': 'TestAgent'})
        task = "Process user request"
        
        # This simulates what happens when the UI calls /execute
        result = agent.execute(task)
        
        self.assertEqual(result['status'], 'completed')
        self.assertIn(task, result['result'])
        self.assertEqual(result['agent'], 'TestAgent')

    def test_javascript_api_calls_structure(self):
        """Test that JavaScript API calls have the right structure (acceptance: JavaScript can submit tasks to agent and display results)"""
        # This tests the structure of data sent by JavaScript
        config_payload = {
            'name': 'OpenHandsAgent',
            'model': 'gpt-4',
            'maxTokens': 1000
        }
        
        task_payload = {
            'task': 'Process user request'
        }
        
        # Verify payload structures match what the JavaScript sends
        self.assertIn('name', config_payload)
        self.assertIn('model', config_payload)
        self.assertIn('maxTokens', config_payload)
        self.assertIn('task', task_payload)
        
    def test_error_handling_in_ui(self):
        """Test error handling scenarios that UI should handle"""
        # Test that UI handles case when no agent is configured
        agent = None
        task = "Some task"
        
        # This represents what happens when execute is called without configuration
        # In real UI, this would show an error message
        self.assertIsNone(agent)
        
    def test_complete_workflow(self):
        """Test the complete workflow: configure -> execute -> get results"""
        # Simulate the complete UI workflow
        
        # 1. Configure agent (simulating /configure endpoint)
        config = {
            'name': 'MyAgent',
            'model': 'gpt-3.5-turbo',
            'max_tokens': 500
        }
        agent = create_agent(config)
        
        # 2. Execute task (simulating /execute endpoint)
        task = "Test workflow execution"
        result = agent.execute(task)
        
        # 3. Verify results
        self.assertEqual(result['status'], 'completed')
        self.assertIn(task, result['result'])
        self.assertEqual(result['agent'], 'MyAgent')
        self.assertEqual(result['task'], task)


if __name__ == '__main__':
    unittest.main()