#!/usr/bin/env python3
"""
Try alternative steganography tools since stegseek found nothing
"""

import os
import subprocess
import sys

def check_tool(tool_name, install_cmd=None):
    """Check if a tool is installed"""
    try:
        result = subprocess.run(["which", tool_name], capture_output=True, text=True)
        if result.returncode == 0:
            return True, result.stdout.strip()
    except:
        pass
    
    if install_cmd:
        return False, f"Not found. Install with: {install_cmd}"
    return False, "Not found"

def suggest_alternatives():
    """Suggest alternative steganalysis methods"""
    
    print("="*60)
    print("ALTERNATIVE STEGANOGRAPHY ANALYSIS")
    print("="*60)
    print()
    print("Since stegseek found 0 images with hidden data,")
    print("try these alternative methods:")
    print()
    
    # Check available tools
    print("Checking available tools...")
    print()
    
    tools = [
        ("zsteg", "gem install zsteg"),
        ("binwalk", "sudo apt install binwalk"),
        ("exiftool", "sudo apt install libimage-exiftool-perl"),
        ("strings", None),
        ("xxd", None),
    ]
    
    for tool, install in tools:
        found, status = check_tool(tool)
        if found:
            print(f"✓ {tool}: {status}")
        else:
            print(f"✗ {tool}: {status}")
    print()
    
    print("="*60)
    print("RECOMMENDED COMMANDS (run in WSL):")
    print("="*60)
    print()
    
    print("1. Try stegseek WITHOUT password:")
    print("   bash RUN_STEGSEEK_NO_PASSWORD.sh")
    print()
    
    print("2. Use zsteg (better for PNG LSB):")
    print("   gem install zsteg")
    print("   zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png")
    print()
    
    print("3. Use binwalk (find embedded files):")
    print("   binwalk -e DOWNLOADED_FILES/u8x31u98x11xx12.png")
    print()
    
    print("4. Check strings (find readable text):")
    print("   strings DOWNLOADED_FILES/u8x31u98x11xx12.png | grep -i 'den\\|bear\\|thedenisopen'")
    print()
    
    print("5. Manual LSB extraction (Python):")
    print("   python ANALYSIS_SCRIPTS/MANUAL_LSB_EXTRACT.py")
    print()
    
    print("6. Check metadata (EXIF/XMP):")
    print("   exiftool -all DOWNLOADED_FILES/u8x31u98x11xx12.png")
    print()

def main():
    suggest_alternatives()

if __name__ == "__main__":
    main()

