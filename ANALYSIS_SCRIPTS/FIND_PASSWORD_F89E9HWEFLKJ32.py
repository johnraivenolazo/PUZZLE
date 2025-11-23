#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Find password for F89E9HWEFLKJ32.zip
Based on journal clues and patterns
"""

import zipfile
import re

zip_file = "F89E9HWEFLKJ32.zip"

# Build comprehensive password list based on clues
passwords = []

# 1. From journal Day 67
passwords.extend([
    "thedenisopen",
    "THEDENISOPEN",
    "TheDenIsOpen",
    "the den is open",
    "THE DEN IS OPEN",
])

# 2. From garbled text in journal
passwords.extend([
    "thisisopen",
    "THISISOPEN",
    "this is open",
    "THIS IS OPEN",
    "thedenisopen_",
    "thisisopen_",
])

# 3. From journal Day 75: "It knows the code. It is the code."
passwords.extend([
    "thecode",
    "THECODE",
    "itisthecode",
    "ITISTHECODE",
    "code",
    "CODE",
])

# 4. From journal Day 84: [REDACTED] section
# We already checked this, but let's try variations
passwords.extend([
    "redacted",
    "REDACTED",
])

# 5. Filename-based
filename = "F89E9HWEFLKJ32"
passwords.extend([
    filename,
    filename.lower(),
    filename.upper(),
])

# 6. Pattern: Similar to ROAD6120 from "WHERE THE ROAD LEADS"
# Maybe something like "DEN" + numbers?
passwords.extend([
    "DEN133",  # Den 13 from journal
    "den133",
    "DEN13",
    "den13",
    "DENISOPEN133",
    "DENISOPEN13",
])

# 7. From journal Day 63: "It is the den"
passwords.extend([
    "itistheden",
    "ITISTHEDEN",
    "it is the den",
    "IT IS THE DEN",
])

# 8. From journal Day 88: "Den is not a place"
passwords.extend([
    "denisnotaplace",
    "DENISNOTAPLACE",
])

# 9. Journal author/clue
passwords.extend([
    "kessler",
    "KESSLER",
    "DrKessler",
])

# 10. Maybe filename is encoded? Try reading it differently
# F89E9HWEFLKJ32 - if we take letters only: FEWFLKJ
# Or if we split: F89 E9 HWEFLKJ32
passwords.extend([
    "FEWFLKJ",
    "fewflkj",
    "F89E9",
    "HWEFLKJ32",
])

# 11. Day numbers from journal
passwords.extend([
    "47",  # Day 47
    "51",  # Day 51
    "67",  # Day 67 (solution day)
    "84",  # Day 84 ([REDACTED] day)
    "88",  # Day 88
])

# 12. Combination patterns
passwords.extend([
    "thedenisopen67",
    "thedenisopen84",
    "den67",
    "den84",
])

print("=" * 80)
print(f"TRYING PASSWORDS FOR {zip_file}")
print("=" * 80)
print(f"\nTotal passwords to try: {len(passwords)}\n")

success = False

try:
    with zipfile.ZipFile(zip_file, 'r') as z:
        # Check what's inside
        files = z.namelist()
        print(f"Files in ZIP: {files}\n")
        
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
                if i % 20 == 0:  # Print progress every 20 attempts
                    print(f"  Tried {i}/{len(passwords)} passwords...", end='\r')
                continue
        
        if not success:
            print(f"\n❌ None of {len(passwords)} passwords worked.")
            print(f"\nLet me check the filename pattern more carefully...")
            
            # Try to decode filename as hex or base64
            print(f"\nAnalyzing filename: {filename}")
            
            # Check if it's hex
            try:
                if all(c in '0123456789ABCDEFabcdef' for c in filename):
                    decoded_hex = bytes.fromhex(filename).decode('utf-8', errors='ignore')
                    if decoded_hex.isprintable() and len(decoded_hex) > 2:
                        print(f"  Hex decoded: {decoded_hex}")
                        try:
                            z.extractall("F89E9HWEFLKJ32_EXTRACTED", pwd=decoded_hex.encode('utf-8'))
                            print(f"  ✅ SUCCESS with hex decoded!")
                            success = True
                        except:
                            pass
            except:
                pass
            
            if not success:
                print(f"\nNeed more clues or different approach...")

except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 80)

