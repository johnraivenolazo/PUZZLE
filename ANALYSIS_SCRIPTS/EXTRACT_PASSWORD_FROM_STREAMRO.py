#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EXTRACT PASSWORD FROM streamro.txt JSON DATA
"""

import json
import re
import binascii
import zipfile
import os

print("=" * 80)
print("EXTRACTING PASSWORD FROM streamro.txt")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

# Read the file
with open("streamro.txt", 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# Extract all hex strings
hex_pattern = re.compile(r'[0-9A-Fa-f]{20,}')
hex_matches = hex_pattern.findall(content)

print(f"\nFound {len(hex_matches)} hex strings")

# Decode all hex strings
decoded_strings = []
for hex_str in hex_matches:
    try:
        if len(hex_str) % 2 == 0:
            decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
            if decoded.isprintable() and len(decoded) > 3:
                decoded_strings.append((hex_str, decoded))
                print(f"\nHex: {hex_str[:50]}...")
                print(f"Decoded: {decoded[:100]}")
    except:
        pass

# Extract specific hex strings from the user's paste
print("\n" + "=" * 80)
print("DECODING SPECIFIC HEX STRINGS FROM PASTE")
print("=" * 80)

specific_hex_strings = [
    "F3A2C1B2445346494A4633333941534B44534144",
    "544845524F4144544845524F4144544845524F4144544845524F4144544845524F4144544845524F4144",
    "7468697369736E6F7474686570617373776F72640A",
    "646F20796F75206B6E6F7720776869636820726F6164206C65616473207",
    "77686174277320696E636F6D70726568656E7369626C653F",
]

password_candidates = []

for hex_str in specific_hex_strings:
    try:
        decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
        print(f"\n{hex_str}")
        print(f"  -> {decoded}")
        
        # Try variations
        if decoded.isprintable():
            password_candidates.append(decoded.strip())
            password_candidates.append(decoded.strip().lower())
            password_candidates.append(decoded.strip().upper())
            
            # Extract alphanumeric parts
            alnum = re.sub(r'[^a-zA-Z0-9]', '', decoded)
            if alnum and len(alnum) >= 4:
                password_candidates.append(alnum)
                password_candidates.append(alnum.lower())
                password_candidates.append(alnum.upper())
    except Exception as e:
        print(f"  Error decoding: {e}")

# Also look for the "R0A̸D̸6̷1̴2̷0" pattern - it might be ROAD6120 with strikethrough
print("\n" + "=" * 80)
print("LOOKING FOR PATTERNS IN THE DATA")
print("=" * 80)

# Search for ROAD6120 variations
road_patterns = re.findall(r'R[0O]A[D0][\s\S]{0,10}6[\s\S]{0,10}1[\s\S]{0,10}2[\s\S]{0,10}0', content, re.IGNORECASE)
if road_patterns:
    print(f"Found ROAD6120-like patterns: {road_patterns[:5]}")

# Extract all potential passwords from the JSON structure
print("\n" + "=" * 80)
print("EXTRACTING ALL POTENTIAL PASSWORDS")
print("=" * 80)

# Look for strings that look like passwords in the JSON
json_strings = re.findall(r'["\']([A-Za-z0-9_\-]{8,30})["\']', content)
unique_strings = set(json_strings)

# Filter out common code words
code_words = {'function', 'return', 'var', 'let', 'const', 'this', 'null', 'undefined', 'true', 'false'}
potential_passwords = [s for s in unique_strings if s.lower() not in code_words and len(s) >= 4]

print(f"Found {len(potential_passwords)} potential password strings")

# Add all candidates
all_candidates = set(password_candidates)
all_candidates.update(potential_passwords[:100])  # Limit to avoid too many

# Add specific ones we know
all_candidates.add("ROAD6120")
all_candidates.add("road6120")
all_candidates.add("THEROAD")
all_candidates.add("theroad")

# Try to extract from the first hex string
first_hex = "F3A2C1B2445346494A4633333941534B44534144"
try:
    decoded_first = binascii.unhexlify(first_hex).decode('utf-8', errors='ignore')
    print(f"\nFirst hex string: {first_hex}")
    print(f"Decoded: {decoded_first}")
    if decoded_first.isprintable():
        all_candidates.add(decoded_first)
        all_candidates.add(decoded_first.lower())
        all_candidates.add(decoded_first.upper())
except:
    pass

# Try the second hex string (looks like repeated THEROAD)
second_hex = "544845524F4144544845524F4144544845524F4144544845524F4144544845524F4144544845524F4144"
try:
    decoded_second = binascii.unhexlify(second_hex).decode('utf-8', errors='ignore')
    print(f"\nSecond hex string: {second_hex[:50]}...")
    print(f"Decoded: {decoded_second}")
    if decoded_second.isprintable():
        # Extract unique part
        if "THEROAD" in decoded_second.upper():
            all_candidates.add("THEROAD")
            all_candidates.add("theroad")
            all_candidates.add("TheRoad")
except:
    pass

print(f"\nTotal candidates to try: {len(all_candidates)}")

# ============================================================================
# TRY ALL PASSWORDS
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
            found = True
            break
    except:
        pass
    
    if (i + 1) % 50 == 0:
        print(f"  Tried {i+1}/{len(all_candidates)}...")

if not found:
    print("\nPassword not found in decoded strings.")
    print("\nTrying the hex strings themselves as passwords...")
    
    # Try hex strings as passwords
    for hex_str in specific_hex_strings:
        try:
            with zipfile.ZipFile(zip_file, 'r') as zf:
                zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=hex_str.encode('utf-8'))
                print(f"\n***** SUCCESS! PASSWORD FOUND: '{hex_str}' *****")
                found = True
                break
        except:
            pass

if found:
    print("\n" + "=" * 80)
    print("PASSWORD FOUND! ZIP EXTRACTED!")
    print("=" * 80)
else:
    print("\n" + "=" * 80)
    print("PASSWORD NOT FOUND")
    print("=" * 80)
    print("\nDecoded strings found:")
    for hex_str, decoded in decoded_strings[:10]:
        print(f"  {hex_str[:30]}... -> {decoded[:50]}...")



