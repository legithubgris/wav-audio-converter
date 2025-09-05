# WAV Audio Converter

A cross-platform audio conversion tool that converts WAV files to 8kHz mu-law format. This is a Python replacement for the original `wav-8kccittu.bat` batch file with enhanced features and cross-platform support.

## 🎯 Features

- **Cross-platform**: Works on Windows, macOS, and Linux
- **Self-contained**: No external dependencies (uses Python built-in libraries only)
- **Standalone executables**: Can be compiled to run without Python installation
- **Batch processing**: Converts all WAV files in a directory
- **Smart file handling**: Skips already processed files
- **Detailed reporting**: Progress tracking and error reporting

## 🚀 Quick Start

### Option 1: Download Pre-built Executables

1. Go to [Releases](../../releases) or [Actions](../../actions)
2. Download the executable for your platform:
   - `WAV_Converter_Windows.exe` for Windows
   - `WAV_Converter_macOS` for macOS
   - `WAV_Converter_Linux` for Linux
3. Place the executable in a folder with your WAV files
4. Double-click to run (or run from terminal)

### Option 2: Run Python Script

```bash
python wav_converter.py
```

## 📁 What It Does

The converter:
1. Scans the current directory for `.wav` files
2. Creates a `Processed` folder in the parent directory
3. Converts each file to:
   - **8kHz sample rate**
   - **Mono (1 channel)**
   - **mu-law encoding**
4. Saves converted files in the `Processed` folder
5. Skips files that already exist

## 🛠 Building Executables

### Automatic Builds (GitHub Actions)

This repository automatically builds executables for all platforms when you push changes. Check the [Actions](../../actions) tab for downloads.

### Manual Build

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller --onefile --console --name "WAV_Converter" wav_converter.py
```

## 🎵 Audio Player

Also included: `filePlayback.html` - A web-based audio player that automatically creates playlists from local audio files.

## 📊 Technical Details

- **Input**: WAV files (any sample rate, mono/stereo)
- **Output**: WAV files (8kHz, mono, mu-law compressed)
- **Libraries**: `wave`, `audioop`, `pathlib` (Python built-in)
- **Conversion**: Automatic resampling, stereo-to-mono, mu-law encoding

## 🔧 Directory Structure

```
Your Project/
├── wav_converter.py          # Main script
├── your_audio_files.wav      # Source WAV files
└── ../Processed/             # Output folder (auto-created)
    └── converted_files.wav   # 8kHz mu-law files
```

## 🌟 Advantages Over Original Batch File

- ✅ **No Sox dependency** - uses Python built-in audio processing
- ✅ **Cross-platform** - works on Windows, macOS, Linux
- ✅ **Better error handling** - detailed error messages and recovery
- ✅ **Progress reporting** - shows conversion progress and summary
- ✅ **Standalone distribution** - single executable file
- ✅ **More robust** - handles edge cases and file permissions

## 📋 Requirements

- **For Python script**: Python 3.7+ (no additional packages)
- **For executables**: None (completely standalone)

## 🤝 Contributing

Feel free to submit issues and pull requests!

## 📄 License

Open source - feel free to use and modify as needed.

---

**Original batch file functionality maintained with modern Python implementation.**
