#!/usr/bin/env python3
"""
WINDOWS STEGANOGRAPHY TOOLS - Alternatives to stegseek
List and use Windows-compatible tools for steganography analysis
"""

import sys
import subprocess
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

def check_available_tools():
    print("\n" + "="*80)
    print("🔍 WINDOWS STEGANOGRAPHY TOOLS - CHECKING AVAILABILITY")
    print("="*80)
    
    tools = {
        'steghide': 'steghide',
        'outguess': 'outguess',
        'stegoveritas': 'stegoveritas',
        'zsteg': 'zsteg',
        'binwalk': 'binwalk',
        'exiftool': 'exiftool',
    }
    
    print("\n📋 CHECKING TOOLS:")
    print("="*80)
    
    available_tools = []
    
    for tool_name, command in tools.items():
        try:
            result = subprocess.run([command, '--version'], 
                                  capture_output=True, 
                                  timeout=5)
            if result.returncode == 0 or result.stdout or result.stderr:
                print(f"\n✅ {tool_name}: AVAILABLE")
                available_tools.append(tool_name)
                if result.stdout:
                    print(f"   Version info: {result.stdout.decode()[:100]}")
            else:
                print(f"\n❌ {tool_name}: NOT FOUND")
        except FileNotFoundError:
            print(f"\n❌ {tool_name}: NOT INSTALLED")
        except Exception as e:
            print(f"\n⚠️ {tool_name}: Error checking - {e}")
    
    return available_tools

def recommend_windows_tools():
    print("\n" + "="*80)
    print("💡 WINDOWS STEGANOGRAPHY TOOLS - RECOMMENDATIONS")
    print("="*80)
    
    print("\n1. 📦 PYTHON-BASED (Easiest for Windows):")
    print("   ✅ stegano (pip install stegano)")
    print("   ✅ stegpy (pip install stegpy)")
    print("   ✅ pillow (already installed)")
    print("   ✅ opencv-python (pip install opencv-python)")
    print("   ✅ pycryptodome (pip install pycryptodome)")
    
    print("\n2. 🔧 WINDOWS COMPATIBLE TOOLS:")
    print("   ✅ steghide (install via WSL or binary)")
    print("   ✅ stegsolve (Java-based, works on Windows)")
    print("   ✅ StegDetect (Windows version available)")
    print("   ✅ zsteg (Ruby-based, works with WSL)")
    
    print("\n3. 🐍 PURE PYTHON ALTERNATIVES:")
    print("   ✅ Use Pillow for LSB extraction (we already do this!)")
    print("   ✅ Use opencv-python for image analysis")
    print("   ✅ Use stegano for steghide-like functionality")
    
    print("\n" + "="*80)
    print("🎯 RECOMMENDED APPROACH FOR WINDOWS:")
    print("="*80)
    
    print("\n⭐ OPTION 1: Use Python libraries (BEST for Windows)")
    print("   - We already have LSB extraction scripts")
    print("   - Can add stegano for more formats")
    print("   - No external dependencies needed")
    
    print("\n⭐ OPTION 2: Install steghide via WSL or binary")
    print("   - Download Windows binary")
    print("   - Or use WSL (Windows Subsystem for Linux)")
    
    print("\n⭐ OPTION 3: Use online tools")
    print("   - Upload image to steganography decoder")
    print("   - Check for hidden data online")

if __name__ == "__main__":
    available = check_available_tools()
    recommend_windows_tools()
    
    print("\n" + "="*80)
    print("✅ SUMMARY:")
    print("="*80)
    
    if available:
        print(f"\n✅ Tools available: {', '.join(available)}")
    else:
        print("\n❌ No steganography tools found")
        print("💡 Use Python libraries instead!")
    
    print("\n" + "="*80)


