@echo off
echo ========================================
echo   Chat Platform - Mobile Access Mode
echo ========================================
echo.
echo Your Computer IP: 192.168.1.70
echo.
echo Access from mobile browser:
echo http://192.168.1.70:8001/
echo.
echo Make sure:
echo 1. Mobile is connected to same WiFi
echo 2. Windows Firewall allows port 8001
echo.
echo Press Ctrl+C to stop server
echo ========================================
echo.
python manage.py runserver 0.0.0.0:8001
