#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Try VERY SIMPLE passwords we might have missed
"""

import zipfile

zip_file = "F89E9HWEFLKJ32.zip"

# Super simple passwords
passwords = [
    "",  # No password
    "open",
    "OPEN",
    "Open",
    "den",
    "DEN",
    "Den",
    "pdf",
    "PDF",
    "Pdf",
    "zip",
    "ZIP",
    "pass",
    "PASS",
    "password",
    "PASSWORD",
    "123456",
    "1234",
    "123",
    "67",
    "84",
    "13",
    "den13",
    "DEN13",
    "Den13",
    "den13open",
    "open13",
    "open67",
    "open84",
]

print("=" * 80)
print("TRYING VERY SIMPLE PASSWORDS")
print("=" * 80)
print(f"Total to try: {len(passwords)}\n")

success = False

try:
    with zipfile.ZipFile(zip_file, 'r') as z:
        for i, password in enumerate(passwords, 1):
            try:
                password_bytes = password.encode('utf-8')
                z.extractall("F89E9HWEFLKJ32_EXTRACTED", pwd=password_bytes)
                print(f"✅✅✅ SUCCESS! ✅✅✅")
                print(f"Password is: '{password}' (empty string if blank)")
                success = True
                break
            except Exception as e:
                print(f"  {i}. '{password}' ❌")
                continue
        
        if not success:
            print(f"\n❌ None of {len(passwords)} simple passwords worked.")
            print(f"\n💡 The password is likely:")
            print(f"   1. Hidden in spreadsheet (check browser)")
            print(f"   2. In Google Drive folder description")
            print(f"   3. Given in class/email separately")
            print(f"   4. Very specific phrase from journal")

except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 80)

