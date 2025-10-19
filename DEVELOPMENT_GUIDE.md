# 🛠️ Development Guide

## For Developers Working on This Project

This guide will help you understand the codebase and add new features.

---

## 📁 Project Architecture

### Django Apps Structure

```
chat-platform/
├── accounts/          # Handles users, profiles, connections
├── messaging/         # Handles conversations and messages
└── chat_platform/     # Project settings and configuration
```

### Key Design Patterns

1. **Model-View-Template (MVT)**: Django's architecture
2. **AJAX Polling**: For real-time updates (can upgrade to WebSocket)
3. **Connection-Based Access**: Users must be connected to message
4. **Signal Handlers**: Auto-create UserProfile when User is created

---

## 🔧 Adding New Features

### Example 1: Add Profile Picture Upload

#### Step 1: Update View
Edit `accounts/views.py`:

```python
@login_required
def edit_profile(request):
    if request.method == 'POST':
        profile = request.user.profile
        if 'profile_picture' in request.FILES:
            profile.profile_picture = request.FILES['profile_picture']
            profile.save()
            messages.success(request, 'Profile picture updated!')
        return redirect('accounts:profile')
    return render(request, 'accounts/edit_profile.html')
```

#### Step 2: Add URL
Edit `accounts/urls.py`:

```python
path('profile/edit/', views.edit_profile, name='edit_profile'),
```

#### Step 3: Create Template
Create `templates/accounts/edit_profile.html`:

```html
{% extends 'base.html' %}
{% block content %}
<form method="post" enctype="multipart/form-data">
    {% csrf_token %}
    <input type="file" name="profile_picture" accept="image/*">
    <button type="submit">Upload</button>
</form>
{% endblock %}
```

### Example 2: Add Image Sharing in Messages

#### Step 1: Update Model
Edit `messaging/models.py`:

```python
class Message(models.Model):
    # ... existing fields ...
    image = models.ImageField(upload_to='message_images/', blank=True, null=True)
```

#### Step 2: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

#### Step 3: Update View
Edit `messaging/views.py`:

```python
@login_required
def send_message(request, user_id):
    if request.method == 'POST':
        # ... existing code ...
        message = Message.objects.create(
            conversation=conversation,
            sender=request.user,
            receiver=other_user,
            content=content,
            image=request.FILES.get('image')  # Add this
        )
```

#### Step 4: Update Template
Edit `templates/messaging/chat.html`:

```html
<form id="messageForm" enctype="multipart/form-data">
    <input type="file" id="imageInput" accept="image/*">
    <textarea id="messageInput"></textarea>
    <button type="submit">Send</button>
</form>
```

---

## 🔍 Understanding the Code

### How Messaging Works

1. **User opens chat** → `chat_view()` is called
2. **View checks connection** → `Connection.are_connected()`
3. **Get/create conversation** → `Conversation.get_or_create_conversation()`
4. **Load messages** → `conversation.messages.all()`
5. **Mark as read** → `message.mark_as_read()`
6. **Render template** → `chat.html`

### How Real-Time Updates Work

1. **JavaScript polls** → Every 3 seconds
2. **AJAX request** → `GET /messaging/get-messages/<user_id>/`
3. **Server returns** → All messages in JSON
4. **JavaScript compares** → New messages vs existing
5. **Add to UI** → Append new messages

### How Search Works

1. **User types** → `input` event fires
2. **Debounce** → Wait 300ms
3. **AJAX request** → `GET /messaging/search/?q=<query>`
4. **Server filters** → Only user's connections
5. **Return JSON** → List of matching users
6. **Display results** → Dropdown below search bar

---

## 🎨 Customizing the UI

### Change Primary Color

Edit `static/css/style.css`:

```css
:root {
    --primary-color: #0084ff;  /* Change to your color */
}
```

This will update:
- Navigation links
- Buttons
- Chat bubbles (sent messages)
- Badges
- And more!

### Change Background Gradient

Edit `static/css/style.css`:

```css
body {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    /* Change to your gradient */
}
```

### Add Custom Fonts

1. Download font files
2. Place in `static/fonts/`
3. Add to CSS:

```css
@font-face {
    font-family: 'MyFont';
    src: url('../fonts/myfont.woff2') format('woff2');
}

body {
    font-family: 'MyFont', sans-serif;
}
```

---

## 🔄 Upgrading to WebSocket

### Why Upgrade?
- True real-time updates (no polling)
- Lower server load
- Better user experience
- Instant message delivery

### How to Upgrade

#### Step 1: Install Channels
```bash
pip install channels channels-redis
```

#### Step 2: Update settings.py
```python
INSTALLED_APPS = [
    # ...
    'channels',
]

ASGI_APPLICATION = 'chat_platform.asgi.application'

CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            "hosts": [('127.0.0.1', 6379)],
        },
    },
}
```

#### Step 3: Create Consumer
Create `messaging/consumers.py`:

```python
import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'chat_{self.room_name}'
        
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data['message']
        
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message
            }
        )
    
    async def chat_message(self, event):
        message = event['message']
        await self.send(text_data=json.dumps({
            'message': message
        }))
```

#### Step 4: Update routing
Create `messaging/routing.py`:

```python
from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    re_path(r'ws/chat/(?P<room_name>\w+)/$', consumers.ChatConsumer.as_asgi()),
]
```

