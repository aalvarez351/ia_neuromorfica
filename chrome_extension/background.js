// Background service worker for Chrome extension
chrome.runtime.onInstalled.addListener(function() {
    console.log('IA Neuromórfica Democratizada extension installed');

    // Set default settings
    chrome.storage.sync.set({
        apiUrl: 'http://localhost:8000',
        voiceEnabled: true,
        language: 'es-ES'
    });
});

// Handle extension icon click (though we use popup, this is for fallback)
chrome.action.onClicked.addListener(function(tab) {
    // This won't be called if we have a popup, but good to have
    console.log('Extension icon clicked on tab:', tab.url);
});

// Listen for messages from content scripts or popup
chrome.runtime.onMessage.addListener(function(request, sender, sendResponse) {
    if (request.action === 'analyzeText') {
        // Forward to API
        fetch('http://localhost:8000/api/analyze_text', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: request.text })
        })
        .then(response => response.json())
        .then(data => {
            sendResponse(data);
        })
        .catch(error => {
            console.error('API Error:', error);
            sendResponse({ error: error.message });
        });

        return true; // Keep message channel open
    }

    if (request.action === 'checkAPI') {
        // Check if API is available
        fetch('http://localhost:8000/health')
        .then(response => {
            if (response.ok) {
                sendResponse({ status: 'available' });
            } else {
                sendResponse({ status: 'unavailable' });
            }
        })
        .catch(error => {
            sendResponse({ status: 'error', message: error.message });
        });

        return true;
    }
});

// Handle alarms for periodic checks
chrome.alarms.create('checkAPI', { periodInMinutes: 5 });

chrome.alarms.onAlarm.addListener(function(alarm) {
    if (alarm.name === 'checkAPI') {
        checkAPIServer();
    }
});

function checkAPIServer() {
    fetch('http://localhost:8000/health')
    .then(response => {
        if (response.ok) {
            // API is available
            chrome.action.setBadgeText({ text: '' });
            chrome.action.setBadgeBackgroundColor({ color: '#28a745' });
        } else {
            // API unavailable
            chrome.action.setBadgeText({ text: '!' });
            chrome.action.setBadgeBackgroundColor({ color: '#dc3545' });
        }
    })
    .catch(error => {
        // API error
        chrome.action.setBadgeText({ text: '!' });
        chrome.action.setBadgeBackgroundColor({ color: '#dc3545' });
    });
}

// Check API on startup
checkAPIServer();