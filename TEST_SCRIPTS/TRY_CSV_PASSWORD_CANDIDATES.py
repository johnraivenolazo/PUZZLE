#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Try password candidates found in CSV hex data
"""

import zipfile

zip_file = "F89E9HWEFLKJ32.zip"

# Password candidates from CSV
passwords = [
    # Row 28: B48 decoded
    "QbiAuU9cskqG",
    "qbiauu9cskqg",
    "QbiAuU9cskqG",
    
    # Other decoded hex strings
    "09f3jreoifjlsdfalq23f",
    "ojdfs83f83flfwqdfafs",
    
    # Combined with filename
    "QbiAuU9cskqGF89E9HWEFLKJ32",
    "F89E9HWEFLKJ32QbiAuU9cskqG",
]

print("=" * 80)
print("TRYING PASSWORD CANDIDATES FROM CSV HEX DATA")
print("=" * 80)
print(f"Total passwords to try: {len(passwords)}\n")

success = False

try:
    with zipfile.ZipFile(zip_file, 'r') as z:
        for i, password in enumerate(passwords, 1):
            try:
                password_bytes = password.encode('utf-8')
                z.extractall("F89E9HWEFLKJ32_EXTRACTED", pwd=password_bytes)
                print(f"✅✅✅ SUCCESS! ✅✅✅")
                print(f"Password is: '{password}'")
                print(f"\nFiles extracted to: F89E9HWEFLKJ32_EXTRACTED/")
                success = True
                break
            except Exception as e:
                print(f"  {i}. '{password}' ❌")
                continue
        
        if not success:
            print(f"\n❌ None of {len(passwords)} CSV-based passwords worked.")

except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 80)

