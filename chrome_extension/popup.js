// Popup script for Chrome extension
document.addEventListener('DOMContentLoaded', function() {
    const chatContainer = document.getElementById('chatContainer');
    const messageInput = document.getElementById('messageInput');
    const sendBtn = document.getElementById('sendBtn');
    const voiceBtn = document.getElementById('voiceBtn');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const statusDiv = document.getElementById('status');

    let isRecording = false;
    let recognition = null;

    // Initialize speech recognition
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        recognition = new SpeechRecognition();
        recognition.lang = 'es-ES'; // Spanish
        recognition.continuous = false;
        recognition.interimResults = false;

        recognition.onresult = function(event) {
            const transcript = event.results[0][0].transcript;
            messageInput.value = transcript;
            sendMessage(transcript);
        };

        recognition.onend = function() {
            isRecording = false;
            voiceBtn.textContent = '🎤';
            voiceBtn.style.background = '#dc3545';
        };

        recognition.onerror = function(event) {
            console.error('Speech recognition error:', event.error);
            statusDiv.textContent = 'Error de reconocimiento de voz';
            isRecording = false;
            voiceBtn.textContent = '🎤';
            voiceBtn.style.background = '#dc3545';
        };
    }

    // Send message function
    function sendMessage(text) {
        if (!text.trim()) return;

        addMessage(text, 'user');
        messageInput.value = '';

        // Send to AI API
        fetch('http://localhost:8000/api/analyze_text', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: text })
        })
        .then(response => response.json())
        .then(data => {
            addMessage(data.analysis, 'ai');
            speakText(data.analysis);
            statusDiv.textContent = `Confianza: ${(data.confidence * 100).toFixed(1)}%`;
        })
        .catch(error => {
            console.error('Error:', error);
            addMessage('Error al conectar con la IA neuromórfica. Verifica que el servidor esté ejecutándose.', 'ai');
            statusDiv.textContent = 'Error de conexión';
        });
    }

    // Add message to chat
    function addMessage(text, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}`;
        messageDiv.textContent = text;
        chatContainer.appendChild(messageDiv);
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }

    // Text-to-speech function
    function speakText(text) {
        if ('speechSynthesis' in window) {
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.lang = 'es-ES'; // Spanish
            utterance.rate = 0.9;
            utterance.pitch = 1;

            // Find Spanish voice if available
            const voices = speechSynthesis.getVoices();
            const spanishVoice = voices.find(voice => voice.lang.startsWith('es'));
            if (spanishVoice) {
                utterance.voice = spanishVoice;
            }

            speechSynthesis.speak(utterance);
        }
    }

    // Event listeners
    sendBtn.addEventListener('click', function() {
        sendMessage(messageInput.value);
    });

    messageInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            sendMessage(messageInput.value);
        }
    });

    voiceBtn.addEventListener('click', function() {
        if (!recognition) {
            alert('Reconocimiento de voz no soportado en este navegador');
            return;
        }

        if (isRecording) {
            recognition.stop();
        } else {
            isRecording = true;
            voiceBtn.textContent = '⏹️';
            voiceBtn.style.background = '#ffc107';
            recognition.start();
            statusDiv.textContent = 'Escuchando...';
        }
    });

    analyzeBtn.addEventListener('click', function() {
        statusDiv.textContent = 'Analizando página...';

        // Get current tab and extract text
        chrome.tabs.query({ active: true, currentWindow: true }, function(tabs) {
            chrome.tabs.sendMessage(tabs[0].id, { action: 'extractText' }, function(response) {
                if (response && response.text) {
                    const pageText = response.text.substring(0, 5000); // Limit text length
                    sendMessage(`Analiza esta página web: ${pageText}`);
                } else {
                    addMessage('No se pudo extraer el texto de la página. Intenta recargar la página.', 'ai');
                    statusDiv.textContent = 'Error al extraer texto';
                }
            });
        });
    });

    // Load voices for speech synthesis
    if ('speechSynthesis' in window) {
        speechSynthesis.onvoiceschanged = function() {
            // Voices loaded
        };
    }
});