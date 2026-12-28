@echo off
cd /d "%~dp0"
where py >nul 2>&1 && (py -3 launch.py & goto end)
where python >nul 2>&1 && (python launch.py & goto end)
echo Python 3 is not installed. Open index.html directly and test saving.
:end
pause
