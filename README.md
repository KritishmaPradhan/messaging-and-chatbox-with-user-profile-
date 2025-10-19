# Chat Platform - Interactive Messaging System

A Django-based messaging platform where users can have text conversations with their connections, similar to WhatsApp or Messenger.

## 🌟 Features

### Core Features
- **User Authentication**: Register, login, and logout functionality
- **Connection-Based Messaging**: Users can only message their connections
- **Real-time Chat Interface**: Modern, responsive chat UI with AJAX polling
- **Conversation History**: All previous conversations are saved and accessible
- **Search Functionality**: Search through your connections to start or continue chats
- **User Verification System**: ID verification status for enhanced safety
- **Unread Message Indicators**: See which conversations have unread messages

### Messaging Features
- ✉️ Send and receive text messages
- 💬 Real-time message updates (3-second polling)
- 📱 WhatsApp/Messenger-like interface
- 🔍 Search connections to start chats
- 📋 View all conversations in inbox
- ✓ Read receipts and timestamps
- 🎨 Modern, beautiful UI with gradient backgrounds

## 📋 Requirements

- Python 3.8+
- Django 5.0.1
- Pillow 10.2.0
- SQLite3 (included with Python)

## 🚀 Installation & Setup

### 1. Clone or Navigate to Project Directory
```bash
cd C:\Users\Kritishma Pradhan\CascadeProjects\chat-platform
```

### 2. Create Virtual Environment (Recommended)
```bash
python -m venv venv
```

### 3. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 7. Run Development Server

**Option A: Default Port (8000)**
```bash
python manage.py runserver
```
Access at: **http://127.0.0.1:8000/**

**Option B: Custom Port (if 8000 is in use)**
```bash
python manage.py runserver 8001
```
Access at: **http://127.0.0.1:8001/**

**Option C: Use the Batch Script**
```bash
run_server.bat
```
This will automatically start the server on port 8001.

> **Note:** If you have another application running on port 8000, use port 8001 or any other available port. See `PORT_CONFIGURATION.md` for more details.

## 📱 Usage Guide

### First Time Setup

1. **Register an Account**
   - Navigate to http://127.0.0.1:8000/accounts/register/
   - Create a new account with username and password
   - You'll be automatically logged in

2. **Create Test Users** (For Testing)
   - Create multiple user accounts to test messaging
   - Or use Django admin to create users

3. **Create Connections** (Important!)
   - Users can only message their connections
   - Use Django admin panel to create connections between users
   - Go to: http://127.0.0.1:8000/admin/
   - Navigate to "Connections" → "Add Connection"
   - Set sender, receiver, and status to "accepted"

### Using the Messaging System

#### Inbox View
- **Access**: http://127.0.0.1:8000/messaging/ or http://127.0.0.1:8000/
- View all your conversations
- See last message preview and unread count
- Search for connections using the search bar
- Click "New Chat" to browse all connections

#### Chat Interface
- Click on any conversation to open the chat
- Type your message in the input box
- Press Enter or click the send button (➤)
- Messages update automatically every 3 seconds
- See message timestamps and read status

#### Connections List
- **Access**: http://127.0.0.1:8000/messaging/connections/
- View all your connections
- Search for specific connections
- Click on any connection to start chatting

## 🗂️ Project Structure

