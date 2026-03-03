#!/usr/bin/env python3
"""
Simple test to verify the web UI implementation works correctly.
"""

import subprocess
import sys
import time
import requests
import threading

def test_api_endpoints():
    """Test that the API endpoints are working."""
    print("Testing API endpoints...")
    
    # Test health check
    try:
        response = requests.get('http://localhost:5000/api/health')
        assert response.status_code == 200
        assert response.json()['status'] == 'healthy'
        print("✓ Health check endpoint works")
    except Exception as e:
        print(f"✗ Health check failed: {e}")
        return False
    
    # Test agent creation
    try:
        agent_config = {
            'name': 'TestAgent',
            'model': 'gpt-4',
            'max_tokens': 1000
        }
        response = requests.post('http://localhost:5000/api/agents', 
                               json={'config': agent_config})
        assert response.status_code == 201
        data = response.json()
        assert 'id' in data
        assert data['agent']['name'] == 'TestAgent'
        print("✓ Agent creation endpoint works")
        agent_id = data['id']
    except Exception as e:
        print(f"✗ Agent creation failed: {e}")
        return False
    
    # Test getting agent status
    try:
        response = requests.get(f'http://localhost:5000/api/agents/{agent_id}')
        assert response.status_code == 200
        data = response.json()
        assert data['name'] == 'TestAgent'
        print("✓ Agent status endpoint works")
    except Exception as e:
        print(f"✗ Agent status check failed: {e}")
        return False
    
    # Test task execution
    try:
        response = requests.post(f'http://localhost:5000/api/agents/{agent_id}/execute',
                               json={'task': 'Test task execution'})
        assert response.status_code == 200
        data = response.json()
        assert 'task' in data
        assert 'result' in data
        print("✓ Task execution endpoint works")
    except Exception as e:
        print(f"✗ Task execution failed: {e}")
        return False
    
    return True

def main():
    print("Starting OpenHands SDK Web UI Test")
    print("=" * 40)
    
    # Start the Flask app in a separate thread
    def run_app():
        subprocess.run([sys.executable, 'app.py'])
    
    # Start the app
    app_thread = threading.Thread(target=run_app, daemon=True)
    app_thread.start()
    
    # Give the app time to start
    time.sleep(2)
    
    # Test the endpoints
    success = test_api_endpoints()
    
    if success:
        print("\n✓ All API endpoints are working correctly!")
        return 0
    else:
        print("\n✗ Some API endpoints failed.")
        return 1

if __name__ == '__main__':
    sys.exit(main())