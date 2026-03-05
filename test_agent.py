"""
Tests for OpenHands Agent
"""

import unittest
from agent import OpenHandsAgent, create_agent


class TestOpenHandsAgent(unittest.TestCase):
    """Test cases for OpenHandsAgent."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.agent = create_agent({'name': 'TestAgent'})
    
    def test_agent_creation(self):
        """Test that agent is created correctly."""
        self.assertEqual(self.agent.name, 'TestAgent')
        
    def test_agent_execution(self):
        """Test that agent can execute tasks."""
        result = self.agent.execute("test task")
        self.assertEqual(result['status'], 'completed')
        self.assertIn('test task', result['result'])
        
    def test_agent_status(self):
        """Test that agent returns correct status."""
        status = self.agent.get_status()
        self.assertEqual(status['name'], 'TestAgent')
        self.assertEqual(status['status'], 'active')
        
    def test_agent_with_different_config(self):
        """Test agent creation with different configurations."""
        agent2 = create_agent({
            'name': 'AnotherAgent',
            'model': 'gpt-3.5-turbo',
            'max_tokens': 500
        })
        self.assertEqual(agent2.name, 'AnotherAgent')
        self.assertEqual(agent2.config['model'], 'gpt-3.5-turbo')
        self.assertEqual(agent2.config['max_tokens'], 500)
        
    def test_agent_execute_empty_task(self):
        """Test agent execution with empty task."""
        result = self.agent.execute("")
        self.assertEqual(result['status'], 'completed')
        self.assertIn('', result['result'])


if __name__ == '__main__':
    # Run tests when script is executed directly
    unittest.main()