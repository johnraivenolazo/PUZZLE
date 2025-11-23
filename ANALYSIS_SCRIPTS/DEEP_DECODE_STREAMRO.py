#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DEEP DECODE streamro.txt - FIND THE PASSWORD
"""

import re
import binascii
import zipfile
import os

print("=" * 80)
print("DEEP DECODING streamro.txt FOR PASSWORD")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

# The specific hex string from the user's paste that had an error
# "646F20796F75206B6E6F7720776869636820726F6164206C65616473207" + continuation
# Let me reconstruct it

# From the paste: "646F20796F75206B6E6F7720776869636820726F6164206C65616473207\u003e-\u003e\u003c-46F3F\u003c_pW-\u003eR0A̸D̸6̷1̴2̷0"

# The hex part: "646F20796F75206B6E6F7720776869636820726F6164206C65616473207"
# Then there's: "7\u003e-\u003e\u003c-46F3F\u003c_pW-\u003eR0A̸D̸6̷1̴2̷0"

# Let me try to decode the hex part first
hex_part = "646F20796F75206B6E6F7720776869636820726F6164206C65616473207"
try:
    decoded = binascii.unhexlify(hex_part).decode('utf-8', errors='ignore')
    print(f"Hex part decoded: {decoded}")
except:
    print("Error decoding hex part")

# Now let's look at the continuation: "7\u003e-\u003e\u003c-46F3F\u003c_pW-\u003eR0A̸D̸6̷1̴2̷0"
# \u003e is '>', \u003c is '<'
# So it's: "7>-><-46F3F<_pW->R0A̸D̸6̷1̴2̷0"

# The strikethrough characters might be hiding something
# R0A̸D̸6̷1̴2̷0 - if we remove strikethrough, it's ROAD6120!

# But wait, let's look at "46F3F" - this might be hex!
print("\n" + "=" * 80)
print("ANALYZING THE CONTINUATION STRING")
print("=" * 80)

continuation = "46F3F"
print(f"Continuation hex: {continuation}")

# Try to decode it
try:
    # Pad if needed
    if len(continuation) % 2 == 1:
        continuation_padded = continuation + "0"
    else:
        continuation_padded = continuation
    
    decoded_cont = binascii.unhexlify(continuation_padded).decode('utf-8', errors='ignore')
    print(f"Decoded continuation: {decoded_cont}")
except Exception as e:
    print(f"Error: {e}")

# Let's also try "F3A2C1B2445346494A4633333941534B44534144" more carefully
print("\n" + "=" * 80)
print("ANALYZING FIRST HEX STRING")
print("=" * 80)

first_hex = "F3A2C1B2445346494A4633333941534B44534144"
try:
    decoded_first = binascii.unhexlify(first_hex).decode('utf-8', errors='ignore')
    print(f"First hex: {first_hex}")
    print(f"Decoded: {decoded_first}")
    
    # Try variations
    candidates = [
        decoded_first,
        decoded_first.lower(),
        decoded_first.upper(),
        re.sub(r'[^a-zA-Z0-9]', '', decoded_first),
        re.sub(r'[^a-zA-Z0-9]', '', decoded_first).lower(),
    ]
    
    print(f"\nTrying variations of: {decoded_first}")
    for candidate in candidates:
        if not candidate or len(candidate) < 4:
            continue
        try:
            with zipfile.ZipFile(zip_file, 'r') as zf:
                zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=candidate.encode('utf-8'))
                print(f"  ***** SUCCESS! PASSWORD: '{candidate}' *****")
                exit()
        except:
            pass
except Exception as e:
    print(f"Error: {e}")

# Try "DSFIJF339ASKDSAD" variations
print("\n" + "=" * 80)
print("TRYING DSFIJF339ASKDSAD VARIATIONS")
print("=" * 80)

dsf = "DSFIJF339ASKDSAD"
variations = [
    dsf,
    dsf.lower(),
    dsf.upper(),
    "DSFIJF339ASKDSAD",
    "dsfijf339askdsad",
    # Maybe it's reversed or has parts
    dsf[::-1],
    dsf[:8],  # First 8 chars
    dsf[8:],  # Last part
]

for var in variations:
    if not var or len(var) < 4:
        continue
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=var.encode('utf-8'))
            print(f"  ***** SUCCESS! PASSWORD: '{var}' *****")
            exit()
    except:
        pass

# Try extracting from the full continuation string
print("\n" + "=" * 80)
print("ANALYZING FULL CONTINUATION")
print("=" * 80)

# The full string seems to be: "7>-><-46F3F<_pW->R0A̸D̸6̷1̴2̷0"
# Let's extract potential passwords from it
full_continuation = "7>-><-46F3F<_pW->R0A̸D̸6̷1̴2̷0"

# Remove special characters and strikethrough
clean = re.sub(r'[^\w]', '', full_continuation)
print(f"Cleaned continuation: {clean}")

# Extract parts
parts = re.findall(r'[a-zA-Z0-9]+', full_continuation)
print(f"Parts: {parts}")

# Try combinations
for part in parts:
    if len(part) >= 4:
        try:
            with zipfile.ZipFile(zip_file, 'r') as zf:
                zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=part.encode('utf-8'))
                print(f"  ***** SUCCESS! PASSWORD: '{part}' *****")
                exit()
        except:
            pass

# Try "46F3F" as hex
print("\n" + "=" * 80)
print("TRYING 46F3F AS HEX")
print("=" * 80)

hex_46f3f = "46F3F"
try:
    # Pad to even length
    if len(hex_46f3f) % 2 == 1:
        hex_46f3f_padded = hex_46f3f + "0"
    else:
        hex_46f3f_padded = hex_46f3f
    
    decoded_46f3f = binascii.unhexlify(hex_46f3f_padded).decode('utf-8', errors='ignore')
    print(f"46F3F decoded: {decoded_46f3f}")
    
    if decoded_46f3f.isprintable() and len(decoded_46f3f) >= 4:
        try:
            with zipfile.ZipFile(zip_file, 'r') as zf:
                zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=decoded_46f3f.encode('utf-8'))
                print(f"  ***** SUCCESS! PASSWORD: '{decoded_46f3f}' *****")
                exit()
        except:
            pass
except Exception as e:
    print(f"Error: {e}")

# Try "pW" or "_pW" - maybe it's a password hint
print("\n" + "=" * 80)
print("TRYING _pW VARIATIONS")
print("=" * 80)

pw_variations = ["_pW", "pW", "_pW-", "pW-", "pW->", "_pW->"]
for var in pw_variations:
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=var.encode('utf-8'))
            print(f"  ***** SUCCESS! PASSWORD: '{var}' *****")
            exit()
    except:
        pass

print("\n" + "=" * 80)
print("DEEP DECODE COMPLETE")
print("=" * 80)
print("\nTried:")
print("  - DSFIJF339ASKDSAD and variations")
print("  - 46F3F hex decoding")
print("  - Continuation string parts")
print("  - _pW variations")
print("\nPassword still not found. The password might be:")
print("  1. A combination of these elements")
print("  2. Hidden in a different part of streamro.txt")
print("  3. Encoded in a way we haven't detected")



