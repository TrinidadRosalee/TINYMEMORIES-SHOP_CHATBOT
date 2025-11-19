document.addEventListener('DOMContentLoaded', function() {
    const chatToggleButton = document.getElementById('chat-toggle-button');
    const chatWindow = document.getElementById('chat-window');

    if (chatToggleButton && chatWindow) {
        chatToggleButton.addEventListener('click', function() {
            chatWindow.classList.toggle('hidden');
            chatWindow.classList.toggle('active');
        });
    }

    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const chatBox = document.getElementById('chat-box');
    const csrftoken = document.querySelector('[name=csrfmiddlewaretoken]').value;

    if (chatForm) {
        chatForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const userMessage = userInput.value.trim();

            if (userMessage) {
                appendMessage(userMessage, 'user-message');
                userInput.value = '';
                showTypingIndicator();

                fetch('/get-response/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/x-www-form-urlencoded',
                        'X-CSRFToken': csrftoken,
                    },
                    body: `message=${encodeURIComponent(userMessage)}`
                })
                .then(response => response.json())
                .then(data => {
                    removeTypingIndicator();
                    appendMessage(data.response, 'bot-message');
                })
                .catch(error => {
                    removeTypingIndicator();
                    appendMessage('Sorry, something went wrong.', 'bot-message');
                    console.error('Fetch Error:', error);
                });
            }
        });
    }

    function appendMessage(message, className) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${className}`;
        messageDiv.innerHTML = `<p>${message}</p>`;
        chatBox.appendChild(messageDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function showTypingIndicator() {
        const typingDiv = document.createElement('div');
        typingDiv.id = 'typing-indicator';
        typingDiv.className = 'message bot-message';
        typingDiv.innerHTML = `<p>...</p>`;
        chatBox.appendChild(typingDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function removeTypingIndicator() {
        const typingIndicator = document.getElementById('typing-indicator');
        if (typingIndicator) {
            typingIndicator.remove();
        }
    }
});
