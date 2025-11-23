#!/usr/bin/env python3
"""
Analyze filename F89E9HWEFLKJ32 for password patterns
"""

import zipfile
import os
import re

zip_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32.zip"

def try_password(password, zip_file):
    """Try to extract ZIP with password"""
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("DOWNLOADED_FILES/F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
            print(f"\n{'='*70}")
            print(f"✓✓✓ SUCCESS! PASSWORD: {password}")
            print(f"{'='*70}\n")
            return True
    except:
        return False

filename = "F89E9HWEFLKJ32"

print("=" * 70)
print("ANALYZING FILENAME: F89E9HWEFLKJ32")
print("=" * 70)

# Extract letters and numbers separately
letters = re.findall(r'[A-Za-z]', filename)
numbers = re.findall(r'\d', filename)

print(f"\nLetters: {''.join(letters)}")
print(f"Numbers: {''.join(numbers)}")

passwords_to_try = []

# Method 1: Original and variations
passwords_to_try.extend([filename, filename.lower(), filename.upper()])

# Method 2: Reverse
passwords_to_try.extend([filename[::-1], filename[::-1].lower(), filename[::-1].upper()])

# Method 3: Letters only
letters_str = ''.join(letters)
passwords_to_try.extend([letters_str, letters_str.lower(), letters_str.upper(), letters_str[::-1]])

# Method 4: Numbers only
numbers_str = ''.join(numbers)
passwords_to_try.extend([numbers_str, numbers_str[::-1]])

# Method 5: Split at 9 (F89 E9 HWEFLKJ32)
parts = re.split(r'9', filename)
if len(parts) > 1:
    for part in parts:
        if part:
            passwords_to_try.extend([part, part.lower(), part.upper()])

# Method 6: Try interpreting as hex
try:
    # F89E9H -> hex decode
    if len(filename) >= 6:
        hex_part = filename[:6]
        try:
            decoded = bytes.fromhex(hex_part).decode('utf-8', errors='ignore')
            if decoded and decoded.isprintable():
                passwords_to_try.append(decoded)
        except:
            pass
except:
    pass

# Method 7: Keyboard pattern analysis
# F-9-8-E-9-H-W-E-F-L-K-J-3-2
# Maybe it's a keyboard pattern?

# Method 8: Combine with common words
common_words = ["open", "den", "password", "zip", "file", "1987", "watts", "bearden"]
for word in common_words:
    passwords_to_try.extend([
        filename + word,
        word + filename,
        filename + "_" + word,
        word + "_" + filename
    ])

# Method 9: Try as Base64 (if we treat as base64 string)
try:
    import base64
    # Pad if needed
    base64_str = filename + "=="
    try:
        decoded = base64.b64decode(base64_str).decode('utf-8', errors='ignore')
        if decoded and all(c.isprintable() for c in decoded):
            passwords_to_try.append(decoded)
    except:
        pass
except:
    pass

# Method 10: Look for word patterns in letters
# HWEFLKJ -> maybe an anagram or word?
from itertools import permutations
# Too many permutations, skip

# Try all passwords
print(f"\nTrying {len(set(passwords_to_try))} password variations...\n")

tried = set()
for password in passwords_to_try:
    if password and password not in tried:
        tried.add(password)
        if len(password) >= 3:  # Minimum length
            print(f"  Trying: '{password[:30]}'")
            if try_password(password, zip_file):
                exit(0)

print("\n" + "=" * 70)
print("NO PASSWORD FOUND FROM FILENAME ANALYSIS")
print("=" * 70)


