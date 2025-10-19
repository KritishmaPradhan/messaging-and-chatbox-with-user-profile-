// Chat page JavaScript - Real-time messaging with AJAX

document.addEventListener('DOMContentLoaded', function() {
    const messageForm = document.getElementById('messageForm');
    const messageInput = document.getElementById('messageInput');
    const messagesArea = document.getElementById('messagesArea');
    const sendBtn = document.getElementById('sendBtn');

    // Auto-resize textarea
    messageInput.addEventListener('input', function() {
        this.style.height = 'auto';
        this.style.height = Math.min(this.scrollHeight, 120) + 'px';
    });

    // Handle Enter key (send message) and Shift+Enter (new line)
    messageInput.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            messageForm.dispatchEvent(new Event('submit'));
        }
    });

    // Scroll to bottom of messages
    function scrollToBottom() {
        messagesArea.scrollTop = messagesArea.scrollHeight;
    }

    // Initial scroll to bottom
    scrollToBottom();

    // Handle form submission
    messageForm.addEventListener('submit', function(e) {
        e.preventDefault();

        const content = messageInput.value.trim();
        if (!content) return;

        // Disable send button
        sendBtn.disabled = true;

        // Send message via AJAX
        const formData = new FormData();
        formData.append('content', content);
        formData.append('csrfmiddlewaretoken', window.csrftoken);

        fetch(`/messaging/send/${otherUserId}/`, {
            method: 'POST',
            body: formData,
            headers: {
                'X-CSRFToken': window.csrftoken
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                // Add message to UI
                addMessageToUI(data.message, true);
                
                // Clear input
                messageInput.value = '';
                messageInput.style.height = 'auto';
                
                // Scroll to bottom
                scrollToBottom();
            } else {
                alert('Error sending message: ' + (data.error || 'Unknown error'));
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Failed to send message. Please try again.');
        })
        .finally(() => {
            sendBtn.disabled = false;
            messageInput.focus();
        });
    });

    // Add message to UI
    function addMessageToUI(message, isSent) {
        // Remove "no messages" placeholder if it exists
        const placeholder = messagesArea.querySelector('.no-messages-placeholder');
        if (placeholder) {
            placeholder.remove();
        }

        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${isSent ? 'message-sent' : 'message-received'}`;
        
        messageDiv.innerHTML = `
            <div class="message-content">
                <p>${escapeHtml(message.content)}</p>
                <span class="message-time">${message.timestamp}</span>
            </div>
        `;

        messagesArea.appendChild(messageDiv);
        scrollToBottom();
    }

    // Escape HTML to prevent XSS
    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    // Poll for new messages every 3 seconds
    let lastMessageId = getLastMessageId();
    
    function getLastMessageId() {
        const messages = messagesArea.querySelectorAll('.message');
        if (messages.length > 0) {
            return messages.length;
        }
        return 0;
    }

    function pollMessages() {
        fetch(`/messaging/get-messages/${otherUserId}/`)
            .then(response => response.json())
            .then(data => {
                if (data.messages && data.messages.length > lastMessageId) {
                    // New messages received
                    const newMessages = data.messages.slice(lastMessageId);
                    newMessages.forEach(msg => {
                        if (!msg.is_own) {
                            addMessageToUI(msg, false);
                        }
                    });
                    lastMessageId = data.messages.length;
                }
            })
            .catch(error => {
                console.error('Error polling messages:', error);
            });
    }

    // Start polling
    setInterval(pollMessages, 3000);
});
