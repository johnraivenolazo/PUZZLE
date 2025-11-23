#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ANALYZE HIDDEN MEANINGS & RIDDLES
Check everything for hidden meanings that might lead to submission
"""

import os
import re
import binascii
import openpyxl

print("=" * 80)
print("ANALYZING HIDDEN MEANINGS & RIDDLES")
print("=" * 80)

# ============================================================================
# 1. ANIMAL ORDER FIRST LETTERS
# ============================================================================
print("\n" + "=" * 80)
print("1. ANIMAL ORDER FIRST LETTERS")
print("=" * 80)

animals = ["Hawk", "Fox", "Wolf", "Boar", "Serpent", "Observer"]
first_letters = [a[0] for a in animals]
print(f"\nAnimals: {animals}")
print(f"First letters: {first_letters}")
print(f"Combined: {''.join(first_letters)}")

# Try anagrams
print("\nPossible anagrams:")
print(f"  HFWBESO = ?")
print(f"  HFWBES = ?")
print(f"  HFWBE = ?")

# Try as positions
print("\nAs alphabet positions:")
positions = [ord(a[0].upper()) - ord('A') + 1 for a in animals]
print(f"  Positions: {positions}")
print(f"  Sum: {sum(positions)}")
print(f"  Product: {eval('*'.join(map(str, positions)))}")

# ============================================================================
# 2. FILENAME PATTERN DECODING
# ============================================================================
print("\n" + "=" * 80)
print("2. FILENAME PATTERN: u8x31u98x11xx12")
print("=" * 80)

filename = "u8x31u98x11xx12"
print(f"\nFilename: {filename}")

# Extract numbers
numbers = re.findall(r'\d+', filename)
print(f"Numbers: {numbers}")

# Try as spreadsheet references
print("\nAs spreadsheet references:")
print(f"  Row 8, Column 31?")
print(f"  Row 98, Column 11?")
print(f"  Row 12?")

# Try as character positions
print("\nAs character positions:")
print(f"  Position 8, 31, 98, 11, 12 in text?")

# Try as animal positions
print("\nAs animal positions:")
print(f"  Animal 8? (doesn't exist)")
print(f"  Maybe: 8th letter, 31st letter, etc.?")

# Try URL decoding
print("\nTrying URL decoding:")
try:
    import urllib.parse
    decoded = urllib.parse.unquote(filename.replace('x', '%'))
    print(f"  Decoded: {decoded}")
except:
    pass

# ============================================================================
# 3. "SPEAK THE WORDS THEY LEFT BEHIND"
# ============================================================================
print("\n" + "=" * 80)
print("3. 'SPEAK THE WORDS THEY LEFT BEHIND'")
print("=" * 80)

print("""
What are "the words they left behind"?

Possibilities:
1. First letter of each animal: H, F, W, B, E
2. Hidden words in steganography: "SEND YOUR FULL REAL NAME"
3. Words in the frames
4. Animal names themselves
5. Something else in the image
""")

# Try combining animal first letters
animal_words = {
    "Hawk": "H",
    "Fox": "F", 
    "Wolf": "W",
    "Boar": "B",
    "Serpent": "E",  # Eagle/Serpent
    "Observer": "O"
}

print("\nAnimal first letters:")
for animal, letter in animal_words.items():
    print(f"  {animal}: {letter}")

combined = ''.join(animal_words.values())
print(f"\nCombined: {combined}")

# Try as submission location
print(f"\nCould '{combined}' be:")
print(f"  - Email domain?")
print(f"  - URL part?")
print(f"  - Password?")
print(f"  - Submission code?")

# ============================================================================
# 4. "WHERE THE ROAD LEADS"
# ============================================================================
print("\n" + "=" * 80)
print("4. 'WHERE THE ROAD LEADS'")
print("=" * 80)

print("""
"WHERE THE ROAD LEADS"
"which road leads to WHAT?"

What is "the road"?
1. Animal order path?
2. Filename pattern?
3. Reference number pattern?
4. Spreadsheet rows?
""")

# Check if "road" refers to animal order
print("\nIf 'road' = animal order:")
print("  Following the animal order leads to... what?")
print("  - Submission location?")
print("  - Email address?")
print("  - URL?")

# ============================================================================
# 5. "SPLIT BETWEEN WORDS"
# ============================================================================
print("\n" + "=" * 80)
print("5. 'SPLIT BETWEEN WORDS'")
print("=" * 80)

print("""
"(there's something hidden in the split between words: [REDACTED])"

What is "split between words"?
1. Literal: Between "words" and "Day 88"?
2. Between each word in a sentence?
3. Between animal names?
4. Between filename parts?
""")

# Try extracting text between "words" and "Day"
print("\nChecking journal text around [REDACTED]:")
print("  Text: '...words: [REDACTED] Day 88...'")
print("  What's between 'words' and 'Day'?")
print("  - Just [REDACTED]")
print("  - But [REDACTED] might decode to something")

# ============================================================================
# 6. REFERENCE NUMBER PATTERN
# ============================================================================
print("\n" + "=" * 80)
print("6. REFERENCE NUMBER: H1D-D17-D29-D38-D3N_")
print("=" * 80)

ref_num = "H1D-D17-D29-D38-D3N_"
print(f"\nReference number: {ref_num}")

# Analyze pattern
parts = ref_num.split('-')
print(f"\nParts: {parts}")

print("\nAnalysis:")
print(f"  H1D - H = Hawk? 1D = ?")
print(f"  D17 - D = ? 17 = Row 17")
print(f"  D29 - D = ? 29 = Row 29")
print(f"  D38 - D = ? 38 = Row 38")
print(f"  D3N - D = ? 3N = ?")
print(f"  _ - Clickable, leads to spreadsheet")

# Check if D numbers are rows
print("\nChecking if D refers to column D:")
xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["List of Disappearances"]
    
    for part in parts:
        if 'D' in part and part[1:].isdigit():
            row_num = int(part[1:])
            cell = ws[f'D{row_num}']
            if cell.value:
                print(f"  D{row_num}: {str(cell.value)[:50]}")

# ============================================================================
# 7. "DEN = ME IS THE SOIL"
# ============================================================================
print("\n" + "=" * 80)
print("7. 'DEN = ME IS THE SOIL'")
print("=" * 80)

print("""
"DEN = ME IS THE SOIL"

Interpretations:
1. "DEN" = "ME IS THE SOIL"
2. "ME IS THE SOIL" = "I am the foundation"
3. Foundation of what?
   - Submission location?
   - Base URL?
   - Root folder?
""")

print("\nPossible meanings:")
print("  - 'DEN' is the foundation/base")
print("  - Submission is at the 'den' location")
print("  - 'DEN' might be part of URL/email")

# ============================================================================
# 8. CHECKING FOR MISSED CLUES
# ============================================================================
print("\n" + "=" * 80)
print("8. CHECKING FOR MISSED CLUES")
print("=" * 80)

print("""
Things that might have been missed:

1. Animal order as submission code
   - HFWBESO or HFWBE
   - As email: hfwbeso@neu.edu.ph?
   - As URL part?

2. Filename numbers as coordinates
   - u8x31u98x11xx12
   - Row 8, Col 31, Row 98, Col 11, Row 12?
   - Check these cells!

3. "speak the words" = say them out loud?
   - Or combine them?
   - Or decode them?

4. Reference number parts
   - H1D might decode to something
   - D3N might decode to something

5. [REDACTED] might be visible in PDF
   - Or might decode with "thedenisopen" as key
   - Or might be in "split between words" literally
""")

print("\n" + "=" * 80)

try:
    wb.close()
except:
    pass

