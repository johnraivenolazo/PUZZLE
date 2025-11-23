#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DEEP ANALYSIS OF FILENAME: F89E9HWEFLKJ32
Find hidden meaning, pattern, or password clue
"""

filename = "F89E9HWEFLKJ32"

print("=" * 80)
print("DEEP FILENAME ANALYSIS: F89E9HWEFLKJ32")
print("=" * 80)

# Basic info
print(f"\n1. BASIC INFO:")
print(f"   Original: {filename}")
print(f"   Length: {len(filename)} characters")

# Split into parts
print(f"\n2. SPLIT PATTERNS:")
parts_1 = [filename[i:i+3] for i in range(0, len(filename), 3)]
print(f"   Every 3 chars: {parts_1}")

parts_2 = [filename[i:i+2] for i in range(0, len(filename), 2)]
print(f"   Every 2 chars: {parts_2}")

parts_4 = [filename[i:i+4] for i in range(0, len(filename), 4)]
print(f"   Every 4 chars: {parts_4}")

# Letters and numbers separate
import re
letters = re.sub(r'[^A-Za-z]', '', filename)
numbers = re.sub(r'[^0-9]', '', filename)

print(f"\n3. LETTERS AND NUMBERS:")
print(f"   Letters only: {letters}")
print(f"   Numbers only: {numbers}")
print(f"   Combined: {letters + numbers}")

# Letter positions (A=1, B=2, etc.)
print(f"\n4. LETTER POSITIONS (A=1, B=2, ...):")
letter_positions = []
for char in filename:
    if char.isalpha():
        pos = ord(char.upper()) - ord('A') + 1
        letter_positions.append(f"{char}={pos}")
        print(f"   {char} = {pos}")
print(f"   Positions: {[ord(c.upper())-ord('A')+1 for c in filename if c.isalpha()]}")

# Reverse
print(f"\n5. REVERSED:")
reversed_name = filename[::-1]
print(f"   Reversed: {reversed_name}")
print(f"   Letters reversed: {letters[::-1]}")
print(f"   Numbers reversed: {numbers[::-1]}")

# Try to read as words/patterns
print(f"\n6. POSSIBLE WORD PATTERNS:")
print(f"   If split: F89 E9 HWEFLKJ32")
print(f"   If split: F89E9 HWEFLKJ32")
print(f"   If split: F89 E9H WEFLKJ32")

# Check if it's hex
print(f"\n7. HEX DECODING:")
if all(c in '0123456789ABCDEFabcdef' for c in filename):
    try:
        hex_decoded = bytes.fromhex(filename).decode('utf-8', errors='ignore')
        print(f"   All hex chars - decoded: {hex_decoded}")
    except:
        print(f"   Not valid hex")
else:
    print(f"   Contains non-hex chars")

# Check parts as hex
hex_parts = []
for i in range(0, len(filename), 2):
    part = filename[i:i+2]
    if len(part) == 2 and all(c in '0123456789ABCDEFabcdef' for c in part):
        try:
            decoded = bytes.fromhex(part).decode('utf-8', errors='ignore')
            if decoded.isprintable():
                hex_parts.append(f"{part}->{decoded}")
        except:
            pass
if hex_parts:
    print(f"   Hex pairs decoded: {hex_parts}")

# Base64 check
print(f"\n8. BASE64 DECODING:")
import base64
try:
    # Add padding if needed
    b64_decoded = base64.b64decode(filename + '==').decode('utf-8', errors='ignore')
    if b64_decoded.isprintable():
        print(f"   Base64 decoded: {b64_decoded}")
except:
    print(f"   Not valid base64")

# Check if numbers correspond to letters
print(f"\n9. NUMBER-TO-LETTER MAPPING:")
# If numbers are positions
number_positions = [int(n) for n in numbers]
print(f"   Numbers: {number_positions}")
mapped_letters = [chr(ord('A') + n - 1) for n in number_positions if 1 <= n <= 26]
print(f"   As letter positions: {mapped_letters}")
print(f"   Word: {''.join(mapped_letters)}")

# Check if it could be a date
print(f"\n10. DATE INTERPRETATION:")
if len(numbers) >= 4:
    # Try different date formats
    num_str = numbers
    if len(num_str) >= 4:
        print(f"   YYYYMMDD: {num_str[:4]}-{num_str[4:6]}-{num_str[6:8]}")
        print(f"   MMDDYYYY: {num_str[:2]}-{num_str[2:4]}-{num_str[4:8]}")
        print(f"   DDMMYYYY: {num_str[:2]}-{num_str[2:4]}-{num_str[4:8]}")

# Try reading letters backwards
print(f"\n11. BACKWARDS LETTER READING:")
letters_rev = letters[::-1]
print(f"   Letters backwards: {letters_rev}")
print(f"   Could it be: {letters_rev.lower()}?")

# Pattern analysis
print(f"\n12. PATTERN ANALYSIS:")
print(f"   Structure: Letter-Number-Number-Letter-Number-Letter-Letter-Letter-Letter-Letter-Letter-Letter-Letter-Number-Number")
print(f"   Pattern: LNNLNL LLLLL L NN")
print(f"   Looks like: Maybe initials/date/code?")

# Check if it spells something if we take specific letters
print(f"\n13. SELECTIVE LETTER READING:")
# Take letters at positions 1, 3, 5, etc. (odd positions)
odd_letters = ''.join([filename[i] for i in range(0, len(filename), 2) if filename[i].isalpha()])
even_letters = ''.join([filename[i] for i in range(1, len(filename), 2) if filename[i].isalpha()])
print(f"   Odd positions: {odd_letters}")
print(f"   Even positions: {even_letters}")

# Try splitting at numbers
print(f"\n14. SPLIT AT NUMBERS:")
split_by_num = re.split(r'[0-9]+', filename)
split_by_let = re.split(r'[A-Za-z]+', filename)
print(f"   Split by numbers: {[s for s in split_by_num if s]}")
print(f"   Split by letters: {[s for s in split_by_let if s]}")

# Check if letters can form words
print(f"\n15. WORD FORMATION FROM LETTERS:")
letters_lower = letters.lower()
print(f"   Letters: {letters_lower}")
# Try reading backwards
print(f"   Letters backwards: {letters_lower[::-1]}")

# Check for journal/context clues
print(f"\n16. CONTEXT CLUES:")
print(f"   Could F89 = File 89? Frame 89?")
print(f"   Could E9 = Entry 9? Episode 9?")
print(f"   Could HWEFLKJ = Encoded word?")
print(f"   Could 32 = Page 32? Day 32?")

# Try Caesar cipher on letters
print(f"\n17. CAESAR CIPHER (shift letters):")
for shift in [1, 2, 3, 13]:
    shifted = ''
    for char in letters:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            shifted += shifted_char
    print(f"   Shift +{shift}: {shifted}")

# Check for keyboard patterns
print(f"\n18. KEYBOARD PATTERNS:")
print(f"   Not a keyboard pattern")

# Final summary
print(f"\n" + "=" * 80)
print(f"SUMMARY - POSSIBLE MEANINGS:")
print("=" * 80)
print(f"1. Letters only: {letters} -> {letters.lower()}")
print(f"2. Letters backwards: {letters[::-1]} -> {letters[::-1].lower()}")
print(f"3. Numbers only: {numbers}")
print(f"4. Pattern: LNNLNL LLLLL L NN")
print(f"5. Could be: Code + Date + Identifier")
print(f"\n💡 PASSWORD CANDIDATES:")
print(f"   - {letters.lower()}")
print(f"   - {letters[::-1].lower()}")
print(f"   - {filename.lower()}")
print(f"   - {filename[::-1].lower()}")
print("=" * 80)

