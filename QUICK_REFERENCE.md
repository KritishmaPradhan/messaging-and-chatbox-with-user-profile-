# 🚀 Quick Reference Card

## 📍 Access URLs

| What | URL |
|------|-----|
| **Main Site** | http://127.0.0.1:8001/ |
| **Login** | http://127.0.0.1:8001/accounts/login/ |
| **Register** | http://127.0.0.1:8001/accounts/register/ |
| **Admin Panel** | http://127.0.0.1:8001/admin/ |
| **Inbox** | http://127.0.0.1:8001/messaging/ |
| **Connections** | http://127.0.0.1:8001/messaging/connections/ |

---

## ⚡ Quick Commands

### Start Server
```bash
python manage.py runserver 8001
```
Or double-click: `run_server.bat`

### Stop Server
Press `Ctrl + C` in terminal

### Create Admin Account
```bash
python manage.py createsuperuser
```

### Create Sample Data
```bash
python manage.py shell < create_sample_data.py
```

### Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Check for Issues
```bash
python manage.py check
```

---

## 👤 Test Accounts

After running `create_sample_data.py`:

| Username | Password | Connected With |
|----------|----------|----------------|
| alice | password123 | Bob, Charlie |
| bob | password123 | Alice, Charlie, Diana |
| charlie | password123 | Alice, Bob, Diana |
| diana | password123 | Bob, Charlie |

---

## 🔧 Common Tasks

### Create a New User (Django Shell)
```bash
python manage.py shell
```
```python
from django.contrib.auth.models import User
User.objects.create_user('username', password='password123')
```

### Create a Connection (Django Shell)
```python
from django.contrib.auth.models import User
from accounts.models import Connection

user1 = User.objects.get(username='alice')
user2 = User.objects.get(username='bob')

Connection.objects.create(
    sender=user1,
    receiver=user2,
    status='accepted'
)
```

### View All Messages
```python
from messaging.models import Message
messages = Message.objects.all()
for msg in messages:
    print(f"{msg.sender} → {msg.receiver}: {msg.content}")
```

---

## 🐛 Troubleshooting

### CSRF Error
✅ **Fixed!** Settings updated. If still seeing errors:
- Clear browser cache (`Ctrl + Shift + Delete`)
- Use direct URL: http://127.0.0.1:8001/
- Restart server

### Port Already in Use
```bash
# Use different port
python manage.py runserver 8002
```

### Can't Send Messages
- Ensure users are connected (status = 'accepted')
- Create connections via admin panel
- Check browser console for errors (F12)

### Static Files Not Loading
```bash
python manage.py collectstatic
```

### Database Issues
```bash
# Reset database (WARNING: Deletes all data)
del db.sqlite3
python manage.py migrate
```

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `manage.py` | Django management commands |
| `db.sqlite3` | Database file |
| `settings.py` | Configuration |
| `requirements.txt` | Dependencies |
| `run_server.bat` | Quick start script |
| `create_sample_data.py` | Generate test data |

---

## 📚 Documentation Files

| File | What's Inside |
|------|---------------|
| `README.md` | Complete documentation |
| `QUICK_START.md` | 5-minute setup guide |
| `PROJECT_SUMMARY.md` | Technical overview |
| `FEATURES.md` | Feature list & roadmap |
| `DEVELOPMENT_GUIDE.md` | How to add features |
| `PORT_CONFIGURATION.md` | Running on different ports |
| `CSRF_FIX.md` | CSRF issue explanation |
| `QUICK_REFERENCE.md` | This file! |

---

## 🎯 Workflow

### First Time Setup
1. ✅ Install dependencies: `pip install -r requirements.txt`
2. ✅ Run migrations: `python manage.py migrate`
3. ✅ Create superuser: `python manage.py createsuperuser`
4. ✅ Create sample data: `python manage.py shell < create_sample_data.py`
5. ✅ Start server: `python manage.py runserver 8001`
6. ✅ Visit: http://127.0.0.1:8001/

### Daily Development
1. Start server: `run_server.bat` or `python manage.py runserver 8001`
2. Make changes to code
3. Refresh browser (server auto-reloads)
4. Test features
5. Stop server: `Ctrl + C`

### Adding New Features
1. Update models in `models.py`
2. Run: `python manage.py makemigrations`
3. Run: `python manage.py migrate`
4. Update views in `views.py`
5. Update templates in `templates/`
6. Update static files in `static/`
7. Test in browser

---

## 🔐 Admin Panel Quick Guide

### Access
http://127.0.0.1:8001/admin/

### What You Can Do
- ✅ View/edit all users
- ✅ Create/manage connections
- ✅ View all conversations
- ✅ View all messages
- ✅ Verify user accounts
- ✅ Manage profiles

### Create Connection
1. Login to admin
2. Go to "Connections"
3. Click "Add Connection"
4. Select sender and receiver
5. Set status to "accepted"
6. Save

---

## 💻 Keyboard Shortcuts

### In Chat
- `Enter` - Send message
- `Shift + Enter` - New line

### Browser
- `F12` - Open developer tools
- `Ctrl + Shift + Delete` - Clear cache
- `Ctrl + R` - Refresh page
- `Ctrl + Shift + R` - Hard refresh

### Terminal
- `Ctrl + C` - Stop server
- `Ctrl + L` - Clear terminal
- `↑` / `↓` - Previous/next command

---

## 📊 Project Stats

- **Lines of Code**: ~3000+
- **Files Created**: 30+
- **Models**: 4 (UserProfile, Connection, Conversation, Message)
- **Views**: 10+
- **Templates**: 7
- **JavaScript Files**: 4
- **CSS Lines**: 1000+

---

## 🎨 Customization Quick Tips

### Change Primary Color
Edit `static/css/style.css`:
```css
:root {
    --primary-color: #0084ff;  /* Change this */
}
```

### Change Polling Interval
Edit `static/js/chat.js`:
```javascript
setInterval(pollMessages, 3000);  // Change 3000 to desired ms
```

### Change Port
```bash
python manage.py runserver YOUR_PORT
```

---

## 📞 Getting Help

1. Check `README.md` for detailed docs
2. Check `DEVELOPMENT_GUIDE.md` for code examples
3. Check Django docs: https://docs.djangoproject.com/
4. Check browser console for errors (F12)
5. Check terminal for server errors

---

## ✅ Checklist Before Asking for Help

- [ ] Server is running?
- [ ] Migrations applied?
- [ ] Users are connected?
- [ ] Browser cache cleared?
- [ ] Checked browser console (F12)?
- [ ] Checked terminal for errors?
- [ ] Tried in incognito mode?
- [ ] Read the error message?

---

**Keep this file handy for quick reference!** 📌
