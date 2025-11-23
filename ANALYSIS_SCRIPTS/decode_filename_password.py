#!/usr/bin/env python3
"""
Decode F89E9HWEFLKJ32 in various ways - maybe it IS the password or contains it
Also try the filename itself as password in different formats
"""

import zipfile
import os
import base64
import binascii
import re

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"
filename = "F89E9HWEFLKJ32"

print("=" * 70)
print("DECODING FILENAME: F89E9HWEFLKJ32")
print("=" * 70)

# Method 1: Try filename as password directly
print("\nMETHOD 1: Filename as password")
print("-" * 70)
filename_passwords = [
    filename,
    filename.lower(),
    filename.upper(),
    filename[::-1],  # reversed
]

# Method 2: Try hex decoding
print("\nMETHOD 2: Hex Decoding")
print("-" * 70)
hex_decoded = []
try:
    # Check if it's valid hex
    if all(c in '0123456789ABCDEF' for c in filename):
        decoded = bytes.fromhex(filename).decode('utf-8', errors='ignore')
        print(f"  As hex: {decoded}")
        hex_decoded.append(decoded)
        filename_passwords.append(decoded)
        filename_passwords.append(decoded.lower())
        filename_passwords.append(decoded.upper())
except Exception as e:
    print(f"  Not valid hex: {e}")

# Method 3: Base64 decoding
print("\nMETHOD 3: Base64 Decoding")
print("-" * 70)
for padding in ['', '=', '==', '===']:
    try:
        decoded = base64.b64decode(filename + padding).decode('utf-8', errors='ignore')
        if decoded.isprintable() and len(decoded) > 0:
            print(f"  With padding '{padding}': {decoded}")
            filename_passwords.append(decoded)
            filename_passwords.append(decoded.lower())
            filename_passwords.append(decoded.upper())
    except:
        pass

# Method 4: Extract parts
print("\nMETHOD 4: Extract Parts")
print("-" * 70)
# F89E9HWEFLKJ32
# Maybe F=?, 89=?, E=?, 9=?, H=?, W=?, E=?, F=?, L=?, K=?, J=?, 32=?
parts = re.findall(r'[A-Z]\d+|\d+[A-Z]|[A-Z]+|\d+', filename)
print(f"  Parts: {parts}")

# Extract just numbers
numbers = ''.join(re.findall(r'\d', filename))
print(f"  Numbers only: {numbers}")
filename_passwords.append(numbers)

# Extract just letters
letters = ''.join(re.findall(r'[A-Z]', filename))
print(f"  Letters only: {letters}")
filename_passwords.append(letters)
filename_passwords.append(letters.lower())

# Method 5: Try as coordinates or codes
print("\nMETHOD 5: Pattern Analysis")
print("-" * 70)
# F89E9HWEFLKJ32
# Maybe it's grouped: F89 E9H WEF LKJ 32
groups = [filename[i:i+3] for i in range(0, len(filename), 3)]
print(f"  Groups of 3: {groups}")

# Maybe it's: F 89 E 9 H W E F L K J 32
individual = list(filename)
print(f"  Individual chars: {individual}")

# Method 6: Try common patterns
print("\nMETHOD 6: Common Patterns")
print("-" * 70)
pattern_passwords = [
    filename.lower(),
    filename.upper(),
    filename.replace('F', '').replace('E', '').replace('H', '').replace('W', '').replace('L', '').replace('K', '').replace('J', ''),  # numbers
    ''.join(re.findall(r'[A-Z]', filename)),  # letters only
    ''.join(re.findall(r'\d', filename)),  # numbers only
    filename[:7],  # first half
    filename[7:],  # second half
]

# Method 7: Try as date/code combination
print("\nMETHOD 7: Date/Code Combinations")
print("-" * 70)
# Maybe 89 = 1989? But report date is 1987...
# Maybe 32 = something?
# Maybe F89E9H = something, WEFLKJ = something, 32 = something?

# Try all unique passwords
all_passwords = list(set(filename_passwords + pattern_passwords))
print(f"\nTotal unique passwords to try: {len(all_passwords)}")

# Now try extracting ZIP
print("\n" + "=" * 70)
print("TRYING ALL DECODED PASSWORDS")
print("=" * 70)

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(all_passwords, 1):
    if not password:  # Skip empty
        continue
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"\n✅✅✅ SUCCESS! Password found: '{password}' ✅✅✅")
            print(f"Attempt #{i}")
            success = True
            
            print("\n" + "=" * 70)
            print("EXTRACTED FILES:")
            print("=" * 70)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    size = os.path.getsize(file_path)
                    print(f"  - {rel_path} ({size:,} bytes)")
            break
    except RuntimeError:
        if i % 5 == 0:
            print(f"  Attempted {i} passwords...")
        pass
    except Exception as e:
        if "password" not in str(e).lower() and "Bad" not in str(e):
            print(f"  Error with '{password}': {e}")

if not success:
    print(f"\n❌ Tried {len(all_passwords)} filename-based passwords - not found")
    print("\n" + "=" * 70)
    print("FILENAME DECODING COMPLETE")
    print("=" * 70)
    print("""
The filename 'F89E9HWEFLKJ32' does not decode to a valid password.

PLEASE CHECK:
1. ✅ Are there OTHER FILES in the folder?
2. ✅ Maybe the password is written somewhere else?
3. ✅ Ask your professor for the password
4. ✅ Check if there's a README or instructions file

The password might be:
- In another file in the same folder
- Given separately by your professor
- In assignment instructions
- Something very simple we haven't tried
""")

print("\n" + "=" * 70)




