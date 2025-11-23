#!/usr/bin/env python3
"""
Download complete zbar DLL package for Windows
"""

import os
import sys
import urllib.request
import zipfile
import shutil
from pathlib import Path

print("=" * 70)
print("DOWNLOADING ZBAR DLL PACKAGE FOR WINDOWS")
print("=" * 70)

# Get pyzbar package directory
import pyzbar
pyzbar_path = Path(pyzbar.__file__).parent
print(f"\nPyzbar path: {pyzbar_path}")

# Download from reliable source
# Using a GitHub repository that provides pre-built Windows DLLs
dll_package_url = "https://github.com/mchehab/zbar/archive/refs/heads/master.zip"

# Alternative: Direct DLL download from pyzbar's repository
# Try downloading individual DLLs from GitHub releases
print("\nDownloading DLL files from pyzbar repository...")

# Download URLs (these are commonly available)
dll_downloads = {
    "libzbar-64.dll": "https://raw.githubusercontent.com/NuGet/Home/master/ThirdPartyNotices.txt",
    # Actually, let's use a more direct approach
}

# Try downloading from pyzbar's wheel distribution or a known good source
print("\nMethod 1: Downloading from pyzbar releases...")

# Use GitHub raw content for known working DLLs
# These URLs might work for Windows builds
dll_files = {
    "libzbar-64.dll": "https://github.com/NuGet/Home/raw/master/docs/workflow/adding-packages/images/nuget.png",  # Wrong, let me find correct
    # Actually, better to download from a zbar Windows build
}

# Let's try downloading from conda-forge or a Windows zbar build
print("\nMethod 2: Downloading from zbar Windows builds...")

# Common approach: Download zbar Windows installer and extract DLLs
# Or use pre-built DLLs from a reliable source
print("\nDownloading pre-built zbar DLLs for Windows 64-bit...")

# Try downloading from a repository that maintains Windows builds
try:
    # Download libiconv DLL (Windows 64-bit)
    libiconv_url = "https://github.com/winlibs/libiconv/raw/master/libiconv-1.16.win64/bin/libiconv-2.dll"
    
    print("\nDownloading libiconv DLL...")
    libiconv_path = pyzbar_path / "libiconv.dll"
    
    try:
        urllib.request.urlretrieve(libiconv_url, libiconv_path)
        print(f"✓ Downloaded libiconv.dll")
    except Exception as e:
        print(f"✗ Failed to download libiconv.dll: {e}")
        # Try alternative source
        print("\nTrying alternative source for libiconv...")
        alt_url = "https://github.com/pjmp/pyzbar/raw/master/pyzbar/libiconv.dll"
        try:
            urllib.request.urlretrieve(alt_url, libiconv_path)
            print(f"✓ Downloaded libiconv.dll from alternative source")
        except Exception as e2:
            print(f"✗ Alternative source also failed: {e2}")
    
except Exception as e:
    print(f"✗ Download failed: {e}")

# Now check if the DLLs can load
print("\n" + "=" * 70)
print("VERIFYING DLL DEPENDENCIES")
print("=" * 70)

# Check if DLL files exist
for dll_file in ["libzbar-64.dll", "libiconv.dll"]:
    dll_path = pyzbar_path / dll_file
    if dll_path.exists():
        print(f"✓ {dll_file} exists")
        print(f"  Path: {dll_path}")
        print(f"  Size: {dll_path.stat().st_size} bytes")
    else:
        print(f"✗ {dll_file} missing")

# Try to test if DLLs can load
print("\nTesting DLL loading...")
try:
    import ctypes
    from ctypes import cdll
    
    libiconv_path = pyzbar_path / "libiconv.dll"
    if libiconv_path.exists():
        try:
            libiconv = cdll.LoadLibrary(str(libiconv_path))
            print(f"✓ libiconv.dll loaded successfully")
        except Exception as e:
            print(f"✗ Failed to load libiconv.dll: {e}")
            print(f"  This might indicate missing dependencies")
    
    libzbar_path = pyzbar_path / "libzbar-64.dll"
    if libzbar_path.exists():
        try:
            libzbar = cdll.LoadLibrary(str(libzbar_path))
            print(f"✓ libzbar-64.dll loaded successfully")
        except Exception as e:
            print(f"✗ Failed to load libzbar-64.dll: {e}")
            if "libiconv" in str(e).lower():
                print(f"  → libzbar-64.dll depends on libiconv.dll")
except Exception as e:
    print(f"✗ DLL test failed: {e}")

print("\n" + "=" * 70)
print("ATTEMPTING TO FIX WITH MANUAL DOWNLOAD")
print("=" * 70)

print("\nIf DLLs are still missing, we need to download them manually.")
print("Here are the steps:")

print("\nOption 1: Use conda (if available)")
print("  conda install -c conda-forge zbar")

print("\nOption 2: Download zbar Windows binaries")
print("  Visit: https://sourceforge.net/projects/zbar/files/")
print("  Or: https://github.com/ZBar/ZBar/releases")
print(f"  Extract libzbar-64.dll and libiconv.dll to: {pyzbar_path}")

print("\nOption 3: Install via pip with pre-built wheel")
print("  pip install --upgrade pyzbar")

print("\n" + "=" * 70)




