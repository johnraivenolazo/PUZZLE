#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ANALYZE streamro.txt FOR PASSWORD CLUES
"""

import re
import zipfile
import os

print("=" * 80)
print("ANALYZING streamro.txt FOR PASSWORD")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

# Read the file
print("\nReading streamro.txt...")
with open("streamro.txt", 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

print(f"File size: {len(content)} characters")
print(f"File lines: {len(content.splitlines())}")

# ============================================================================
# 1. EXTRACT ALL STRING LITERALS
# ============================================================================
print("\n" + "=" * 80)
print("1. EXTRACTING STRING LITERALS")
print("=" * 80)

# Find all quoted strings
string_patterns = [
    r'"([^"]{4,30})"',  # Double quoted strings
    r"'([^']{4,30})'",  # Single quoted strings
    r'`([^`]{4,30})`',  # Template literals
]

all_strings = set()
for pattern in string_patterns:
    matches = re.findall(pattern, content)
    all_strings.update(matches)

# Filter for potential passwords (alphanumeric, reasonable length)
potential_passwords = []
for s in all_strings:
    # Skip if it's clearly code (has special chars, spaces, etc)
    if re.match(r'^[a-zA-Z0-9_\-]{4,30}$', s):
        if s.lower() not in ['function', 'return', 'var', 'let', 'const', 'this', 'that', 'with', 'from', 'true', 'false', 'null', 'undefined']:
            potential_passwords.append(s)

print(f"Found {len(potential_passwords)} potential password strings")

# ============================================================================
# 2. SEARCH FOR PUZZLE-RELATED KEYWORDS
# ============================================================================
print("\n" + "=" * 80)
print("2. SEARCHING FOR PUZZLE KEYWORDS")
print("=" * 80)

keywords = [
    'F89E9HWEFLKJ32',
    'H1D', 'D17', 'D29', 'D38', 'D3N',
    'B47', 'B48', 'B49',
    'thedenisopen',
    'ROAD6120',
    'watts', 'bearden', '1987',
    'password', 'pass', 'pwd',
    'zip', 'extract', 'unlock',
]

found_keywords = {}
for keyword in keywords:
    pattern = re.compile(re.escape(keyword), re.IGNORECASE)
    matches = pattern.findall(content)
    if matches:
        found_keywords[keyword] = len(matches)
        # Get context around matches
        for match in re.finditer(pattern, content):
            start = max(0, match.start() - 50)
            end = min(len(content), match.end() + 50)
            context = content[start:end]
            print(f"\nFound '{keyword}' in context:")
            print(f"  ...{context}...")

# ============================================================================
# 3. EXTRACT BASE64-LIKE STRINGS
# ============================================================================
print("\n" + "=" * 80)
print("3. EXTRACTING BASE64-LIKE STRINGS")
print("=" * 80)

base64_pattern = re.compile(r'[A-Za-z0-9+/]{20,}={0,2}')
base64_matches = base64_pattern.findall(content)
print(f"Found {len(base64_matches)} base64-like strings")

# Try decoding some
import base64
for b64_str in base64_matches[:20]:  # Limit to first 20
    try:
        decoded = base64.b64decode(b64_str).decode('utf-8', errors='ignore')
        if decoded.isprintable() and 4 <= len(decoded) <= 30:
            print(f"  Decoded: {decoded}")
            potential_passwords.append(decoded)
    except:
        pass

# ============================================================================
# 4. EXTRACT HEX STRINGS
# ============================================================================
print("\n" + "=" * 80)
print("4. EXTRACTING HEX STRINGS")
print("=" * 80)

hex_pattern = re.compile(r'[0-9A-Fa-f]{8,}')
hex_matches = hex_pattern.findall(content)
print(f"Found {len(hex_matches)} hex-like strings")

# Try decoding some
import binascii
for hex_str in hex_matches[:20]:  # Limit to first 20
    try:
        if len(hex_str) % 2 == 0:
            decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
            if decoded.isprintable() and 4 <= len(decoded) <= 30:
                print(f"  Decoded: {decoded}")
                potential_passwords.append(decoded)
    except:
        pass

# ============================================================================
# 5. LOOK FOR SPECIFIC PATTERNS
# ============================================================================
print("\n" + "=" * 80)
print("5. LOOKING FOR SPECIFIC PATTERNS")
print("=" * 80)

# Look for "1987" - we saw it in the grep
if '1987' in content:
    print("Found '1987' in file!")
    # Get context
    for match in re.finditer(r'1987', content):
        start = max(0, match.start() - 100)
        end = min(len(content), match.end() + 100)
        context = content[start:end]
        # Extract any alphanumeric strings near it
        nearby = re.findall(r'[a-zA-Z0-9_\-]{4,20}', context)
        print(f"  Nearby strings: {nearby[:10]}")

# ============================================================================
# 6. TRY ALL POTENTIAL PASSWORDS
# ============================================================================
print("\n" + "=" * 80)
print("6. TRYING ALL POTENTIAL PASSWORDS")
print("=" * 80)

# Combine all potential passwords
all_candidates = set(potential_passwords)

# Add variations
variations = []
for pwd in list(all_candidates)[:100]:  # Limit to avoid too many
    variations.extend([
        pwd,
        pwd.lower(),
        pwd.upper(),
        pwd.capitalize(),
    ])

all_candidates.update(variations)

print(f"Trying {len(all_candidates)} password candidates...")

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
    
    if (i + 1) % 100 == 0:
        print(f"  Tried {i+1}/{len(all_candidates)}...")

if not found:
    print("\nNo password found in streamro.txt")
    print("\nHowever, we found:")
    print(f"  - {len(potential_passwords)} potential password strings")
    print(f"  - {len(found_keywords)} puzzle-related keywords")
    print(f"  - {len(base64_matches)} base64-like strings")
    print(f"  - {len(hex_matches)} hex-like strings")
    print("\nThe file appears to be JavaScript code (possibly from Google Sheets)")
    print("The password might be encoded in a way we haven't detected yet.")

print("\n" + "=" * 80)



