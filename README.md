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

To run the web interface:

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the web server:
   ```bash
   python app.py
   ```

3. Open your browser and navigate to `http://localhost:5000`

The web interface allows you to:
- Create agents with custom configurations (name, model, max_tokens, etc.)
- Execute tasks on agents
- View agent status and results
- Manage multiple agents simultaneously

### Web UI Features

The interface provides a user-friendly form for:
- Agent configuration with customizable parameters
- Task input field for executing operations
- Real-time results display
- Agent status monitoring

### API Endpoints

The web UI communicates with the following API endpoints:

- `POST /api/agents` - Create a new agent with configuration
- `GET /api/agents` - Retrieve list of all agents
- `POST /api/agents/{agent_id}/execute` - Execute a task on a specific agent
- `GET /api/agents/{agent_id}` - Get status of a specific agent
- `GET /api/health` - Health check endpoint

Example API usage:
```bash
# Create an agent
curl -X POST http://localhost:5000/api/agents \
  -H "Content-Type: application/json" \
  -d '{"config": {"name": "TestAgent", "model": "gpt-4"}}'

# Execute a task
curl -X POST http://localhost:5000/api/agents/agent_1/execute \
  -H "Content-Type: application/json" \
  -d '{"task": "Process user request"}'
```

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
├── app.py            # Web UI application
├── main.py           # Main entry point and demo
├── run_demo.py       # Script to run the demo
├── test_agent.py     # Unit tests for agent functionality
├── openhands.py      # Package initialization
├── setup.py          # Package setup configuration
├── requirements.txt  # Package dependencies
├── templates/        # HTML templates for web UI
├── static/           # CSS and JavaScript for web UI
└── README.md         # This documentation file
```

## License

MIT