#!/usr/bin/env python3
"""
DECODE BASE64 FROM XMP METADATA - FOUND HIDDEN LINK!
"""

import base64

print("=" * 70)
print("DECODING BASE64 FROM XMP METADATA")
print("=" * 70)

# Base64 string found in XMP UserComment
base64_string = "aHR0cHM6Ly9kb2NzLmdvb2dsZS5jb20vZG9jdW1lbnQvZC8xd09PcDB4Q0ZNZGZYRjlkaWFueVlVbHFSczBMSl9keEdtam0xRi1YTEFiVS9lZGl0P3VzcD1zaGFyaW5n"

print(f"\nBase64 string found in XMP UserComment:")
print(f"{base64_string}")

try:
    decoded = base64.b64decode(base64_string).decode('utf-8')
    print(f"\n✓✓✓ DECODED LINK:")
    print(f"{decoded}")
    
    print("\n" + "=" * 70)
    print("🎉 HIDDEN GOOGLE DOCS LINK FOUND! 🎉")
    print("=" * 70)
    print(f"\nThis is the NEXT STEP in the puzzle!")
    print(f"\nLink: {decoded}")
    print("\nThis link was hidden in the XMP metadata of camera_frame_15.png!")
    print("It's in the UserComment field, encoded in Base64!")
    
    # Also found in XMP:
    print("\n" + "=" * 70)
    print("OTHER XMP METADATA FOUND:")
    print("=" * 70)
    print("Creator: Mary Collin Hampershire")
    print("Rights: Bickend Forestries Inc.")
    print("Date: 2003-10-14T08:51:44.281")
    
    print("\n" + "=" * 70)
    print("NEXT STEP:")
    print("=" * 70)
    print(f"Open this Google Docs link: {decoded}")
    print("This is likely the FINAL submission instructions!")
    
except Exception as e:
    print(f"\n✗ Error decoding: {e}")

print("\n" + "=" * 70)




