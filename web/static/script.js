// JavaScript functionality for OpenHands SDK web interface

document.addEventListener('DOMContentLoaded', function() {
    // Handle agent creation form submission
    const agentForm = document.getElementById('agent-form');
    if (agentForm) {
        agentForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData(agentForm);
            const agentConfig = {
                name: formData.get('name') || 'OpenHandsAgent',
                model: formData.get('model') || 'gpt-4'
            };
            
            try {
                const response = await fetch('/api/agent', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ config: agentConfig })
                });
                
                const data = await response.json();
                console.log('Agent created:', data);
                alert(`Agent "${data.agent_name}" created successfully with ID: ${data.agent_id}`);
            } catch (error) {
                console.error('Error creating agent:', error);
                alert('Error creating agent');
            }
        });
    }
    
    // Handle task execution form submission
    const taskForm = document.getElementById('task-form');
    if (taskForm) {
        taskForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const taskInput = document.getElementById('task-input');
            const agentIdInput = document.getElementById('agent-id');
            const task = taskInput.value.trim();
            const agentId = agentIdInput.value.trim();
            
            if (!task) {
                alert('Please enter a task');
                return;
            }
            
            // In a real implementation, we would get the agent ID from the form or from previous agent creation
            if (!agentId) {
                alert('Please enter an agent ID');
                return;
            }
            
            try {
                const response = await fetch(`/api/agent/${agentId}/execute`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ task: task })
                });
                
                const data = await response.json();
                const resultPre = document.getElementById('result-pre');
                if (resultPre) {
                    if (response.ok) {
                        resultPre.textContent = JSON.stringify(data.result, null, 2);
                    } else {
                        resultPre.textContent = `Error: ${data.message || 'Failed to execute task'}`;
                    }
                }
            } catch (error) {
                console.error('Error executing task:', error);
                const resultPre = document.getElementById('result-pre');
                if (resultPre) {
                    resultPre.textContent = 'Error executing task';
                }
            }
        });
    }
    
    // Additional utility functions can be added here
    console.log('OpenHands SDK web interface initialized');
});

// Utility function to format JSON responses
function formatJson(obj) {
    return JSON.stringify(obj, null, 2);
}

// Utility function to show loading state
function showLoading(elementId, isLoading = true) {
    const element = document.getElementById(elementId);
    if (element) {
        if (isLoading) {
            element.innerHTML = '<span class="loading">Loading...</span>';
        } else {
            // Reset to original content or remove loading indicator
        }
    }
}