"""
API endpoints for OpenHands SDK web interface
"""

from flask import Blueprint, jsonify, request
from agent import create_agent

# Create a blueprint for API routes
api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/agent', methods=['POST'])
def create_agent_api():
    """Create a new agent with given configuration."""
    data = request.get_json()
    agent_config = data.get('config', {})
    agent = create_agent(agent_config)
    return jsonify({
        'status': 'success',
        'agent_id': id(agent),
        'agent_name': agent.name
    })

@api_bp.route('/agent/<agent_id>/execute', methods=['POST'])
def execute_task(agent_id):
    """Execute a task with the specified agent."""
    data = request.get_json()
    task = data.get('task', '')
    
    # In a real implementation, we'd retrieve the agent by ID
    # For now, we'll create a new agent for demonstration
    agent = create_agent()
    result = agent.execute(task)
    
    return jsonify({
        'status': 'success',
        'result': result
    })