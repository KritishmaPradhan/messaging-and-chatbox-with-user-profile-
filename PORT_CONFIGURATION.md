# 🔌 Port Configuration Guide

## Running Multiple Django Apps Simultaneously

If you have another web application running on port 8000, you can run this chat platform on a different port.

---

## ✅ Current Configuration

**Chat Platform is now running on:** `http://127.0.0.1:8001/`

Your other web application can continue running on port 8000.

---

## 🚀 How to Run on Different Ports

### Method 1: Command Line (Temporary)

Run the server with a specific port:

```bash
# Run on port 8001
python manage.py runserver 8001

# Run on port 8002
python manage.py runserver 8002

# Run on port 9000
python manage.py runserver 9000

# Run on specific IP and port
python manage.py runserver 0.0.0.0:8001
```

### Method 2: Create a Batch Script (Permanent)

Create `run_server.bat`:

```batch
@echo off
echo Starting Chat Platform on port 8001...
python manage.py runserver 8001
pause
```

Double-click `run_server.bat` to start the server.

---

## 📋 Common Port Numbers

| Port | Status | Application |
|------|--------|-------------|
| 8000 | ❌ In Use | Your other web app |
| 8001 | ✅ Available | Chat Platform (current) |
| 8002 | ✅ Available | Available for use |
| 8080 | ⚠️ May need admin | Common alternative |
| 3000 | ✅ Available | Often used for React |
| 5000 | ✅ Available | Often used for Flask |

---

## 🔧 Troubleshooting

### Error: "Address already in use"

This means the port is already taken. Try a different port:

```bash
python manage.py runserver 8002
```

### Error: "Permission denied"

Some ports (like 80, 443, 8080) may require administrator privileges. Use ports above 8000:

```bash
python manage.py runserver 8001
```

### Check What's Running on a Port

**Windows:**
```bash
netstat -ano | findstr :8000
```

**Kill a Process:**
```bash
taskkill /PID <process_id> /F
```

---

## 🌐 Access URLs

### Local Access
- **Port 8000**: http://127.0.0.1:8000/ (your other app)
- **Port 8001**: http://127.0.0.1:8001/ (chat platform)
- **Port 8002**: http://127.0.0.1:8002/ (if needed)

### Network Access (Other Devices)

To allow other devices on your network to access:

```bash
python manage.py runserver 0.0.0.0:8001
```

Then access from other devices using your computer's IP:
- Find your IP: `ipconfig` (look for IPv4 Address)
- Access: `http://192.168.x.x:8001/`

**Important:** Update `ALLOWED_HOSTS` in `settings.py`:

```python
ALLOWED_HOSTS = ['localhost', '127.0.0.1', '192.168.x.x']
```

---

## 📝 Quick Reference

### Start Chat Platform (Port 8001)
```bash
cd C:\Users\Kritishma Pradhan\CascadeProjects\chat-platform
python manage.py runserver 8001
```

### Start Your Other App (Port 8000)
```bash
cd <your-other-app-directory>
python manage.py runserver 8000
```

### Run Both Simultaneously
Open two terminal windows:

**Terminal 1:**
```bash
cd <your-other-app-directory>
python manage.py runserver 8000
```

**Terminal 2:**
```bash
cd C:\Users\Kritishma Pradhan\CascadeProjects\chat-platform
python manage.py runserver 8001
```

---

## 🎯 Recommended Setup

### Development Environment

1. **Other Web App**: Port 8000
2. **Chat Platform**: Port 8001
3. **API Server** (if any): Port 8002
4. **Frontend Dev Server** (if any): Port 3000

### Production Environment

Use a proper web server (Nginx/Apache) with reverse proxy:
- Domain 1: `yourapp.com` → Port 8000
- Domain 2: `chat.yourapp.com` → Port 8001

---

## 💡 Pro Tips

### 1. Create Aliases (Optional)

Add to your PowerShell profile:

```powershell
function Start-ChatPlatform {
    cd "C:\Users\Kritishma Pradhan\CascadeProjects\chat-platform"
    python manage.py runserver 8001
}
```

Then just run: `Start-ChatPlatform`

### 2. Use Environment Variables

Create `.env` file:
```
PORT=8001
```

Update `manage.py` or create a custom command.

### 3. Docker (Advanced)

Run each app in its own container with port mapping:
```bash
docker run -p 8001:8000 chat-platform
```

---

## 📱 Current Status

✅ **Chat Platform is running on port 8001**
✅ **Access at:** http://127.0.0.1:8001/
✅ **Your other app can stay on port 8000**

---

## 🆘 Need Help?

### Stop the Server
Press `Ctrl + C` in the terminal

### Check Running Servers
```bash
netstat -ano | findstr :800
```

### View All Django Processes
```bash
tasklist | findstr python
```

---

**You can now run both applications simultaneously!** 🎉