#### Step 5: Update JavaScript
Replace polling with WebSocket in `static/js/chat.js`:

```javascript
const chatSocket = new WebSocket(
    'ws://' + window.location.host + '/ws/chat/' + roomName + '/'
);

chatSocket.onmessage = function(e) {
    const data = JSON.parse(e.data);
    addMessageToUI(data.message, false);
};

// Send message
function sendMessage(content) {
    chatSocket.send(JSON.stringify({
        'message': content
    }));
}
```

---

## 🧪 Testing

### Manual Testing Checklist

- [ ] User can register
- [ ] User can login
- [ ] User can view inbox
- [ ] User can search connections
- [ ] User can open chat
- [ ] User can send message
- [ ] Message appears in real-time
- [ ] Unread count updates
- [ ] Read receipts work
- [ ] User can logout

### Automated Testing (Future)

Create `messaging/tests.py`:

```python
from django.test import TestCase
from django.contrib.auth.models import User
from .models import Connection, Conversation, Message

class MessagingTestCase(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user('alice', password='pass')
        self.user2 = User.objects.create_user('bob', password='pass')
        Connection.objects.create(
            sender=self.user1,
            receiver=self.user2,
            status='accepted'
        )
    
    def test_send_message(self):
        conv = Conversation.get_or_create_conversation(self.user1, self.user2)
        msg = Message.objects.create(
            conversation=conv,
            sender=self.user1,
            receiver=self.user2,
            content='Hello!'
        )
        self.assertEqual(msg.content, 'Hello!')
        self.assertFalse(msg.is_read)
```

Run tests:
```bash
python manage.py test
```

---

## 📊 Database Queries Optimization

### Current Queries

```python
# Inbox view - Can cause N+1 queries
conversations = Conversation.get_user_conversations(request.user)
for conv in conversations:
    other_user = conv.get_other_participant(request.user)  # Query
    last_message = conv.get_last_message()  # Query
```

### Optimized Version

```python
from django.db.models import Prefetch

conversations = Conversation.get_user_conversations(request.user).prefetch_related(
    'participant1__profile',
    'participant2__profile',
    Prefetch('messages', queryset=Message.objects.order_by('-timestamp')[:1])
)
```

---

## 🔐 Security Best Practices

### 1. Always Validate User Input
```python
content = request.POST.get('content', '').strip()
if not content:
    return JsonResponse({'error': 'Empty message'}, status=400)
```

### 2. Check Permissions
```python
if not Connection.are_connected(request.user, other_user):
    return JsonResponse({'error': 'Not connected'}, status=403)
```

### 3. Use CSRF Tokens
```html
<form method="post">
    {% csrf_token %}
    <!-- form fields -->
</form>
```

### 4. Escape HTML
```javascript
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
```

---

## 📝 Code Style Guide

### Python (PEP 8)
```python
# Good
def send_message(request, user_id):
    """Send a message to another user."""
    other_user = get_object_or_404(User, id=user_id)
    
# Bad
def sendMessage(request,userId):
    otherUser=get_object_or_404(User,id=userId)
```

### JavaScript
```javascript
// Good
function sendMessage(content) {
    const formData = new FormData();
    formData.append('content', content);
}

// Bad
function send_message(content){
    var form_data=new FormData()
    form_data.append('content',content)
}
```

### CSS
```css
/* Good */
.message-content {
    padding: 0.75rem 1rem;
    border-radius: 18px;
}

/* Bad */
.messageContent{
    padding:10px;
    border-radius:18px
}
```

---

## 🚀 Deployment Checklist

### Before Deploying

- [ ] Set `DEBUG = False` in settings.py
- [ ] Set proper `ALLOWED_HOSTS`
- [ ] Use environment variables for secrets
- [ ] Set up proper database (PostgreSQL)
- [ ] Configure static files serving
- [ ] Set up media files storage
- [ ] Enable HTTPS
- [ ] Set up error logging
- [ ] Run security checks: `python manage.py check --deploy`

### Environment Variables

Create `.env` file:
```
SECRET_KEY=your-secret-key-here
DEBUG=False
DATABASE_URL=postgresql://user:pass@localhost/dbname
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

Use in settings.py:
```python
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY')
DEBUG = os.getenv('DEBUG', 'False') == 'True'
```

---

## 📚 Useful Resources

- **Django Docs**: https://docs.djangoproject.com/
- **Django Channels**: https://channels.readthedocs.io/
- **WebSocket API**: https://developer.mozilla.org/en-US/docs/Web/API/WebSocket
- **Django REST Framework**: https://www.django-rest-framework.org/
- **Celery (Background Tasks)**: https://docs.celeryproject.org/

---

## 💡 Tips & Tricks

### 1. Django Shell
```bash
python manage.py shell
```
```python
from django.contrib.auth.models import User
from messaging.models import Message

# Get all messages
messages = Message.objects.all()

# Filter messages
unread = Message.objects.filter(is_read=False)
```

### 2. Database Reset
```bash
# Delete database
del db.sqlite3

# Delete migrations
del accounts\migrations\0*.py
del messaging\migrations\0*.py

# Recreate
python manage.py makemigrations
python manage.py migrate
```

### 3. Quick User Creation
```python
from django.contrib.auth.models import User
User.objects.create_user('testuser', password='testpass123')
```

---

**Happy Coding! 🚀**
