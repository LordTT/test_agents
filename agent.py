"""
OpenHands Agent - Base agent implementation

This module provides the core agent functionality for the OpenHands SDK,
including the OpenHandsAgent class and factory function for creating agents.

Classes:
    OpenHandsAgent: Base class for OpenHands agents with configuration and execution capabilities.

Functions:
    create_agent: Factory function to create OpenHandsAgent instances.
"""

from typing import Dict, Any, Optional
import json


class OpenHandsAgent:
    """Base class for OpenHands agents.
    
    This class represents a generic AI agent that can execute tasks based on
    provided configuration. It supports basic configuration management and
    task execution with standardized response formats.
    
    Attributes:
        config (Dict[str, Any]): Configuration dictionary for the agent.
        name (str): Name of the agent.
        model (str): AI model to use for processing.
        max_tokens (int): Maximum number of tokens for responses.
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize an OpenHands agent with configuration.
        
        Args:
            config (Optional[Dict[str, Any]]): Configuration dictionary for the agent.
                Expected keys include 'name', 'model', and 'max_tokens'.
                If not provided, default values are used.
        """
        self.config = config or {}
        self.name = self.config.get('name', 'OpenHandsAgent')
        self.model = self.config.get('model', 'gpt-4')
        self.max_tokens = self.config.get('max_tokens', 1000)
        
    def execute(self, task: str) -> Dict[str, Any]:
        """Execute a task and return results.
        
        This method processes the given task and returns a standardized result
        dictionary containing task information, execution status, and results.
        
        Args:
            task (str): The task to be executed by the agent.
            
        Returns:
            Dict[str, Any]: A dictionary containing:
                - 'task': The original task string
                - 'status': Execution status ('completed')
                - 'result': The result of task execution
                - 'agent': The name of the agent that executed the task
        """
        # This is a placeholder implementation
        return {
            'task': task,
            'status': 'completed',
            'result': f'Completed task: {task}',
            'agent': self.name
        }
        
    def get_status(self) -> Dict[str, Any]:
        """Get agent status.
        
        Returns:
            Dict[str, Any]: A dictionary containing:
                - 'name': The name of the agent
                - 'config': The agent's configuration
                - 'status': Current status ('active')
        """
        return {
            'name': self.name,
            'config': self.config,
            'status': 'active'
        }


def create_agent(config: Optional[Dict[str, Any]] = None) -> OpenHandsAgent:
    """Factory function to create an OpenHands agent.
    
    This function creates and returns an instance of OpenHandsAgent with
    the specified configuration.
    
    Args:
        config (Optional[Dict[str, Any]]): Configuration dictionary for the agent.
            If not provided, a default agent will be created.
            
    Returns:
        OpenHandsAgent: An initialized OpenHandsAgent instance.
    """
    return OpenHandsAgent(config)