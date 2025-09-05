@echo off
REM Build script to create standalone Windows executable
REM This requires PyInstaller to be installed: pip install pyinstaller

echo Building WAV Converter Standalone Executable...
echo.

REM Check if PyInstaller is available
pyinstaller --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: PyInstaller is not installed or not in PATH.
    echo Please install it with: pip install pyinstaller
    echo.
    pause
    exit /b 1
)

REM Create the executable
echo Creating standalone executable...
pyinstaller --onefile --console --name "WAV_Converter" wav_converter.py

REM Check if build was successful
if exist "dist\WAV_Converter.exe" (
    echo.
    echo SUCCESS: Executable created successfully!
    echo Location: dist\WAV_Converter.exe
    echo.
    echo You can now distribute the WAV_Converter.exe file alone.
    echo It doesn't require Python to be installed on the target machine.
) else (
    echo.
    echo ERROR: Failed to create executable.
    echo Please check the PyInstaller output above for errors.
)

echo.
pause
