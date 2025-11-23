#!/usr/bin/env python3
"""
Final test of pyzbar after all fixes
"""

import sys
import os
from pathlib import Path

# Add pyzbar to PATH if needed
import pyzbar
pyzbar_path = Path(pyzbar.__file__).parent
if str(pyzbar_path) not in os.environ.get('PATH', ''):
    os.environ['PATH'] = str(pyzbar_path) + os.pathsep + os.environ.get('PATH', '')

print("=" * 70)
print("FINAL PYZBAR TEST")
print("=" * 70)

try:
    from pyzbar import pyzbar
    print("✓✓✓ Pyzbar imported successfully!")
    print("\nPyzbar is ready to use!")
    
    # Test with a sample QR code if possible
    from PIL import Image
    print("\nTesting QR code detection...")
    
    # Try importing the original image
    try:
        img = Image.open("u8x31u98x11xx12.png")
        print(f"Image loaded: {img.size}")
        
        # Convert to RGB
        if img.mode == 'RGBA':
            background = Image.new('RGB', img.size, (0, 0, 0))
            background.paste(img, mask=img.split()[3])
            img = background
        
        # Try decoding
        print("\nAttempting QR code detection on full image...")
        decoded = pyzbar.decode(img)
        if decoded:
            print(f"✓✓✓ Found {len(decoded)} QR code(s)!")
            for obj in decoded:
                data = obj.data.decode('utf-8')
                print(f"\nQR Code Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"✓✓✓ LINK FOUND: {data}")
        else:
            print("No QR code detected in full image")
            print("Trying left side region...")
            
            # Try left side
            width, height = img.size
            left_region = img.crop((0, 0, width // 2, height))
            decoded = pyzbar.decode(left_region)
            if decoded:
                print(f"✓✓✓ Found QR code in left region!")
                for obj in decoded:
                    data = obj.data.decode('utf-8')
                    print(f"QR Code Data: {data}")
                    if data.startswith('http://') or data.startswith('https://'):
                        print(f"✓✓✓ LINK FOUND: {data}")
            else:
                print("No QR code detected. May need perspective correction.")
                
    except Exception as e:
        print(f"Error testing QR code: {e}")
    
except ImportError as e:
    print(f"✗ Pyzbar import failed: {e}")
    print("\nThe DLL dependencies are still missing.")
    print("You need to manually install zbar for Windows:")
    print("1. Download from: https://sourceforge.net/projects/zbar/files/")
    print(f"2. Copy DLLs to: {pyzbar_path}")
    sys.exit(1)
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 70)




