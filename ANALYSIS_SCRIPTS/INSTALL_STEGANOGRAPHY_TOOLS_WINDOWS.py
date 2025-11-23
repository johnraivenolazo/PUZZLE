#!/usr/bin/env python3
"""
INSTALL STEGANOGRAPHY TOOLS FOR WINDOWS
Install Python-based steganography tools that work on Windows
"""

import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

def install_python_tools():
    print("\n" + "="*80)
    print("📦 INSTALLING PYTHON STEGANOGRAPHY TOOLS FOR WINDOWS")
    print("="*80)
    
    tools = [
        ('stegano', 'Steganography library with multiple methods'),
        ('stegpy', 'Python steganography tool'),
        ('opencv-python', 'Image processing'),
        ('scikit-image', 'Image analysis'),
    ]
    
    print("\n📋 TOOLS TO INSTALL:")
    for tool, desc in tools:
        print(f"   - {tool}: {desc}")
    
    print("\n" + "="*80)
    print("🔧 INSTALLING...")
    print("="*80)
    
    installed = []
    failed = []
    
    for tool, desc in tools:
        print(f"\n📦 Installing {tool}...")
        try:
            result = subprocess.run(
                [sys.executable, '-m', 'pip', 'install', tool, '--quiet'],
                capture_output=True,
                timeout=60
            )
            if result.returncode == 0:
                print(f"   ✅ {tool} installed successfully")
                installed.append(tool)
            else:
                print(f"   ⚠️ {tool} installation had issues")
                failed.append(tool)
        except Exception as e:
            print(f"   ❌ {tool} failed: {e}")
            failed.append(tool)
    
    print("\n" + "="*80)
    print("✅ INSTALLATION SUMMARY:")
    print("="*80)
    
    if installed:
        print(f"\n✅ Installed: {', '.join(installed)}")
    if failed:
        print(f"\n❌ Failed: {', '.join(failed)}")
    
    print("\n" + "="*80)
    print("💡 NEXT STEPS:")
    print("="*80)
    
    print("\n1. Test stegano:")
    print("   python -c 'from stegano import lsb; print(\"stegano works!\")'")
    
    print("\n2. Use with images:")
    print("   - Extract hidden data from images")
    print("   - Try different steganography methods")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    install_python_tools()


