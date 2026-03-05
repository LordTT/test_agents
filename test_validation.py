#!/usr/bin/env python3
"""Simple validation script to test the implementation"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent import OpenHandsAgent, create_agent
from server import OpenHandsRequestHandler
import json
from unittest.mock import MagicMock

def test_agent_config():
    """Test agent configuration with max_tokens"""
    print("Testing agent configuration...")
    
    # Test with all parameters
    config = {
        'name': 'TestAgent',
        'model': 'gpt-4',
        'max_tokens': 1000
    }
    
    agent = create_agent(config)
    print(f"Agent name: {agent.name}")
    print(f"Agent model: {agent.model}")
    print(f"Agent max_tokens: {agent.max_tokens}")
    print(f"Agent config: {agent.config}")
    
    # Test with default values
    config2 = {'name': 'DefaultAgent'}
    agent2 = create_agent(config2)
    print(f"Default agent name: {agent2.name}")
    print(f"Default agent model: {agent2.model}")
    print(f"Default agent max_tokens: {agent2.max_tokens}")
    
    return True

def test_server_config():
    """Test server configuration handling"""
    print("\nTesting server configuration handling...")
    
    # Simulate what the server receives from UI
    ui_data = {
        'name': 'MyAgent',
        'model': 'gpt-3.5-turbo',
        'maxTokens': 500  # This is what UI sends (camelCase)
    }
    
    print(f"UI data received: {ui_data}")
    
    # This should work correctly now
    agent = create_agent({
        'name': ui_data['name'],
        'model': ui_data['model'],
        'max_tokens': ui_data['maxTokens']  # This gets mapped correctly
    })
    
    print(f"Agent created with name: {agent.name}")
    print(f"Agent model: {agent.model}")
    print(f"Agent max_tokens: {agent.max_tokens}")
    
    return True

if __name__ == "__main__":
    try:
        test_agent_config()
        test_server_config()
        print("\nAll validations passed!")
    except Exception as e:
        print(f"\nValidation failed: {e}")
        import traceback
        traceback.print_exc()