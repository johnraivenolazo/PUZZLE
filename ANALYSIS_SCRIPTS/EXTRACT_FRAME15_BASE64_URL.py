#!/usr/bin/env python3
"""
Extract and decode the base64 URL from Frame 15 XMP metadata
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import base64
import re

def extract_frame15_base64():
    """Extract base64 string from Frame 15 XMP metadata"""
    xmp_base64 = "aHR0cHM6Ly9kb2NzLmdvb2dsZS5jb20vZG9jdW1lbnQvZC8xd09PcDB4Q0ZNZGZYRjlkaWFueVlVbHFSczBMSl9keEdtam0xRi1YTEFiVS9lZGl0P3VzcD1zaGFyaW5n"
    
    try:
        decoded = base64.b64decode(xmp_base64).decode('utf-8')
        print(f"✓ Decoded URL: {decoded}")
        return decoded
    except Exception as e:
        print(f"Error decoding: {e}")
        return None

def main():
    print("Extracting Base64 URL from Frame 15 XMP Metadata")
    print("="*60)
    
    url = extract_frame15_base64()
    
    if url:
        # Save to file
        output_file = "FINDINGS/FRAME15_XMP_URL_FOUND.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("Frame 15 XMP Metadata - Base64 URL Found\n")
            f.write("="*60 + "\n\n")
            f.write(f"Base64 string: aHR0cHM6Ly9kb2NzLmdvb2dsZS5jb20vZG9jdW1lbnQvZC8xd09PcDB4Q0ZNZGZYRjlkaWFueVlVbHFSczBMSl9keEdtam0xRi1YTEFiVS9lZGl0P3VzcD1zaGFyaW5n\n\n")
            f.write(f"Decoded URL: {url}\n\n")
            f.write("This URL was found in the XMP UserComment field of camera_frame_15.png\n")
            f.write("This could be the submission location!\n")
        
        print(f"\n✓ URL extracted and saved to {output_file}")
        print(f"\n🔗 This might be the submission location! Check this URL:")
        print(f"   {url}")
    else:
        print("\n✗ Failed to decode URL")

if __name__ == "__main__":
    main()


