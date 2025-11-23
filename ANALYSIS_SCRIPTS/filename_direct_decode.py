#!/usr/bin/env python3
"""
Try direct extraction from filename pattern
"""

filename = "u8x31u98x11xx12.png"
pattern = filename.replace('.png', '')

print("=" * 60)
print("DIRECT FILENAME PATTERN DECODING")
print("=" * 60)

print(f"\nFilename pattern: {pattern}")
print(f"Length: {len(pattern)}")

# The pattern is: u8x31u98x11xx12
# Breaking it down: u | 8x | 31 | u | 98x | 11 | xx | 12

# Method 1: Extract all characters, ignoring numbers
import re
chars = re.findall(r'[a-z]', pattern)
print(f"\n1. All lowercase letters: {chars}")
print(f"   Combined: {''.join(chars).upper()}")

# Method 2: Read pattern as alternating numbers and letters
# Try splitting by numbers
parts = re.split(r'\d+', pattern)
print(f"\n2. Split by numbers: {parts}")
# Filter out empty strings and combine
letters_only = ''.join([p for p in parts if p and p.isalpha()]).upper()
print(f"   Letters only: {letters_only}")

# Method 3: Read as if it's base36 or similar encoding
# Each segment might encode something

# Method 4: Try reading numbers as pairs
numbers = re.findall(r'\d+', pattern)
print(f"\n3. All numbers: {numbers}")

# What if we read pairs: 83, 19, 81, 11, 21, 2?
# Or: 8, 31, 98, 11, 12 (already did this)

# Method 5: Read pattern position by position, extract meaningful data
print(f"\n4. Character by character:")
for i, char in enumerate(pattern):
    print(f"   Position {i:2d}: '{char}' (ASCII: {ord(char)})")

# Method 6: Try to interpret as Unicode escapes
# u8x31 -> \u0831 or U+0831?
print(f"\n5. Unicode interpretation:")
# Try extracting Unicode values
unicode_pattern = pattern.replace('u', '\\u')
print(f"   Pattern: {unicode_pattern}")

# Method 7: The pattern might encode instructions directly
# If we remove the 'x' separators: u831u981112
# This doesn't seem meaningful

# Method 8: Maybe the pattern itself needs to be read differently
# What if "u8x31" means "u" (URL-encoded marker) + "8" + "x" (hex marker) + "31"?
# Then it would be: u 8 x31 -> URL encoded something with hex 31 = 49 = '1'

# Let's try: extract the hex values and their positions
print(f"\n6. Hex value extraction:")
hex_matches = re.finditer(r'x(\d+)', pattern)
for match in hex_matches:
    hex_val = match.group(1)
    decimal = int(hex_val, 16)
    char = chr(decimal) if 32 <= decimal <= 126 else '?'
    print(f"   x{hex_val} = {decimal} = '{char}'")

print("\n" + "=" * 60)

# Most likely: the numbers [8, 31, 98, 11, 12] are the key
# And HETKL from alphabet positions (mod 26) is the solution




