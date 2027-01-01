@echo off
rem Opens the Markdown viewer for this library. Close the window to stop it.
rem It never stops other programs: if port 8787 is taken, the viewer uses the next free port.
setlocal
cd /d "%~dp0"
if not exist "agents\scripts\md_viewer.py" (echo Markdown viewer not found: agents\scripts\md_viewer.py & pause & exit /b 1)
start "Markdown viewer" /min python "agents\scripts\md_viewer.py" --folder . --open
