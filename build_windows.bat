@echo off
REM Windows Build Script for WAV Converter
REM Run this on a Windows machine to create the executable

echo Building WAV Converter for Windows...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python from https://python.org
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)

REM Check if PyInstaller is installed
python -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    python -m pip install pyinstaller
    if errorlevel 1 (
        echo ERROR: Failed to install PyInstaller.
        echo Please check your internet connection and Python installation.
        pause
        exit /b 1
    )
) else (
    echo PyInstaller is already installed.
)

REM Create the Windows executable
echo.
echo Creating Windows executable...
pyinstaller --onefile --console --name "WAV_Converter_Windows" --distpath "dist_windows" wav_converter.py

REM Check if build was successful
if exist "dist_windows\WAV_Converter_Windows.exe" (
    echo.
    echo SUCCESS: Windows executable created successfully!
    echo Location: dist_windows\WAV_Converter_Windows.exe
    echo.
    echo File size:
    dir "dist_windows\WAV_Converter_Windows.exe" | findstr WAV_Converter
    echo.
    echo You can now distribute WAV_Converter_Windows.exe as a standalone application.
    echo It doesn't require Python to be installed on the target Windows machine.
) else (
    echo.
    echo ERROR: Failed to create Windows executable.
    echo Please check the PyInstaller output above for errors.
)

echo.
echo Press any key to exit...
pause >nul
