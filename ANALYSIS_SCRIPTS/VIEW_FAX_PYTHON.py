#!/usr/bin/env python3
"""
Try to view the FAX file using Python (PIL/Pillow)
"""

import os
import sys

def try_pillow():
    """Try using Pillow to open FAX file"""
    try:
        from PIL import Image
        
        fax_file = "/tmp/FAX_file.tiff"
        
        if not os.path.exists(fax_file):
            print(f"✗ File not found: {fax_file}")
            print("   Try extracting again:")
            print("   zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E \"b5,rgba,lsb,xy\" -o /tmp/FAX_file.tiff")
            return False
        
        print(f"Opening: {fax_file}")
        print(f"File size: {os.path.getsize(fax_file)} bytes")
        
        try:
            img = Image.open(fax_file)
            print(f"✓ Opened as image!")
            print(f"  Size: {img.size[0]}x{img.size[1]} pixels")
            print(f"  Mode: {img.mode}")
            print(f"  Format: {img.format}")
            
            # Convert to PNG
            output = "/tmp/FAX_view.png"
            img.save(output, 'PNG')
            print(f"✓ Converted to PNG: {output}")
            print(f"  Output size: {os.path.getsize(output)} bytes")
            
            # Also copy to Windows location
            windows_path = "/mnt/c/Users/aven/Downloads/PUZZLE/FINDINGS/FAX_view.png"
            img.save(windows_path, 'PNG')
            print(f"✓ Copied to: {windows_path}")
            print(f"  You can now open it in Windows!")
            
            return True
            
        except Exception as e:
            print(f"✗ Error opening image: {e}")
            print("  The file might not be a valid TIFF/FAX image")
            
            # Try to check what it actually is
            print("\nChecking file signature...")
            with open(fax_file, 'rb') as f:
                sig = f.read(10)
                print(f"  First 10 bytes (hex): {sig.hex()}")
                print(f"  First 10 bytes (ascii): {sig}")
            
            return False
            
    except ImportError:
        print("✗ PIL/Pillow not installed")
        print("  Install with: pip3 install Pillow")
        print("  Or: python3 -m pip install Pillow")
        return False

def main():
    print("="*60)
    print("VIEW FAX FILE WITH PYTHON")
    print("="*60)
    print()
    
    if try_pillow():
        print("\n✓ Success! Check /tmp/FAX_view.png or FINDINGS/FAX_view.png")
    else:
        print("\n✗ Could not open FAX file")
        print("\nAlternative methods:")
        print("  1. Install ImageMagick: sudo apt install imagemagick")
        print("  2. Copy file to Windows and view there")
        print("  3. Check packed data instead (might have text)")

if __name__ == "__main__":
    main()

