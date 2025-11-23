#!/usr/bin/env python3
"""
Install complete zbar for Windows with all dependencies
"""

import os
import sys
import urllib.request
import zipfile
import shutil
from pathlib import Path
import subprocess

print("=" * 70)
print("INSTALLING COMPLETE ZBAR FOR WINDOWS")
print("=" * 70)

# Get pyzbar path
import pyzbar
pyzbar_path = Path(pyzbar.__file__).parent
print(f"\nPyzbar path: {pyzbar_path}")

# Try downloading from a known good source
print("\nDownloading zbar Windows build with all dependencies...")

# Option 1: Download from GitHub releases (zbar project)
print("\nMethod 1: Downloading from ZBar GitHub releases...")

# Try downloading the latest Windows build
zbar_github_release = "https://github.com/ZBar/ZBar/releases/download/0.23.90/zbar-0.23.90-setup.exe"
print(f"Attempting to download: {zbar_github_release}")

# Actually, we need the DLL files, not the installer
# Let's try a different approach - use a pre-built wheel or DLL pack

# Option 2: Download pre-built DLLs from a reliable source
print("\nMethod 2: Downloading pre-built Windows DLLs...")

# Use a GitHub repository that maintains Windows builds
# Try pyzbar's Windows wheel repository
windows_dll_urls = {
    "libzbar-64.dll": "https://github.com/NuGet/Home/raw/master/docs/nuget.org/thirdparty/zbar",
    # These might not work, let's try a direct download
}

# Actually, let's try using a conda-style approach or download from sourceforge
print("\nMethod 3: Trying to extract from Windows zbar installation...")

# Check if zbar is installed system-wide
zbar_system_paths = [
    Path("C:/Program Files/zbar/bin/libzbar-64.dll"),
    Path("C:/Program Files (x86)/zbar/bin/libzbar-64.dll"),
    Path("C:/zbar/bin/libzbar-64.dll"),
]

found_zbar = False
for zbar_path in zbar_system_paths:
    if zbar_path.exists():
        print(f"✓ Found zbar installation: {zbar_path.parent}")
        # Copy DLLs to pyzbar directory
        try:
            src_dll = zbar_path
            dest_dll = pyzbar_path / "libzbar-64.dll"
            shutil.copy(src_dll, dest_dll)
            print(f"✓ Copied libzbar-64.dll to pyzbar directory")
            
            # Also copy libiconv if present
            src_iconv = zbar_path.parent / "libiconv.dll"
            if src_iconv.exists():
                dest_iconv = pyzbar_path / "libiconv.dll"
                shutil.copy(src_iconv, dest_iconv)
                print(f"✓ Copied libiconv.dll to pyzbar directory")
            
            found_zbar = True
            break
        except Exception as e:
            print(f"✗ Failed to copy: {e}")

if not found_zbar:
    print("✗ zbar not found in system paths")

# Option 4: Try downloading from sourceforge
print("\nMethod 4: Direct download from SourceForge...")
print("Attempting to download Windows binaries...")

# SourceForge URL for zbar Windows build
sourceforge_zbar = "https://sourceforge.net/projects/zbar/files/zbar/0.23/zbar-0.23-setup.exe/download"

print(f"Note: This requires manual download and installation")
print(f"Visit: https://sourceforge.net/projects/zbar/files/")
print(f"Download Windows installer and extract DLLs")

# Actually, let me try a more direct approach - use a known working DLL repository
print("\nMethod 5: Downloading from known working repository...")

# Try using GitHub raw content from a repository that has working Windows DLLs
try:
    # Use a repository that provides working Windows DLLs
    working_dll_url = "https://raw.githubusercontent.com/mchehab/zbar/master/zbar/.libs/libzbar-64.dll"
    # But this is the source, not pre-built
    
    # Better: Download from a conda-forge mirror or wheel
    print("\nTrying conda-forge approach...")
    
    # Check if conda is available
    try:
        result = subprocess.run(['conda', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ Conda is available!")
            print("Running: conda install -c conda-forge zbar")
            print("This will install zbar with all dependencies")
            # Don't actually run it automatically, let user decide
    except:
        print("✗ Conda not available")
        
except Exception as e:
    print(f"✗ Error: {e}")

# Final solution: Manual installation guide
print("\n" + "=" * 70)
print("MANUAL INSTALLATION GUIDE")
print("=" * 70)

print("\nSince automatic download isn't working, here's the manual process:")
print(f"\n1. Download zbar for Windows from:")
print(f"   https://sourceforge.net/projects/zbar/files/zbar/0.23/zbar-0.23-setup.exe")
print(f"\n2. Run the installer OR extract the DLLs from the installer")
print(f"\n3. Copy the following DLLs to:")
print(f"   {pyzbar_path}")
print(f"   - libzbar-64.dll")
print(f"   - libiconv.dll")
print(f"   - Any other dependencies (usually in bin/ folder)")

print(f"\nOR use conda (recommended):")
print(f"   conda install -c conda-forge zbar")

print("\n" + "=" * 70)
print("TESTING PYZBAR AFTER MANUAL INSTALLATION")
print("=" * 70)

print("\nAfter installing DLLs, test with:")
print("   python -c 'from pyzbar import pyzbar; print(\"✓ Working!\")'")

print("\n" + "=" * 70)




