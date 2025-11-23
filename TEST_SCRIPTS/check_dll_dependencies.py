#!/usr/bin/env python3
"""
Check DLL dependencies and try to fix missing ones
"""

import sys
import os
from pathlib import Path
import subprocess

print("=" * 70)
print("CHECKING DLL DEPENDENCIES")
print("=" * 70)

# Get pyzbar path
import pyzbar
pyzbar_path = Path(pyzbar.__file__).parent

libzbar_path = pyzbar_path / "libzbar-64.dll"
print(f"\nChecking: {libzbar_path}")

if not libzbar_path.exists():
    print("✗ libzbar-64.dll not found!")
    sys.exit(1)

print(f"✓ libzbar-64.dll exists")

# Try using dependency walker equivalent or check with Python
print("\nChecking DLL dependencies...")

# On Windows, we can use os.system to check with dependency walker
# Or try to load and see what error we get

try:
    import ctypes
    from ctypes import cdll
    
    # Try loading libiconv first
    libiconv_path = pyzbar_path / "libiconv.dll"
    print(f"\n1. Loading libiconv.dll...")
    try:
        libiconv = cdll.LoadLibrary(str(libiconv_path))
        print(f"   ✓ libiconv.dll loaded")
    except Exception as e:
        print(f"   ✗ Failed: {e}")
    
    # Try loading libzbar-64
    print(f"\n2. Loading libzbar-64.dll...")
    try:
        libzbar = cdll.LoadLibrary(str(libzbar_path))
        print(f"   ✓ libzbar-64.dll loaded")
    except OSError as e:
        error_msg = str(e)
        print(f"   ✗ Failed: {error_msg}")
        
        # Parse error to find missing DLL
        if "dependencies" in error_msg.lower():
            print(f"\n   → Missing dependency detected")
            print(f"   → Common missing dependencies on Windows:")
            print(f"      - Visual C++ Redistributable")
            print(f"      - MSVCR*.dll (Visual C++ Runtime)")
            print(f"      - Other system DLLs")
            
            # Try to find if Visual C++ redist is installed
            print(f"\n3. Checking Visual C++ Redistributable...")
            vc_redist_paths = [
                Path("C:/Windows/System32/msvcr120.dll"),
                Path("C:/Windows/System32/msvcp120.dll"),
                Path("C:/Windows/System32/vcruntime140.dll"),
                Path("C:/Windows/System32/msvcr140.dll"),
            ]
            
            found_vc = False
            for vc_dll in vc_redist_paths:
                if vc_dll.exists():
                    print(f"   ✓ Found: {vc_dll.name}")
                    found_vc = True
            
            if not found_vc:
                print(f"   ⚠ Visual C++ Redistributable DLLs not found")
                print(f"   → Download from: https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist")
            
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 70)
print("ATTEMPTING ALTERNATIVE SOLUTION")
print("=" * 70)

print("\nSince libzbar-64.dll has dependency issues, let's try:")
print("1. Download a different zbar build that includes all dependencies")
print("2. Or use OpenCV's QRCodeDetector (already tried)")
print("3. Or install Visual C++ Redistributable")

print("\nTrying to install Visual C++ Redistributable check...")
print("If missing, download from Microsoft:")
print("  https://aka.ms/vs/17/release/vc_redist.x64.exe")

# Actually, let's try a workaround - use a different pyzbar wheel or build
print("\nAlternative: Use qrscanner or pyqrcode libraries")
print("Or manually fix by ensuring DLLs are in PATH")

# Check PATH
print("\nChecking if pyzbar directory is in PATH...")
pyzbar_dir = str(pyzbar_path)
path_dirs = os.environ.get('PATH', '').split(os.pathsep)
if pyzbar_dir in path_dirs:
    print(f"✓ {pyzbar_dir} is in PATH")
else:
    print(f"✗ {pyzbar_dir} is NOT in PATH")
    print(f"   Adding to PATH temporarily...")
    os.environ['PATH'] = pyzbar_dir + os.pathsep + os.environ.get('PATH', '')

# Try importing again with PATH fix
print("\n" + "=" * 70)
print("TESTING PYZBAR WITH PATH FIX")
print("=" * 70)

try:
    # Reload with new PATH
    import importlib
    if 'pyzbar' in sys.modules:
        del sys.modules['pyzbar']
        del sys.modules['pyzbar.pyzbar']
    
    from pyzbar import pyzbar
    print("✓✓✓ Pyzbar imported successfully!")
    print("✓✓✓ Ready to use for QR code detection!")
    
except Exception as e:
    print(f"✗ Still failed: {e}")
    print("\nFinal solution: Install Visual C++ Redistributable")
    print("Download: https://aka.ms/vs/17/release/vc_redist.x64.exe")

print("\n" + "=" * 70)




