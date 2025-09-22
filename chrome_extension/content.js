// Content script for extracting text from web pages
chrome.runtime.onMessage.addListener(function(request, sender, sendResponse) {
    if (request.action === 'extractText') {
        try {
            // Extract visible text from the page
            const bodyText = document.body.innerText || document.body.textContent || '';

            // Clean up the text
            let cleanText = bodyText
                .replace(/\s+/g, ' ')  // Replace multiple whitespace with single space
                .replace(/\n+/g, ' ')  // Replace newlines with spaces
                .trim();

            // Remove excessive repeated content (common in web pages)
            // This is a simple approach - in production, you'd want more sophisticated filtering
            const words = cleanText.split(' ');
            const filteredWords = [];
            const seen = new Set();

            for (const word of words) {
                if (word.length > 2 && !seen.has(word.toLowerCase())) {
                    filteredWords.push(word);
                    seen.add(word.toLowerCase());
                } else if (word.length <= 2) {
                    filteredWords.push(word);
                }
                if (filteredWords.length > 1000) break; // Limit words
            }

            cleanText = filteredWords.join(' ');

            sendResponse({
                text: cleanText,
                url: window.location.href,
                title: document.title
            });
        } catch (error) {
            console.error('Error extracting text:', error);
            sendResponse({
                error: error.message,
                text: '',
                url: window.location.href,
                title: document.title
            });
        }
    }
    return true; // Keep the message channel open for async response
});

// Optional: Add a small indicator when the extension is active
function addExtensionIndicator() {
    const indicator = document.createElement('div');
    indicator.id = 'neuromorphic-indicator';
    indicator.style.cssText = `
        position: fixed;
        top: 10px;
        right: 10px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 5px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-family: Arial, sans-serif;
        z-index: 10000;
        cursor: pointer;
        box-shadow: 0 2px 10px rgba(0,0,0,0.2);
        opacity: 0.8;
        transition: opacity 0.3s;
    `;
    indicator.textContent = '🧠 IA Activa';
    indicator.title = 'IA Neuromórfica Democratizada - Haz clic para abrir chat';

    indicator.addEventListener('click', function() {
        // This would open the popup, but in content scripts we can't directly open popups
        // Instead, we'll show a message
        alert('Haz clic en el ícono de la extensión en la barra de herramientas para abrir el chat con la IA neuromórfica.');
    });

    indicator.addEventListener('mouseenter', function() {
        indicator.style.opacity = '1';
    });

    indicator.addEventListener('mouseleave', function() {
        indicator.style.opacity = '0.8';
    });

    document.body.appendChild(indicator);
}

// Add indicator when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', addExtensionIndicator);
} else {
    addExtensionIndicator();
}