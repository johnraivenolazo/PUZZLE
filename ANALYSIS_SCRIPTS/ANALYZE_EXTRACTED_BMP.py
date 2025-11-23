#!/usr/bin/env python3
"""
Analyze the extracted BMP file for hidden clues
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

from PIL import Image
import os

def main():
    bmp_file = "DOWNLOADED_FILES/EMBEDDED_FROM_DECODED/bmp_at_29093.bmp"
    
    if not os.path.exists(bmp_file):
        print(f"BMP file not found: {bmp_file}")
        return
    
    file_size = os.path.getsize(bmp_file)
    print(f"BMP file size: {file_size} bytes")
    
    try:
        # Try to open as image
        img = Image.open(bmp_file)
        print(f"\n✓ Successfully opened as image")
        print(f"  Format: {img.format}")
        print(f"  Mode: {img.mode}")
        print(f"  Size: {img.size} (width x height)")
        
        # Save as PNG for easier viewing
        png_file = bmp_file.replace('.bmp', '.png')
        img.save(png_file)
        print(f"\n✓ Converted to PNG: {png_file}")
        
        # Check if it's a valid image or just binary data
        if img.size[0] > 0 and img.size[1] > 0:
            print(f"\n✓ Valid image dimensions detected")
        else:
            print(f"\n⚠ Warning: Invalid image dimensions")
        
    except Exception as e:
        print(f"\n✗ Could not open as image: {e}")
        print(f"  This might be binary data, not a real BMP file")
        
        # Check file header
        with open(bmp_file, 'rb') as f:
            header = f.read(54)  # BMP header is typically 54 bytes
            print(f"\nFile header (hex): {header[:20].hex()}")
            print(f"  Signature: {header[:2]}")
            
            if header[:2] == b'BM':
                # Try to read BMP header fields
                file_size = int.from_bytes(header[2:6], byteorder='little')
                data_offset = int.from_bytes(header[10:14], byteorder='little')
                print(f"  Declared file size: {file_size} bytes")
                print(f"  Data offset: {data_offset} bytes")
                print(f"  Actual file size: {os.path.getsize(bmp_file)} bytes")
                
                if file_size != os.path.getsize(bmp_file):
                    print(f"  ⚠ Warning: Size mismatch - may not be valid BMP")

if __name__ == "__main__":
    main()


