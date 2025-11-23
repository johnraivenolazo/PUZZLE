#!/usr/bin/env python3
"""
DECODE FILENAME: u8x31u98x11xx12
Try all possible decoding methods
"""

import urllib.parse
import binascii
import base64

print("=" * 80)
print("DECODING FILENAME: u8x31u98x11xx12")
print("=" * 80)

filename = "u8x31u98x11xx12"

print(f"\nFilename: {filename}\n")

# Method 1: URL Decoding
print("=" * 80)
print("METHOD 1: URL DECODING")
print("=" * 80)

try:
    decoded = urllib.parse.unquote(filename)
    print(f"URL decoded: {decoded}")
    if decoded != filename:
        print("-> Different from original!")
except Exception as e:
    print(f"Error: {e}")

# Method 2: Hex Decoding
print("\n" + "=" * 80)
print("METHOD 2: HEX DECODING")
print("=" * 80)

try:
    # Try removing 'u' and 'x' patterns
    clean = filename.replace('u', '').replace('x', '')
    if all(c in '0123456789abcdefABCDEF' for c in clean):
        decoded = binascii.unhexlify(clean).decode('utf-8', errors='ignore')
        print(f"Hex decoded (clean): {decoded}")
except Exception as e:
    print(f"Error: {e}")

# Try each part
parts = ['u8x31', 'u98x11', 'xx12']
print(f"\nTrying parts individually:")
for part in parts:
    try:
        clean = part.replace('u', '').replace('x', '')
        if len(clean) >= 2 and all(c in '0123456789abcdefABCDEF' for c in clean):
            decoded = binascii.unhexlify(clean[:len(clean)//2*2]).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                print(f"  {part} -> {clean} -> {decoded}")
    except:
        pass

# Method 3: Base64 Decoding
print("\n" + "=" * 80)
print("METHOD 3: BASE64 DECODING")
print("=" * 80)

try:
    # Try direct
    decoded = base64.b64decode(filename + '==').decode('utf-8', errors='ignore')
    if any(c.isprintable() for c in decoded):
        print(f"Base64 decoded: {decoded}")
except:
    pass

# Method 4: ASCII/Character Analysis
print("\n" + "=" * 80)
print("METHOD 4: ASCII/CHARACTER ANALYSIS")
print("=" * 80)

# Extract numbers
numbers = ''.join([c for c in filename if c.isdigit()])
print(f"Numbers only: {numbers}")

# Extract letters
letters = ''.join([c for c in filename if c.isalpha()])
print(f"Letters only: {letters}")

# Method 5: Pattern Analysis
print("\n" + "=" * 80)
print("METHOD 5: PATTERN ANALYSIS")
print("=" * 80)

print(f"Pattern: {filename}")
print(f"  Length: {len(filename)}")
print(f"  Has 'u8x': {'u8x' in filename}")
print(f"  Has 'x': {filename.count('x')} times")
print(f"  Has 'u': {filename.count('u')} times")

# Method 6: URL Encoding Pattern
print("\n" + "=" * 80)
print("METHOD 6: URL ENCODING PATTERN")
print("=" * 80)

# If it's URL-encoded characters
# %u8x31 = Unicode character?
# Try different interpretations
if 'u8x' in filename or 'u9' in filename:
    print("Looks like URL-encoded Unicode pattern")
    print("u8x might mean: %u + 8 + x (hex)")
    
    # Try extracting hex values
    hex_pattern = filename.replace('u', '').replace('x', '')
    print(f"Extracted pattern: {hex_pattern}")

# Method 7: Check if it's a Google Drive file ID
print("\n" + "=" * 80)
print("METHOD 7: GOOGLE DRIVE FILE ID CHECK")
print("=" * 80)

# Google Drive file IDs are usually 33 chars, alphanumeric
if len(filename) < 44 and any(c.isalnum() for c in filename):
    possible_urls = [
        f"https://drive.google.com/file/d/{filename}/view",
        f"https://drive.google.com/file/d/{filename}/edit",
        f"https://docs.google.com/document/d/{filename}/edit",
        f"https://docs.google.com/forms/d/{filename}/viewform",
    ]
    print("Possible URLs:")
    for url in possible_urls:
        print(f"  -> {url}")

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print("\nTried multiple decoding methods")
print("Check output above for decoded values")

