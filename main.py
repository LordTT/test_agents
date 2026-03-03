"""
OpenHands SDK - Main entry point
"""

from agent import OpenHandsAgent, create_agent


def main():
    """Main function to demonstrate OpenHands agent usage."""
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