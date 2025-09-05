# WAV Audio Converter - Python Version

This is a Python equivalent of the original `wav-8kccittu.bat` file that converts WAV files to 8kHz mu-law format.

## Features

- **Self-contained**: Uses only Python built-in libraries (no external dependencies)
- **Standalone executable**: Can be compiled into a single `.exe` file
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Same functionality**: Replicates the exact behavior of the original batch file

## Files Included

1. `wav_converter.py` - Main Python script
2. `build_executable.bat` - Batch file to create Windows executable
3. `README.md` - This documentation

## How It Works

The script:
1. Scans the current directory for all `.wav` files
2. Creates a `Processed` folder in the parent directory
3. Converts each WAV file to:
   - 8kHz sample rate
   - Mono (1 channel)
   - mu-law encoding
   - Saves as `.wav` files in the `Processed` folder
4. Skips files that already exist in the output directory
5. Provides detailed progress and error reporting

## Usage Options

### Option 1: Run as Python Script (requires Python installed)

```bash
python wav_converter.py
```

### Option 2: Create Standalone Windows Executable

1. **Install PyInstaller** (one-time setup):
   ```bash
   pip install pyinstaller
   ```

2. **Run the build script**:
   ```bash
   build_executable.bat
   ```

3. **Distribute the executable**:
   - The standalone executable will be created in `dist/WAV_Converter.exe`
   - This `.exe` file can run on any Windows machine without Python installed
   - Simply copy `WAV_Converter.exe` to any folder with WAV files and run it

## Technical Details

### Audio Processing (using built-in Python libraries):
- **wave**: Reading/writing WAV files
- **audioop**: Audio format conversions (resampling, mu-law encoding, stereo to mono)
- **pathlib**: File system operations

### Conversion Process:
1. Read original WAV file parameters
2. Convert stereo to mono (if needed)
3. Resample to 8kHz (if needed)
4. Convert to 16-bit PCM (if needed)
5. Convert linear PCM to mu-law encoding
6. Write new WAV file with mu-law compression

## Directory Structure

```
Your Project Folder/
├── wav_converter.py           # Place this with your WAV files
├── voice01_1.wav             # Your WAV files
├── voice01_2.wav
├── ...
└── ../Processed/             # Output folder (created automatically)
    ├── voice01_1.wav         # Converted files (8kHz mu-law)
    ├── voice01_2.wav
    └── ...
```

## Error Handling

- Gracefully handles missing files
- Reports conversion errors with details
- Skips files that already exist in output directory
- Provides summary of successful/failed conversions

## Platform Compatibility

- **Windows**: Full compatibility (primary target)
- **macOS**: Compatible (Python script mode)
- **Linux**: Compatible (Python script mode)

## Advantages over Batch File

1. **More robust error handling**
2. **Better progress reporting**
3. **Cross-platform compatibility**
4. **No external dependencies** (sox not required)
5. **Can create standalone executable**
6. **More detailed logging and feedback**

## Building for Distribution

To create a truly standalone solution:

1. Use the provided `build_executable.bat` on a Windows machine
2. The resulting `WAV_Converter.exe` can be distributed as a single file
3. End users don't need Python, sox, or any other dependencies
4. Just run the executable in any folder containing WAV files

This provides the same convenience as the original batch file but with better error handling and cross-platform support.