```
chat-platform/
├── accounts/                    # User authentication & profiles
│   ├── models.py               # UserProfile, Connection models
│   ├── views.py                # Login, register, profile views
│   ├── urls.py                 # Account-related URLs
│   └── admin.py                # Admin configuration
├── messaging/                   # Messaging functionality
│   ├── models.py               # Conversation, Message models
│   ├── views.py                # Inbox, chat, send message views
│   ├── urls.py                 # Messaging URLs
│   └── admin.py                # Admin configuration
├── chat_platform/              # Project settings
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL configuration
│   └── wsgi.py                 # WSGI configuration
├── templates/                   # HTML templates
│   ├── base.html               # Base template
│   ├── accounts/               # Auth templates
│   │   ├── login.html
│   │   ├── register.html
│   │   └── profile.html
│   └── messaging/              # Messaging templates
│       ├── inbox.html
│       ├── chat.html
│       └── connections_list.html
├── static/                      # Static files
│   ├── css/
│   │   └── style.css           # Main stylesheet
│   └── js/
│       ├── main.js             # Common JavaScript
│       ├── inbox.js            # Inbox functionality
│       ├── chat.js             # Chat functionality
│       └── connections.js      # Connections search
├── media/                       # User uploads (created automatically)
├── db.sqlite3                  # SQLite database (created after migration)
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🎨 Database Models

### UserProfile
- Extended user profile with verification status
- Fields: bio, profile_picture, is_verified, verification_document, verification_status

### Connection
- Manages connections between users
- Fields: sender, receiver, status (pending/accepted/rejected)
- Only users with "accepted" connections can message each other

### Conversation
- Represents a chat conversation between two users
- Fields: participant1, participant2, created_at, updated_at
- Automatically ordered by most recent activity

### Message
- Individual messages in conversations
- Fields: conversation, sender, receiver, content, timestamp, is_read, read_at

## 🔧 Admin Panel

Access the admin panel at: **http://127.0.0.1:8000/admin/**

### Admin Features:
- Manage users and profiles
- Create/manage connections between users
- View all conversations and messages
- Verify user accounts
- Monitor system activity

### Creating Connections (Important for Testing):
1. Login to admin panel
2. Go to "Connections" section
3. Click "Add Connection"
4. Select sender and receiver users
5. Set status to "accepted"
6. Save

## 🎯 Key Features Explained

### Connection-Based Messaging
- Users can **only** message people they're connected with
- Connections must have status "accepted"
- This ensures privacy and controlled communication
- Similar to how LinkedIn or Facebook Messenger works

### Search Functionality
- Search bar in inbox searches through **your connections only**
- Not a global user search
- Real-time search with debouncing (300ms delay)
- Searches by username, first name, and last name

### Real-time Updates
- Messages are polled every 3 seconds using AJAX
- No page refresh needed
- Automatic scroll to latest messages
- Read receipts updated automatically

## 🔐 Security Features

- CSRF protection on all forms
- Login required for all messaging features
- Connection verification before allowing messages
- XSS protection with HTML escaping
- Secure password hashing

## 🎨 UI/UX Features

- **Modern Design**: Gradient backgrounds, smooth animations
- **Responsive**: Works on desktop, tablet, and mobile
- **Intuitive**: Similar to popular messaging apps
- **Real-time Feedback**: Loading states, success messages
- **Accessibility**: Proper labels, keyboard navigation

## 📝 API Endpoints

### Messaging APIs (AJAX)
- `POST /messaging/send/<user_id>/` - Send a message
- `GET /messaging/get-messages/<user_id>/` - Get all messages
- `GET /messaging/search/?q=<query>` - Search connections

## 🐛 Troubleshooting

### No conversations showing up?
- Make sure you have created connections between users
- Connections must have status "accepted"
- Use admin panel to create connections

### Messages not sending?
- Check if users are connected
- Verify CSRF token is present
- Check browser console for errors

### Static files not loading?
- Run: `python manage.py collectstatic`
- Ensure DEBUG=True in settings.py for development

### Database errors?
- Delete db.sqlite3 and migrations folders
- Run migrations again:
  ```bash
  python manage.py makemigrations
  python manage.py migrate
  ```

## 🚀 Future Enhancements

Based on your roadmap, here are planned features:

1. **Random/Global Chat Matching**
   - Start casual chats with random users
   - Video/audio chat capabilities

2. **Connection Request System**
   - Send connection requests from chat
   - Accept/reject connection requests
   - Pending connections list

3. **Enhanced Verification**
   - ID document upload and verification
   - Verified badge display
   - Admin verification workflow

4. **Additional Features**
   - File/image sharing
   - Voice messages
   - Video calls
   - Group chats
   - Message reactions
   - Typing indicators
   - Online/offline status
   - Push notifications

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review Django documentation: https://docs.djangoproject.com/
3. Check browser console for JavaScript errors
4. Review Django server logs

## 📄 License

This project is created for educational purposes.

## 🙏 Acknowledgments

- Built with Django 5.0
- UI inspired by WhatsApp and Messenger
- Modern CSS with gradient backgrounds
- AJAX-based real-time updates

---

**Happy Chatting! 💬**
