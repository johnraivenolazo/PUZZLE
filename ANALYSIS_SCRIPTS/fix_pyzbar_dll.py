#!/usr/bin/env python3
"""
Fix pyzbar DLL dependencies on Windows
Download and install required DLL files
"""

import os
import sys
import urllib.request
import zipfile
import shutil
from pathlib import Path

print("=" * 70)
print("FIXING PYZBAR DLL DEPENDENCIES")
print("=" * 70)

# Get pyzbar package directory
import pyzbar
pyzbar_path = Path(pyzbar.__file__).parent
print(f"\nPyzbar path: {pyzbar_path}")

# Check if DLL files exist
dll_files = ["libzbar-64.dll", "libiconv.dll", "libzbar.dll"]
missing_dlls = []

for dll in dll_files:
    dll_path = pyzbar_path / dll
    if dll_path.exists():
        print(f"✓ Found: {dll}")
    else:
        print(f"✗ Missing: {dll}")
        missing_dlls.append(dll)

if not missing_dlls:
    print("\n✓ All DLL files are present!")
    sys.exit(0)

print(f"\nMissing DLLs: {missing_dlls}")

# Download zbar DLL files
print("\n" + "=" * 70)
print("DOWNLOADING ZBAR DLL FILES")
print("=" * 70)

# URLs for zbar DLLs (common Windows build)
# Using a GitHub repository that provides Windows DLLs
dll_urls = {
    "libzbar-64.dll": "https://github.com/ZBar/ZBar/releases/download/0.23.90/zbar-0.23.90-setup.exe",
    # Actually, we need the DLL files directly, not the installer
}

# Alternative: Download from conda-forge or other sources
# Let me try downloading from a direct source
print("\nAttempting to download zbar DLL files...")

# Use a pre-built wheel or DLL pack
# For now, let's try to extract from pyzbar wheel or use alternative method
print("\nMethod 1: Checking if DLLs are in site-packages...")
site_packages = Path(sys.executable).parent / "Lib" / "site-packages"
print(f"Site packages: {site_packages}")

# Check common locations
common_dll_paths = [
    site_packages / "pyzbar",
    Path(sys.executable).parent,
    Path(sys.executable).parent / "DLLs",
]

for path in common_dll_paths:
    print(f"\nChecking: {path}")
    if path.exists():
        for dll in missing_dlls:
            dll_path = path / dll
            if dll_path.exists():
                print(f"  ✓ Found {dll}")
                # Copy to pyzbar directory
                try:
                    shutil.copy(dll_path, pyzbar_path / dll)
                    print(f"  ✓ Copied {dll} to pyzbar directory")
                    missing_dlls.remove(dll)
                except Exception as e:
                    print(f"  ✗ Failed to copy: {e}")

if missing_dlls:
    print(f"\nStill missing: {missing_dlls}")
    print("\nAttempting to download from zbar releases...")
    
    # Try downloading pre-built DLLs
    # This is a common approach - download from a reliable source
    download_urls = {
        "libzbar-64.dll": "https://github.com/pjmp/pyzbar/raw/master/pyzbar/libzbar-64.dll",
        "libiconv.dll": "https://github.com/pjmp/pyzbar/raw/master/pyzbar/libiconv.dll",
    }
    
    for dll in missing_dlls:
        if dll in download_urls:
            url = download_urls[dll]
            print(f"\nDownloading {dll} from {url}...")
            try:
                dest_path = pyzbar_path / dll
                urllib.request.urlretrieve(url, dest_path)
                print(f"✓ Downloaded {dll}")
                missing_dlls.remove(dll)
            except Exception as e:
                print(f"✗ Failed to download {dll}: {e}")

if missing_dlls:
    print(f"\n⚠ Still missing: {missing_dlls}")
    print("\nTrying alternative: Install zbar via conda or manual download...")
    print("\nManual installation instructions:")
    print("1. Download zbar for Windows from: https://sourceforge.net/projects/zbar/files/")
    print("2. Extract libzbar-64.dll and libiconv.dll")
    print(f"3. Copy them to: {pyzbar_path}")
else:
    print("\n✓✓✓ All DLL files installed successfully!")

print("\n" + "=" * 70)
print("TESTING PYZBAR IMPORT")
print("=" * 70)

try:
    from pyzbar import pyzbar
    print("✓ Pyzbar imported successfully!")
    
    # Test with a simple image
    from PIL import Image
    import numpy as np
    
    # Create a test QR code image (if qrcode module is available)
    try:
        import qrcode
        test_qr = qrcode.QRCode(version=1, box_size=10, border=5)
        test_qr.add_data("https://test.com")
        test_qr.make(fit=True)
        test_img = test_qr.make_image(fill_color="black", back_color="white")
        
        # Try decoding
        decoded = pyzbar.decode(test_img)
        if decoded:
            print("✓✓✓ Pyzbar is working! QR code decoded successfully!")
        else:
            print("⚠ Pyzbar imported but test QR code not decoded")
    except ImportError:
        print("⚠ qrcode module not available for testing")
    except Exception as e:
        print(f"⚠ Test failed: {e}")
        
except Exception as e:
    print(f"✗ Pyzbar import failed: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 70)




