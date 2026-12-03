@echo off
setlocal
cd /d "%~dp0"
set "PYTHONPATH=%~dp0src;%PYTHONPATH%"
set "VENV_PYTHON=%~dp0.venv\Scripts\python.exe"

if exist "%VENV_PYTHON%" goto run_venv

where python >nul 2>&1
if not errorlevel 1 goto run_python

where py >nul 2>&1
if not errorlevel 1 goto run_py_launcher

echo Python 3.10 or newer was not found.
goto failed

:run_venv
"%VENV_PYTHON%" -m exescope
goto check_result

:run_python
python -m exescope
goto check_result

:run_py_launcher
py -3 -m exescope

:check_result
if errorlevel 1 goto failed
exit /b 0

:failed
echo.
echo ExeScope failed to start. Check Python and PySide6 setup in README.md.
pause
exit /b 1
