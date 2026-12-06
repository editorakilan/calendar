@echo off
title AKVP Tamil Calendar Studio (Offline Mode)
cd /d "%~dp0"
echo Starting AKVP Tamil Calendar Studio locally at http://127.0.0.1:5050 ...
echo Keep this window open while designing or exporting PDFs.
echo.
start "" cmd /c "timeout /t 2 /nobreak >nul && start http://127.0.0.1:5050"
python app.py
pause
