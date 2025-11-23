#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Try password candidates from filename analysis
"""

import zipfile
import re

zip_file = "F89E9HWEFLKJ32.zip"
filename = "F89E9HWEFLKJ32"

letters = re.sub(r'[^A-Za-z]', '', filename)  # FEHWEFLKJ
numbers = re.sub(r'[^0-9]', '', filename)  # 89932

# Password candidates from analysis
passwords = [
    # Letters only
    letters.lower(),  # fehweflkj
    letters.upper(),  # FEHWEFLKJ
    letters,  # FEHWEFLKJ
    
    # Letters backwards
    letters[::-1].lower(),  # jklfewhef
    letters[::-1].upper(),  # JKLFEWHEF
    letters[::-1],  # JKLFEWHEF
    
    # Numbers only
    numbers,  # 89932
    numbers[::-1],  # 23998
    
    # Split by numbers: F, E, HWEFLKJ
    "FE",
    "EHWEFLKJ",
    "HWEFLKJ",
    "hweflkj",
    "HWEFLKJ32",
    "hweflkj32",
    
    # Split parts
    "F89",
    "E9",
    "E9H",
    "WEF",
    "LKJ",
    "32",
    
    # Combinations
    f"{letters.lower()}{numbers}",  # fehweflkj89932
    f"{numbers}{letters.lower()}",  # 89932fehweflkj
    f"{letters[::-1].lower()}{numbers}",  # jklfewhef89932
    
    # From analysis: split by numbers gives F, E, HWEFLKJ
    "FEHWEFLKJ",
    "fehw",
    "eflk",
    "jhw",
    
    # Try reading backwards completely
    filename[::-1].lower(),  # 23jklfewh9e98f
    filename.lower(),  # f89e9hweflkj32
]

print("=" * 80)
print("TRYING FILENAME PASSWORD CANDIDATES")
print("=" * 80)
print(f"Filename: {filename}")
print(f"Letters: {letters}")
print(f"Numbers: {numbers}")
print(f"Total candidates: {len(passwords)}\n")

success = False

try:
    with zipfile.ZipFile(zip_file, 'r') as z:
        for i, password in enumerate(passwords, 1):
            try:
                password_bytes = password.encode('utf-8')
                z.extractall("F89E9HWEFLKJ32_EXTRACTED", pwd=password_bytes)
                print(f"✅✅✅ SUCCESS! ✅✅✅")
                print(f"Password is: '{password}'")
                success = True
                break
            except Exception as e:
                if i % 5 == 0:
                    print(f"  Tried {i}/{len(passwords)}...", end='\r')
                continue
        
        if not success:
            print(f"\n❌ None of {len(passwords)} filename-based passwords worked.")
            print(f"\nLet me check if letters form an anagram...")

except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 80)

