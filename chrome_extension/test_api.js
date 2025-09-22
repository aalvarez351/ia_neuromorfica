// Simple test script for the API (run with Node.js)
// Usage: node test_api.js

const http = require('http');

function testAPI() {
    const postData = JSON.stringify({
        text: 'Esta es una página web de prueba sobre inteligencia artificial neuromórfica.'
    });

    const options = {
        hostname: 'localhost',
        port: 8000,
        path: '/api/analyze_text',
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Content-Length': Buffer.byteLength(postData)
        }
    };

    console.log('Testing API endpoint...');

    const req = http.request(options, (res) => {
        console.log(`Status: ${res.statusCode}`);
        console.log(`Headers:`, res.headers);

        res.setEncoding('utf8');
        let body = '';
        res.on('data', (chunk) => {
            body += chunk;
        });
        res.on('end', () => {
            try {
                const data = JSON.parse(body);
                console.log('Response:', data);
                console.log('✅ API test successful!');
            } catch (e) {
                console.error('❌ Error parsing response:', e);
                console.log('Raw response:', body);
            }
        });
    });

    req.on('error', (e) => {
        console.error('❌ API test failed:', e.message);
    });

    req.write(postData);
    req.end();
}

// Test health endpoint
function testHealth() {
    const options = {
        hostname: 'localhost',
        port: 8000,
        path: '/health',
        method: 'GET'
    };

    console.log('Testing health endpoint...');

    const req = http.request(options, (res) => {
        console.log(`Health Status: ${res.statusCode}`);
        if (res.statusCode === 200) {
            console.log('✅ Health check passed!');
            testAPI();
        } else {
            console.log('❌ Health check failed!');
        }
    });

    req.on('error', (e) => {
        console.error('❌ Health check failed:', e.message);
    });

    req.end();
}

// Run tests
testHealth();