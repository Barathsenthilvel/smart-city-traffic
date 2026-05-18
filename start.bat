@echo off
REM Start Django dev server on port 5000
"%~dp0.venv\Scripts\python.exe" "%~dp0manage.py" runserver 127.0.0.1:5000
