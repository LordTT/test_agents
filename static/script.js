// OpenHands SDK - JavaScript Functionality

document.addEventListener('DOMContentLoaded', function() {
    // DOM Elements
    const agentForm = document.getElementById('agentForm');
    const taskForm = document.getElementById('taskForm');
    const agentsContainer = document.getElementById('agentsContainer');
    const taskSection = document.getElementById('taskSection');
    const selectedAgentSelect = document.getElementById('selectedAgent');
    const resultSection = document.getElementById('taskResult');
    const resultContent = document.getElementById('resultContent');

    // Load existing agents on page load
    loadAgents();

    // Handle agent creation
    agentForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const formData = new FormData(agentForm);
        const agentConfig = {};
        
        // Convert form data to object
        for (let [key, value] of formData.entries()) {
            agentConfig[key] = value;
        }
        
        try {
            const response = await fetch('/api/agents', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ config: agentConfig })
            });
            
            const data = await response.json();
            
            if (response.ok) {
                // Clear form
                agentForm.reset();
                
                // Show success message
                alert(`Agent "${data.agent.name}" created successfully!`);
                
                // Reload agents
                loadAgents();
                
                // Show task section
                taskSection.style.display = 'block';
            } else {
                alert('Error creating agent: ' + data.error);
            }
        } catch (error) {
            alert('Network error: ' + error.message);
        }
    });

    // Handle task execution
    taskForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const agentId = selectedAgentSelect.value;
        const task = document.getElementById('taskInput').value;
        
        if (!agentId) {
            alert('Please select an agent');
            return;
        }
        
        if (!task.trim()) {
            alert('Please enter a task');
            return;
        }
        
        try {
            const response = await fetch(`/api/agents/${agentId}/execute`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ task: task })
            });
            
            const data = await response.json();
            
            if (response.ok) {
                // Display result
                resultContent.textContent = JSON.stringify(data, null, 2);
                resultSection.style.display = 'block';
            } else {
                alert('Error executing task: ' + data.error);
            }
        } catch (error) {
            alert('Network error: ' + error.message);
        }
    });

    // Load agents and populate dropdowns
    async function loadAgents() {
        try {
            const response = await fetch('/api/agents');
            const data = await response.json();
            
            if (response.ok) {
                // Update agents container
                agentsContainer.innerHTML = '';
                
                if (data.agents && data.agents.length > 0) {
                    data.agents.forEach(agent => {
                        const agentCard = document.createElement('div');
                        agentCard.className = 'agent-card';
                        agentCard.innerHTML = `
                            <h3>${agent.name}</h3>
                            <p><strong>Model:</strong> ${agent.model || 'N/A'}</p>
                            <p><strong>Status:</strong> ${agent.status}</p>
                        `;
                        agentsContainer.appendChild(agentCard);
                    });
                } else {
                    agentsContainer.innerHTML = '<p>No agents created yet.</p>';
                }
                
                // Update agent dropdown
                updateAgentDropdown();
            } else {
                console.error('Failed to load agents:', data.error);
            }
        } catch (error) {
            console.error('Network error loading agents:', error);
        }
    }

    // Update agent dropdown in task form
    async function updateAgentDropdown() {
        try {
            // Fetch agents from the API
            const response = await fetch('/api/agents');
            const data = await response.json();
            
            if (response.ok) {
                // Clear existing options
                selectedAgentSelect.innerHTML = '<option value="">Select an agent</option>';
                
                // Populate with actual agents
                if (data.agents && data.agents.length > 0) {
                    data.agents.forEach(agent => {
                        const option = document.createElement('option');
                        option.value = agent.id;
                        option.textContent = agent.name;
                        selectedAgentSelect.appendChild(option);
                    });
                }
            } else {
                console.error('Failed to fetch agents:', data.error);
                // Fallback to placeholder options if API fails
                selectedAgentSelect.innerHTML = '<option value="">Select an agent</option>';
                selectedAgentSelect.innerHTML += '<option value="agent_1">Test Agent 1</option>';
                selectedAgentSelect.innerHTML += '<option value="agent_2">Test Agent 2</option>';
            }
        } catch (error) {
            console.error('Network error fetching agents:', error);
            // Fallback to placeholder options if API fails
            selectedAgentSelect.innerHTML = '<option value="">Select an agent</option>';
            selectedAgentSelect.innerHTML += '<option value="agent_1">Test Agent 1</option>';
            selectedAgentSelect.innerHTML += '<option value="agent_2">Test Agent 2</option>';
        }
    }

    // Simulate periodic agent updates
    setInterval(loadAgents, 5000);
});