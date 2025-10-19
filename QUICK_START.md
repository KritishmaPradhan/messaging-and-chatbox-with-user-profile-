# 🚀 Quick Start Guide

## Get Started in 5 Minutes!

### Step 1: Navigate to Project
```bash
cd C:\Users\Kritishma Pradhan\CascadeProjects\chat-platform
```

### Step 2: Install Dependencies (if not done)
```bash
pip install -r requirements.txt
```

### Step 3: Create Admin Account
```bash
python manage.py createsuperuser
```
Enter your desired username, email (optional), and password.

### Step 4: Create Sample Data (Optional but Recommended)
```bash
python manage.py shell < create_sample_data.py
```
This creates 4 test users with connections and messages.

### Step 5: Run the Server
```bash
python manage.py runserver
```

### Step 6: Open Your Browser
Visit: **http://127.0.0.1:8000/**

---

## 🎮 Test Accounts

After running the sample data script, you can login with:

| Username | Password | Connected With |
|----------|----------|----------------|
| alice | password123 | Bob, Charlie |
| bob | password123 | Alice, Charlie, Diana |
| charlie | password123 | Alice, Bob, Diana |
| diana | password123 | Bob, Charlie |

---

## 📱 What to Try

1. **Login** as `alice` with password `password123`
2. **View Inbox** - See existing conversations
3. **Click on Bob** - Open chat with Bob
4. **Send a Message** - Type and press Enter
5. **Search** - Use search bar to find connections
6. **New Chat** - Click "New Chat" to see all connections
7. **Logout** - Login as `bob` to see the other side

---

## 🔧 Admin Panel

Visit: **http://127.0.0.1:8000/admin/**

Login with your superuser credentials.

### What You Can Do:
- View all users and profiles
- Create/manage connections
- View all conversations and messages
- Verify user accounts
- Manage system data

### Create New Connection:
1. Go to "Connections" section
2. Click "Add Connection"
3. Select sender and receiver
4. Set status to "accepted"
5. Save

---

## 🐛 Troubleshooting

### Can't see any conversations?
- Make sure you're logged in as a user with connections
- Try logging in as `alice` or `bob` (if you ran sample data script)

### Can't send messages?
- Ensure users are connected (status = "accepted")
- Check browser console for errors (F12)

### Server won't start?
- Make sure port 8000 is not in use
- Check if migrations are applied: `python manage.py migrate`

---

## 📚 Next Steps

1. Read `README.md` for detailed documentation
2. Read `PROJECT_SUMMARY.md` for technical overview
3. Explore the code in `accounts/` and `messaging/` folders
4. Customize the UI in `static/css/style.css`
5. Add new features based on your roadmap!

---

**Happy Chatting! 💬**
