# OpenHands SDK

A Python SDK for building and deploying AI agents with OpenHands capabilities.

## Features

- Easy-to-use agent framework
- Flexible configuration system
- Support for various AI models
- Extensible architecture
- Comprehensive documentation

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
├── openhands.py      # Package initialization
├── setup.py          # Package setup configuration
├── requirements.txt  # Package dependencies
├── main_web.py       # Web application entry point
├── run_web.py        # Script to run the web application
├── web/              # Web application structure
│   ├── __init__.py   # Python package marker
│   ├── app.py        # Flask application
│   └── api.py        # API endpoints
├── templates/        # HTML templates
│   ├── base.html     # Base template
│   └── index.html    # Main page template
├── static/           # Static assets
│   ├── style.css     # CSS styling
│   └── script.js     # JavaScript functionality
└── README.md         # This documentation file
```

## License

MIT

## Running the Web UI

To run the OpenHands SDK web interface:

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the web application:
   ```bash
   python run_web.py
   ```

3. Visit `http://localhost:5000` in your browser to use the web interface.

## Web API Endpoints

The OpenHands SDK provides a RESTful API for agent interaction:

### Create Agent
`POST /api/agent`

Create a new agent with the specified configuration.

**Request Body:**
```json
{
  "config": {
    "name": "string",
    "model": "string",
    "max_tokens": "integer"
  }
}
```

**Response:**
```json
{
  "status": "success",
  "agent_id": "integer",
  "agent_name": "string"
}
```

### Execute Task
`POST /api/agent/{agent_id}/execute`

Execute a task with the specified agent.

**Request Body:**
```json
{
  "task": "string"
}
```

**Response:**
```json
{
  "status": "success",
  "result": {
    "task": "string",
    "status": "completed",
    "result": "string",
    "agent": "string"
  }
}
```