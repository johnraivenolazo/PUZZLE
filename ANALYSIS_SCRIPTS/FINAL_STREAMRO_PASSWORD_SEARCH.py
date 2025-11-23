#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FINAL PASSWORD SEARCH IN streamro.txt
"""

import re
import binascii
import zipfile
import os

print("=" * 80)
print("FINAL PASSWORD SEARCH IN streamro.txt")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

# Read the entire file
with open("streamro.txt", 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# ============================================================================
# 1. EXTRACT ALL HEX STRINGS AND DECODE
# ============================================================================
print("\nExtracting all hex strings...")
hex_pattern = re.compile(r'[0-9A-Fa-f]{16,}')
hex_matches = hex_pattern.findall(content)

print(f"Found {len(hex_matches)} hex strings")

decoded_passwords = set()

for hex_str in hex_matches[:100]:  # Limit to first 100
    try:
        if len(hex_str) % 2 == 0:
            decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
            if decoded.isprintable() and 4 <= len(decoded) <= 30:
                # Extract alphanumeric parts
                alnum = re.sub(r'[^a-zA-Z0-9]', '', decoded)
                if alnum and len(alnum) >= 4:
                    decoded_passwords.add(alnum)
                    decoded_passwords.add(alnum.lower())
                    decoded_passwords.add(alnum.upper())
    except:
        pass

# ============================================================================
# 2. SPECIFIC CANDIDATES FROM ANALYSIS
# ============================================================================
candidates = set()

# From the paste analysis
candidates.add("DSFIJF339ASKDSAD")
candidates.add("dsfijf339askdsad")
candidates.add("DSFIJF339ASKDSAD".lower())
candidates.add("DSFIJF339ASKDSAD".upper())

# R0AD6120 variations (from cleaned continuation)
candidates.add("R0AD6120")
candidates.add("r0ad6120")
candidates.add("ROAD6120")  # Original first ZIP password
candidates.add("road6120")

# From hex string F3A2C1B2445346494A4633333941534B44534144
candidates.add("F3A2C1B2445346494A4633333941534B44534144")  # Try hex itself
candidates.add("F3A2C1B2445346494A4633333941534B44534144".lower())

# 46F3F variations
candidates.add("46F3F")
candidates.add("46f3f")

# pW variations
candidates.add("_pW")
candidates.add("pW")
candidates.add("_pW-")

# Combine all
all_candidates = candidates | decoded_passwords

print(f"\nTotal candidates: {len(all_candidates)}")

# ============================================================================
# 3. SEARCH FOR SPECIFIC PATTERNS IN FILE
# ============================================================================
print("\nSearching for specific patterns...")

# Search for password-like strings
password_patterns = [
    r'password["\']?\s*[:=]\s*["\']([^"\']{4,30})["\']',
    r'pwd["\']?\s*[:=]\s*["\']([^"\']{4,30})["\']',
    r'pass["\']?\s*[:=]\s*["\']([^"\']{4,30})["\']',
]

for pattern in password_patterns:
    matches = re.findall(pattern, content, re.IGNORECASE)
    for match in matches:
        if match.isalnum() or re.match(r'^[a-zA-Z0-9_\-]+$', match):
            all_candidates.add(match)
            all_candidates.add(match.lower())
            all_candidates.add(match.upper())
            print(f"  Found potential password: {match}")

# ============================================================================
# 4. TRY ALL CANDIDATES
# ============================================================================
print("\n" + "=" * 80)
print("TRYING ALL PASSWORD CANDIDATES")
print("=" * 80)

found = False
for i, pwd in enumerate(sorted(all_candidates, key=len)):
    if not pwd or len(pwd) < 4 or len(pwd) > 50:
        continue
    
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=pwd.encode('utf-8'))
            print(f"\n***** SUCCESS! PASSWORD FOUND: '{pwd}' *****")
            print(f"   Tried {i+1} passwords before finding it!")
            found = True
            break
    except:
        pass
    
    if (i + 1) % 50 == 0:
        print(f"  Tried {i+1}/{len(all_candidates)}...")

if not found:
    print(f"\nTried {len(all_candidates)} passwords - none worked")
    print("\nMost promising candidates were:")
    for pwd in sorted(all_candidates, key=len)[:20]:
        print(f"  - {pwd}")

print("\n" + "=" * 80)



