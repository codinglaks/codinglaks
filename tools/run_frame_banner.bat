@echo off
cd /d "%~dp0.."
echo Installing Pillow (only needed once)...
python -m pip install pillow
echo.
python tools\frame_banner.py
echo.
pause
