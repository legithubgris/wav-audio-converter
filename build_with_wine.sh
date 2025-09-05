#!/bin/bash
# Script to install Wine and build Windows executable on macOS

echo "Installing Wine via Homebrew for cross-compilation..."

# Check if Homebrew is installed
if ! command -v brew &> /dev/null; then
    echo "ERROR: Homebrew is not installed."
    echo "Please install Homebrew first: https://brew.sh"
    exit 1
fi

# Install Wine
echo "Installing Wine..."
brew install --cask wine-stable

# Install Windows Python in Wine
echo "Setting up Windows Python in Wine..."
cd ~/.wine/drive_c/
wget https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe
wine python-3.11.9-amd64.exe /quiet InstallAllUsers=1 PrependPath=1

# Install PyInstaller in Wine Python
echo "Installing PyInstaller in Wine..."
wine python -m pip install pyinstaller

# Build Windows executable
echo "Building Windows executable..."
wine pyinstaller --onefile --console --name "WAV_Converter_Windows" wav_converter.py

echo "Windows executable should be in dist/ folder"
ls -la dist/
