#!/usr/bin/env python3
"""
WAV Audio Converter - Python Version
Converts WAV files to 8kHz mu-law format using built-in libraries only.
Self-contained script that can be compiled to a standalone executable.
"""

import os
import sys
import wave
import audioop
import struct
from pathlib import Path


def convert_wav_to_mulaw_8k(input_file, output_file):
    """
    Convert a WAV file to 8kHz mu-law format using Python's built-in libraries.
    
    Args:
        input_file (str): Path to input WAV file
        output_file (str): Path to output WAV file
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Read the input WAV file
        with wave.open(input_file, 'rb') as wav_in:
            # Get original audio parameters
            frames = wav_in.readframes(wav_in.getnframes())
            sample_width = wav_in.getsampwidth()
            frame_rate = wav_in.getframerate()
            n_channels = wav_in.getnchannels()
            
        # Convert to mono if stereo
        if n_channels == 2:
            frames = audioop.tomono(frames, sample_width, 1, 1)
            n_channels = 1
        
        # Resample to 8kHz if needed
        if frame_rate != 8000:
            frames = audioop.ratecv(frames, sample_width, n_channels, frame_rate, 8000, None)[0]
        
        # Convert to 16-bit if not already
        if sample_width != 2:
            frames = audioop.lin2lin(frames, sample_width, 2)
            sample_width = 2
        
        # Convert linear PCM to mu-law
        mulaw_frames = audioop.lin2ulaw(frames, sample_width)
        
        # Write the output WAV file with mu-law encoding
        with wave.open(output_file, 'wb') as wav_out:
            wav_out.setnchannels(1)  # Mono
            wav_out.setsampwidth(1)  # 1 byte per sample for mu-law
            wav_out.setframerate(8000)  # 8kHz
            wav_out.setcomptype('ULAW', 'mu-law')
            wav_out.writeframes(mulaw_frames)
        
        return True
        
    except Exception as e:
        print(f"Error converting {input_file}: {str(e)}")
        return False


def main():
    """Main function that processes all WAV files in the current directory."""
    print("WAV Audio Converter - Python Version")
    print("=" * 50)
    
    # Get the current script directory
    script_dir = Path(__file__).parent.absolute()
    
    # Define the output directory (one level up from script directory)
    parent_dir = script_dir.parent
    output_dir = parent_dir / "Processed"
    
    print(f"Script directory: {script_dir}")
    print(f"Output directory: {output_dir}")
    print()
    
    # Create the output directory if it doesn't exist
    try:
        output_dir.mkdir(exist_ok=True)
        print(f"Created/verified output directory: {output_dir}")
    except Exception as e:
        print(f"Error creating output directory: {str(e)}")
        input("Press Enter to exit...")
        return
    
    # Find all WAV files in the current directory
    wav_files = list(script_dir.glob("*.wav"))
    
    if not wav_files:
        print("No WAV files found in the current directory.")
        input("Press Enter to exit...")
        return
    
    print(f"Found {len(wav_files)} WAV file(s) to process:")
    for wav_file in wav_files:
        print(f"  - {wav_file.name}")
    print()
    
    # Process each WAV file
    processed_count = 0
    skipped_count = 0
    failed_count = 0
    
    for wav_file in wav_files:
        src_file = str(wav_file)
        dst_file = output_dir / wav_file.name
        
        # Check if the output file already exists
        if dst_file.exists():
            print(f"File '{dst_file.name}' already exists in {output_dir.name}. Skipping...")
            skipped_count += 1
            continue
        
        print(f"Converting {wav_file.name}...", end=" ")
        
        # Convert the file
        if convert_wav_to_mulaw_8k(src_file, str(dst_file)):
            print("✓ Success")
            processed_count += 1
        else:
            print("✗ Failed")
            failed_count += 1
    
    # Print summary
    print()
    print("Processing Summary:")
    print(f"  Successfully converted: {processed_count}")
    print(f"  Skipped (already exist): {skipped_count}")
    print(f"  Failed: {failed_count}")
    print(f"  Total files processed: {len(wav_files)}")
    
    if failed_count == 0:
        print("\nAll files have been processed successfully!")
    else:
        print(f"\n{failed_count} file(s) failed to convert. Please check the files and try again.")
    
    # Wait for user input before closing (like the batch file's 'pause')
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
