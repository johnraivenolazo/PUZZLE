#!/usr/bin/env python3
"""
Try Unicode/hex decoding of filename
"""

filename = "u8x31u98x11xx12.png"
pattern = filename.replace('.png', '')

print("=" * 60)
print("FILENAME UNICODE/HEX DECODING")
print("=" * 60)

# Method 1: Interpret as Unicode escapes
# u8x31 might be \u0031 or U+0031
print("\n1. Unicode escape interpretation:")
# Try replacing u with \u and x with 0x
import re

# Pattern: u8x31 -> \u0831 or U+0831
parts = re.split(r'[ux]+', pattern)
print(f"  Split pattern: {parts}")

# Method 2: Extract hex values
hex_values = re.findall(r'[x](\d+)', pattern)
print(f"\n2. Hex values after 'x': {hex_values}")

# Convert hex to decimal and then to characters
print("\n3. Hex to character conversion:")
for hex_val in hex_values:
    try:
        decimal = int(hex_val, 16)
        print(f"  {hex_val} (hex) = {decimal} (dec) = '{chr(decimal) if 32 <= decimal <= 126 else '?'}'")
    except:
        pass

# Method 3: Try URL encoding interpretation
# u8x31 might be %u0031 (URL-encoded Unicode)
print("\n4. URL encoding interpretation:")
# Replace u with %u
url_pattern = pattern.replace('u', '%u').replace('x', '0')
print(f"  As URL-encoded: {url_pattern}")

try:
    import urllib.parse
    decoded = urllib.parse.unquote(url_pattern)
    print(f"  Decoded: {decoded}")
except:
    pass

# Method 5: Numbers might be coordinates or indices
numbers = [8, 31, 98, 11, 12]
print(f"\n5. Alternative interpretations of numbers {numbers}:")
print(f"  As alphabet positions (mod 26): {[chr(65 + ((n-1) % 26)) for n in numbers]}")
print(f"  Combined: {''.join([chr(65 + ((n-1) % 26)) for n in numbers])}")

# Method 6: Try reading filename as if it's base64 or other encoding
print("\n6. Base64/encoding attempts:")
try:
    import base64
    # Try base64 decoding
    try:
        decoded_b64 = base64.b64decode(pattern + '==')
        print(f"  Base64 decoded: {decoded_b64}")
    except:
        pass
except:
    pass

# Method 7: Combine numbers in different ways
print("\n7. Number combinations:")
print(f"  As ASCII: {[chr(n) if 32 <= n <= 126 else '?' for n in numbers]}")
print(f"  As string: {''.join([chr(n) if 32 <= n <= 126 else '?' for n in numbers])}")

print("\n" + "=" * 60)




