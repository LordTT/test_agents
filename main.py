"""
OpenHands SDK - Main entry point

This module provides the main entry point for the OpenHands SDK demonstration.
It showcases how to create agents, execute tasks, and check agent status.
"""

from agent import OpenHandsAgent, create_agent


def main():
    """Main function to demonstrate OpenHands agent usage.
    
    This function demonstrates the basic usage of the OpenHands SDK by:
    1. Creating an agent with specific configuration
    2. Executing a sample task
    3. Retrieving and displaying agent status
    
    Example:
        >>> main()
        Starting OpenHands SDK Demo
        Agent Result: {'task': 'Process user request', 'status': 'completed', 'result': 'Completed task: Process user request', 'agent': 'TestAgent'}
        Agent Status: {'name': 'TestAgent', 'config': {'name': 'TestAgent', 'model': 'gpt-4', 'max_tokens': 1000}, 'status': 'active'}
    """
    print("Starting OpenHands SDK Demo")
    
    # Create an agent
    agent = create_agent({
        'name': 'TestAgent',
        'model': 'gpt-4',
        'max_tokens': 1000
    })
    
    # Execute a sample task
    result = agent.execute("Process user request")
    print(f"Agent Result: {result}")
    
    # Get agent status
    status = agent.get_status()
    print(f"Agent Status: {status}")


if __name__ == "__main__":
    main()