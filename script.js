// JavaScript functionality for OpenHands SDK UI

// DOM ready function
document.addEventListener('DOMContentLoaded', function() {
    // Initialize the UI
    initializeUI();
});

function initializeUI() {
    // Set up event listeners
    setupEventListeners();
    
    // Load any saved configurations
    loadSavedConfigurations();
}

function setupEventListeners() {
    // Agent form submission
    const agentForm = document.getElementById('agent-form');
    if (agentForm) {
        agentForm.addEventListener('submit', handleAgentCreation);
    }
    
    // Task form submission
    const taskForm = document.getElementById('task-form');
    if (taskForm) {
        taskForm.addEventListener('submit', handleTaskExecution);
    }
}

function handleAgentCreation(event) {
    event.preventDefault();
    
    const formData = new FormData(event.target);
    const config = Object.fromEntries(formData);
    
    // Create agent via API
    createAgentAPI(config)
        .then(response => {
            console.log('Agent created:', response);
            alert(`Agent "${response.agent_name}" created successfully!`);
        })
        .catch(error => {
            console.error('Error creating agent:', error);
            alert('Error creating agent: ' + error.message);
        });
}

function handleTaskExecution(event) {
    event.preventDefault();
    
    const formData = new FormData(event.target);
    const task = formData.get('task');
    
    if (!task.trim()) {
        alert('Please enter a task to execute');
        return;
    }
    
    // Execute task via API
    executeTaskAPI(task)
        .then(response => {
            console.log('Task executed:', response);
            displayResult(response.result);
        })
        .catch(error => {
            console.error('Error executing task:', error);
            displayResult({error: error.message});
        });
}

function createAgentAPI(config) {
    return fetch('/api/agent', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({config: config})
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    });
}

function executeTaskAPI(task) {
    return fetch('/api/agent/123/execute', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({task: task})
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    });
}

function displayResult(result) {
    const resultPre = document.getElementById('result-pre');
    if (resultPre) {
        resultPre.textContent = JSON.stringify(result, null, 2);
    }
}

function loadSavedConfigurations() {
    // Load any previously saved configurations from localStorage
    const savedConfig = localStorage.getItem('openhands-agent-config');
    if (savedConfig) {
        const config = JSON.parse(savedConfig);
        // Apply saved config to form fields
        document.getElementById('agent-name').value = config.name || 'OpenHandsAgent';
        document.getElementById('agent-model').value = config.model || 'gpt-4';
    }
}

function saveConfiguration(config) {
    // Save configuration to localStorage
    localStorage.setItem('openhands-agent-config', JSON.stringify(config));
}

// Utility function to show loading state
function showLoading(elementId, isLoading) {
    const element = document.getElementById(elementId);
    if (element) {
        if (isLoading) {
            element.innerHTML = '<span class="loading">Loading...</span>';
        } else {
            element.innerHTML = '';
        }
    }
}