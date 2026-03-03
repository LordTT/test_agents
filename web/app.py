from flask import Flask, render_template, jsonify, request
from agent import create_agent
import uuid
import os

# Simple in-memory storage for agents (not suitable for production)
agents_storage = {}

def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__, 
                template_folder=os.path.join(os.path.dirname(__file__), 'templates'),
                static_folder=os.path.join(os.path.dirname(__file__), 'static'))
    
    @app.route('/')
    def index():
        return render_template('index.html')
    
    @app.route('/api/agent', methods=['POST'])
    def create_agent_api():
        data = request.get_json()
        agent_config = data.get('config', {})
        agent = create_agent(agent_config)
        
        # Generate a proper UUID for agent ID
        agent_id = str(uuid.uuid4())
        
        # Store the agent in memory (in a real app, this would be a database)
        agents_storage[agent_id] = agent
        
        return jsonify({
            'status': 'success',
            'agent_id': agent_id,
            'agent_name': agent.name
        })
    
    @app.route('/api/agent/<agent_id>/execute', methods=['POST'])
    def execute_task(agent_id):
        data = request.get_json()
        task = data.get('task', '')
        
        # Retrieve the agent by ID from storage
        agent = agents_storage.get(agent_id)
        if not agent:
            return jsonify({
                'status': 'error',
                'message': 'Agent not found'
            }), 404
        
        result = agent.execute(task)
        
        return jsonify({
            'status': 'success',
            'result': result
        })
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)