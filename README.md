# OpenHands SDK

A Python SDK for building and deploying AI agents with OpenHands capabilities.

## Features

- Easy-to-use agent framework
- Flexible configuration system
- Support for various AI models
- Extensible architecture
- Comprehensive documentation
- Web-based user interface

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from agent import create_agent

# Create an agent
agent = create_agent({
    'name': 'MyAgent',
    'model': 'gpt-4'
})

# Execute a task
result = agent.execute("Process user request")
print(result)
```

## Web UI Usage

To use the web interface:

1. Start the web server:
   ```bash
   python server.py
   ```

2. Open your browser and navigate to `http://localhost:8000`

3. Configure your agent using the form
4. Enter a task in the text area
5. Click "Execute Task" to run it

## Core Components

### OpenHandsAgent Class

The `OpenHandsAgent` is the base class for all OpenHands agents. It provides methods for executing tasks and managing agent state.

#### Methods

- `__init__(config: Optional[Dict[str, Any]] = None)` - Initialize an agent with configuration
- `execute(task: str) -> Dict[str, Any]` - Execute a task and return results
- `get_status() -> Dict[str, Any]` - Get current agent status

### create_agent Function

The `create_agent` function is a factory function that creates instances of `OpenHandsAgent`.

#### Parameters

- `config (Optional[Dict[str, Any]])` - Configuration dictionary for the agent

#### Returns

- `OpenHandsAgent` - An initialized agent instance

## Usage Examples

### Basic Agent Creation

```python
from agent import create_agent

# Create a basic agent
agent = create_agent()
print(agent.name)  # Output: OpenHandsAgent

# Create an agent with custom configuration
agent = create_agent({
    'name': 'MyAgent',
    'model': 'gpt-4',
    'max_tokens': 1000
})
```

### Executing Tasks

```python
from agent import create_agent

agent = create_agent({'name': 'TestAgent'})
result = agent.execute("Process user request")
print(result)
# Output: {'task': 'Process user request', 'status': 'completed', 
#          'result': 'Completed task: Process user request', 'agent': 'TestAgent'}
```

### Checking Agent Status

```python
from agent import create_agent

agent = create_agent({'name': 'TestAgent'})
status = agent.get_status()
print(status)
# Output: {'name': 'TestAgent', 'config': {'name': 'TestAgent'}, 'status': 'active'}
```

## Package Structure

```
openhands-sdk/
├── agent.py          # Core agent implementation
├── main.py           # Main entry point and demo
├── run_demo.py       # Script to run the demo
├── test_agent.py     # Unit tests for agent functionality
├── server.py         # Web server for UI
├── index.html        # Web user interface
├── openhands.py      # Package initialization
├── setup.py          # Package setup configuration
├── requirements.txt  # Package dependencies
└── README.md         # This documentation file
```

## License

MIT