#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EXTRACT EXACT HEX STRINGS FROM THE JSON DATA USER PASTED
"""

import re
import binascii
import zipfile
import json

print("=" * 80)
print("EXTRACTING EXACT HEX STRINGS FROM JSON DATA")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

# The exact hex strings from the user's paste
exact_hex_strings = [
    "F3A2C1B2445346494A4633333941534B44534144",
    "544845524F4144544845524F4144544845524F4144544845524F4144544845524F4144544845524F4144",
    "7468697369736E6F7474686570617373776F72640A",
    "646F20796F75206B6E6F7720776869636820726F6164206C65616473207",
    "77686174277320696E636F6D70726568656E7369626C653F",
    # From the REF codes in the JSON
    "56A39EBC482F017D6C95A7E0B3D4C1F287A9B0",
    "C21B4F3D6E8A90B7C5A3E1F2D4B6C9E87A5401",
    "8D7C6B5A4F3E2D1C0B9A8F7E6D5C4B3A2109F0",
    "3A21B4C9D8E7F6A5B4C3D2E1F09A8B7C6D5E4F",
    "9F8E7D6C5B4A39281706F5E4D3C2B1A0F9E8D7",
    "D5C4B3A210F9E8D7C6B5A4F3E2D1C0B9A8F7E6",
    "C5B4A393D6E8A90B7C5A3E1F2D4B6C9E87A5401",
    "8E7F6A5A4F3E2D1C0B9A8F7E6D5C4B3A2109F0",
    # From Den 13 tab
    "E9F0A1B2C3D4E5F6A7B8C9D0E1F2A3B4C5D6E7",
    "1A2B3C4D5E6F789A0B1C2D3E4F5A6B7C8D9E0F",
    "765F4E3D2C1B0A9876543210FEDCBA98765F",
    "4D5C6B7A89F0E1D2C3B4A59687F0E1D2C3B4",
    "9F0E1D2C3B4A59687F0E1D2C3B4A59687F0E",
    "F3E2D1C0B9A87F6E5D4C3B2A19087766554433",
]

print(f"Found {len(exact_hex_strings)} exact hex strings from JSON")

# Decode all of them
decoded_passwords = set()

for hex_str in exact_hex_strings:
    try:
        if len(hex_str) % 2 == 0:
            decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
            print(f"\n{hex_str[:40]}...")
            print(f"  -> {decoded[:80]}")
            
            if decoded.isprintable() and len(decoded) > 3:
                # Try the decoded string
                decoded_passwords.add(decoded.strip())
                decoded_passwords.add(decoded.strip().lower())
                decoded_passwords.add(decoded.strip().upper())
                
                # Extract alphanumeric parts
                alnum = re.sub(r'[^a-zA-Z0-9]', '', decoded)
                if alnum and len(alnum) >= 4:
                    decoded_passwords.add(alnum)
                    decoded_passwords.add(alnum.lower())
                    decoded_passwords.add(alnum.upper())
        else:
            # Try padding
            hex_padded = hex_str + "0"
            decoded = binascii.unhexlify(hex_padded).decode('utf-8', errors='ignore')
            if decoded.isprintable() and len(decoded) > 3:
                decoded_passwords.add(decoded.strip())
    except Exception as e:
        pass

# Also try the hex strings themselves as passwords
all_candidates = set(decoded_passwords)
all_candidates.update(exact_hex_strings)
all_candidates.update([h.lower() for h in exact_hex_strings])

# Try specific ones we know about
all_candidates.add("DSFIJF339ASKDSAD")
all_candidates.add("dsfijf339askdsad")
all_candidates.add("THEROAD")
all_candidates.add("theroad")
all_candidates.add("ROAD6120")
all_candidates.add("road6120")

print(f"\nTotal candidates: {len(all_candidates)}")

# ============================================================================
# TRY ALL CANDIDATES
# ============================================================================
print("\n" + "=" * 80)
print("TRYING ALL CANDIDATES")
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
    
    if (i + 1) % 20 == 0:
        print(f"  Tried {i+1}/{len(all_candidates)}...")

if not found:
    print(f"\nTried {len(all_candidates)} passwords - none worked")
    print("\nTop candidates tried:")
    for pwd in sorted(all_candidates, key=len)[:30]:
        if len(pwd) >= 4:
            print(f"  - {pwd}")

print("\n" + "=" * 80)



