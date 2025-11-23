#!/usr/bin/env python3
"""
Analyze filename F89E9HWEFLKJ32 for password clues
Try different decoding methods and patterns
"""

import base64
import binascii
import re

filename = "F89E9HWEFLKJ32"
zip_path = "F89E9HWEFLKJ32.zip"

print("=" * 70)
print("ANALYZING FILENAME FOR PASSWORD CLUES")
print("=" * 70)

print(f"\nFilename: {filename}")
print(f"Length: {len(filename)} characters")

# Method 1: Check if it's hex
print("\n" + "=" * 70)
print("METHOD 1: Hex Decoding")
print("=" * 70)
try:
    if all(c in '0123456789ABCDEF' for c in filename):
        decoded = bytes.fromhex(filename).decode('utf-8', errors='ignore')
        print(f"  Decoded as hex: {decoded}")
        # Try as password
        import zipfile
        try:
            with zipfile.ZipFile(zip_path, 'r') as zf:
                zf.extractall("test_extract", pwd=decoded.encode('utf-8'))
                print(f"  ✅ PASSWORD FOUND: {decoded}")
        except:
            pass
except Exception as e:
    print(f"  Not valid hex: {e}")

# Method 2: Base64
print("\n" + "=" * 70)
print("METHOD 2: Base64 Decoding")
print("=" * 70)
for padding in ['', '=', '==', '===']:
    try:
        decoded = base64.b64decode(filename + padding).decode('utf-8', errors='ignore')
        if decoded.isprintable() and len(decoded) > 3:
            print(f"  With padding '{padding}': {decoded}")
            # Try as password
            import zipfile
            try:
                with zipfile.ZipFile(zip_path, 'r') as zf:
                    zf.extractall("test_extract", pwd=decoded.encode('utf-8'))
                    print(f"  ✅ PASSWORD FOUND: {decoded}")
            except:
                pass
    except:
        pass

# Method 3: Extract numbers and letters separately
print("\n" + "=" * 70)
print("METHOD 3: Pattern Analysis")
print("=" * 70)
numbers = re.findall(r'\d+', filename)
letters = re.findall(r'[A-Z]+', filename)

print(f"  Numbers: {numbers}")
print(f"  Letters: {letters}")

# Maybe it's a code where numbers = date?
if len(numbers) >= 2:
    print(f"\n  Possible date interpretations:")
    # F89E9HWEFLKJ32
    # Maybe F=?, 89=?, E=?, 9=?, H=?, W=?, E=?, F=?, L=?, K=?, J=?, 32=?
    # Or maybe it's grouped differently
    
# Method 4: Try reading it as coordinates or references
print("\n" + "=" * 70)
print("METHOD 4: Try as Reference Code")
print("=" * 70)

# Maybe F89E9HWEFLKJ32 relates to:
# - F = Frame? File?
# - 89 = something
# - E9 = hex for 233?
# - H = Hour?
# - W = Watts?
# - E = East?
# - F = Frame?
# - L = Location?
# - K = Kessler?
# - J = J (from Watts J)?
# - 32 = something

# Try extracting meaningful parts
parts = re.findall(r'[A-Z]\d+|[A-Z]+|\d+', filename)
print(f"  Parts: {parts}")

# Method 5: Try common password patterns
print("\n" + "=" * 70)
print("METHOD 5: Try Common Patterns")
print("=" * 70)

pattern_passwords = [
    filename.lower(),
    filename.upper(),
    filename[::-1],  # reversed
    filename.replace('F', '').replace('E', '').replace('H', '').replace('W', '').replace('L', '').replace('K', '').replace('J', ''),  # numbers only
    ''.join(re.findall(r'[A-Z]', filename)),  # letters only
    ''.join(re.findall(r'\d', filename)),  # numbers only
]

for pwd in pattern_passwords:
    if len(pwd) > 3:
        print(f"  Trying: {pwd}")
        import zipfile
        try:
            with zipfile.ZipFile(zip_path, 'r') as zf:
                zf.extractall("test_extract", pwd=pwd.encode('utf-8'))
                print(f"  ✅ PASSWORD FOUND: {pwd}")
                break
        except:
            pass

# Method 6: Check if it relates to the date 09-13-1987
print("\n" + "=" * 70)
print("METHOD 6: Date Connection")
print("=" * 70)

# 09-13-1987
# Maybe the filename encodes this date?
# F89E9HWEFLKJ32
# Could 89 = 1989? But date is 1987...
# Could 32 = 32nd day? But 09-13 is September 13...

# Try date-based passwords we haven't tried
date_passwords = [
    "19870913",  # YYYYMMDD
    "19870913watts",
    "19870913jwatts",
    "watts19870913",
    "wattsj19870913",
    "bearden19870913",
    "den1319870913",
    "09131987wattsj",
    "wattsj09131987",
]

import zipfile
import os
if not os.path.exists("test_extract"):
    os.makedirs("test_extract")

for pwd in date_passwords:
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall("test_extract", pwd=pwd.encode('utf-8'))
            print(f"  ✅ PASSWORD FOUND: {pwd}")
            break
    except:
        pass

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print("""
If password still not found, check:
1. Google Drive folder description/comments for password hint
2. The PDF filename might contain a clue
3. Check if there are other files in the Drive folder with hints
4. The password might be in a different format entirely
""")

print("=" * 70)




