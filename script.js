document.addEventListener('DOMContentLoaded', function() {
    // Fetch visitor count
    fetch('/api/visitors')
        .then(response => response.json())
        .then(data => {
            document.getElementById('visitor-count').textContent = data.count;
        })
        .catch(error => console.error('Error fetching visitor count:', error));

    // Handle contact form
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const formData = new FormData(contactForm);
            const data = {
                name: formData.get('name'),
                email: formData.get('email'),
                message: formData.get('message')
            };

            fetch('/api/contact', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            })
            .then(response => response.json())
            .then(result => {
                if (result.success) {
                    alert('Message sent successfully!');
                    contactForm.reset();
                } else {
                    alert('Error sending message: ' + result.error);
                }
            })
            .catch(error => {
                console.error('Error:', error);
                alert('Error sending message.');
            });
        });
    }

    // For admin page, load messages and visitor count
    if (window.location.pathname === '/admin') {
        loadMessages();
        loadVisitorCount();
    }
});

function loadMessages() {
    fetch('/api/messages')
        .then(response => response.json())
        .then(messages => {
            const container = document.getElementById('messages-container');
            const countElement = document.getElementById('message-count');
            if (countElement) {
                countElement.textContent = messages.length;
            }
            container.innerHTML = '';
            if (messages.length === 0) {
                container.innerHTML = '<p class="no-messages">No messages received yet.</p>';
            } else {
                messages.forEach(msg => {
                    const div = document.createElement('div');
                    div.className = 'message';
                    div.innerHTML = `
                        <h3>${msg.name} (${msg.email})</h3>
                        <p>${msg.message}</p>
                        <small>${new Date(msg.timestamp).toLocaleString()}</small>
                    `;
                    container.appendChild(div);
                });
            }
        })
        .catch(error => {
            console.error('Error loading messages:', error);
            const container = document.getElementById('messages-container');
            container.innerHTML = '<p class="no-messages">Error loading messages. Please try again.</p>';
        });
}

function loadVisitorCount() {
    fetch('/api/visitors')
        .then(response => response.json())
        .then(data => {
            const visitorElement = document.getElementById('visitor-count-admin');
            if (visitorElement) {
                visitorElement.textContent = data.count;
            }
        })
        .catch(error => console.error('Error fetching visitor count:', error));
}