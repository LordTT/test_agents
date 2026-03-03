"""
OpenHands SDK - Web UI Application
"""

from flask import Flask, render_template, jsonify, request
import os

# Import the agent module
from agent import create_agent, OpenHandsAgent

app = Flask(__name__)

# In-memory storage for agents (in production, this would be replaced with proper DB)
agents = {}

@app.route('/')
def home():
    """Serve the main UI page."""
    return render_template('index.html')

@app.route('/api/health')
def health_check():
    """Health check endpoint."""
    return jsonify({'status': 'healthy'})

@app.route('/api/agents', methods=['POST'])
def create_agent_endpoint():
    """Create a new agent."""
    try:
        data = request.get_json()
        agent_config = data.get('config', {})
        
        # Create the agent
        agent = create_agent(agent_config)
        
        # Store the agent (in-memory for now)
        agent_id = f"agent_{len(agents) + 1}"
        agents[agent_id] = agent
        
        return jsonify({
            'id': agent_id,
            'agent': {
                'name': agent.name,
                'config': agent.config,
                'status': 'active'
            }
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/agents', methods=['GET'])
def get_agents():
    """Get list of all agents."""
    try:
        agent_list = []
        for agent_id, agent in agents.items():
            agent_info = agent.get_status()
            agent_info['id'] = agent_id
            agent_list.append(agent_info)
        
        return jsonify({'agents': agent_list})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/agents/<agent_id>/execute', methods=['POST'])
def execute_task(agent_id):
    """Execute a task on an agent."""
    try:
        if agent_id not in agents:
            return jsonify({'error': 'Agent not found'}), 404
            
        data = request.get_json()
        task = data.get('task', '')
        
        agent = agents[agent_id]
        result = agent.execute(task)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/agents/<agent_id>', methods=['GET'])
def get_agent_status(agent_id):
    """Get agent status."""
    try:
        if agent_id not in agents:
            return jsonify({'error': 'Agent not found'}), 404
            
        agent = agents[agent_id]
        status = agent.get_status()
        
        return jsonify(status)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)