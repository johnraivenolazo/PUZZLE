#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RE-ANALYZE FROM THE VERY BEGINNING
Check everything from scratch - might have missed something!
"""

import os
import re

print("=" * 80)
print("RE-ANALYZING FROM THE VERY BEGINNING")
print("=" * 80)

print("\n" + "=" * 80)
print("STEP 1: ORIGINAL PUZZLE IMAGE")
print("=" * 80)

print("""
Original Image: u8x31u98x11xx12.png

What we found:
1. Hidden poem/riddle in the image
2. 5 skeletal frames with hidden words via steganography
3. Hidden QR code (unscannable - red herring)
4. Animal clues: Hawk, Fox, Wolf, Bear, Eagle (or Boar, Serpent, Observer)
5. Text: "In this order, speak the words they left behind"
""")

print("\n" + "=" * 80)
print("STEP 2: FILENAME ANALYSIS")
print("=" * 80)

filename = "u8x31u98x11xx12"
print(f"\nFilename: {filename}")

# Analyze filename pattern
print("\nFilename pattern analysis:")
print(f"  Pattern: u8x31u98x11xx12")
print(f"  'u' might mean URL encoding")
print(f"  'x' might mean hex")
print(f"  Numbers: 8, 31, 98, 11, 12")

# Try different interpretations
print("\nPossible interpretations:")
print("  1. URL encoding: %u8x31%u98x11xx12")
print("  2. Hex pattern: u8x31 = ?")
print("  3. Position numbers: 8, 31, 98, 11, 12")
print("  4. Alphabet positions: 8=H, 31=?, 98=?, 11=K, 12=L")

# Check if numbers refer to something
print("\nChecking if numbers are clues:")
print("  - Row 8 in spreadsheet?")
print("  - Column 8?")
print("  - Character positions?")
print("  - Animal order positions?")

print("\n" + "=" * 80)
print("STEP 3: HIDDEN POEM/RIDDLE")
print("=" * 80)

print("""
Hidden poem found in image:
"The hawk saw first
The fox followed close
The wolf howled next
The bear stood guard
The eagle watched all"

OR (corrected):
"The hawk saw first
The fox followed close
The wolf howled next
The boar stood guard
The serpent watched all"

Plus: "Observer" symbol
""")

print("\n" + "=" * 80)
print("STEP 4: ANIMAL ORDER CLUE")
print("=" * 80)

print("""
Image text: "In this order, speak the words they left behind
Or remain lost forever, in their design"

Animal order:
1. Hawk
2. Fox
3. Wolf
4. Bear/Boar
5. Eagle/Serpent
6. Observer (?)

What "words they left behind"?
- First letters? H, F, W, B, E, O
- Hidden words in frames?
- Steganography messages?
""")

print("\n" + "=" * 80)
print("STEP 5: STEGANOGRAPHY FINDINGS")
print("=" * 80)

print("""
Found in 5 skeletal frames:
"SEND YOUR FULL REAL NAME"

This led to:
- Submitting name to form
- Getting reference number: H1D-D17-D29-D38-D3N_
- Reference number led to spreadsheet
""")

print("\n" + "=" * 80)
print("STEP 6: REFERENCE NUMBER ANALYSIS")
print("=" * 80)

ref_num = "H1D-D17-D29-D38-D3N_"
print(f"\nReference number: {ref_num}")

print("\nPattern analysis:")
print("  H1D - H = Hawk? 1D = ?")
print("  D17 - D = ? 17 = Row 17?")
print("  D29 - D = ? 29 = Row 29?")
print("  D38 - D = ? 38 = Row 38?")
print("  D3N - D = ? 3N = ?")
print("  _ - Clickable? Leads to spreadsheet?")

print("\n" + "=" * 80)
print("STEP 7: SPREADSHEET FINDINGS")
print("=" * 80)

print("""
Spreadsheet: Northern Forest Disappearances - 2024.xlsx

Key findings:
1. Row 17 (List of Disappearances): https://drive.google.com/file/d/1Oea5K (incomplete)
2. Row 38: Hex data (part of URL?)
3. Camera Recovery sheet, Row 8: "WHERE THE ROAD LEADS"
4. Camera Recovery sheet, Row 9: "do you know which road leads" (incomplete)
""")

print("\n" + "=" * 80)
print("STEP 8: JOURNAL FINDINGS")
print("=" * 80)

print("""
Journal: BRN_OBS47_Journal_Kessler

Key findings:
1. Day 67: "thedenisopen" repeated 3x
2. Day 84: "(there's something hidden in the split between words: [REDACTED])"
3. End: "DEN = ME IS THE SOIL" + "thedenisopen"
4. [REDACTED] section - intentionally hidden
""")

print("\n" + "=" * 80)
print("STEP 9: HIDDEN MEANINGS & RIDDLES")
print("=" * 80)

print("""
Possible hidden meanings:

1. "In this order, speak the words they left behind"
   - Animal order: H, F, W, B, E
   - First letters spell: HFWBE (anagram?)
   - Or: Take first letter of each animal's "word"?

2. "WHERE THE ROAD LEADS"
   - "which road leads to WHAT?"
   - Answer might be in animal order?
   - Or in filename pattern?

3. "there's something hidden in the split between words"
   - Between "words" and "Day 88"?
   - [REDACTED] content?
   - Or literal split between words in text?

4. "DEN = ME IS THE SOIL"
   - "DEN" = "ME IS THE SOIL"
   - "ME IS THE SOIL" = "I am the foundation"
   - Foundation of what? Submission location?

5. Filename: u8x31u98x11xx12
   - Pattern might encode submission location
   - Or decode to URL/email
""")

print("\n" + "=" * 80)
print("STEP 10: WHAT MIGHT BE MISSED")
print("=" * 80)

print("""
Things to check:

1. Animal order first letters - do they spell something?
   H, F, W, B, E = ?

2. Filename numbers - do they refer to:
   - Spreadsheet rows/columns?
   - Character positions in text?
   - Animal positions?

3. "speak the words they left behind"
   - What are the "words"?
   - Are they in the frames?
   - Or in the animal names?

4. "WHERE THE ROAD LEADS"
   - What is "the road"?
   - Is it the animal order?
   - Or the filename pattern?

5. [REDACTED] section
   - Can it be decoded?
   - Is it in the "split between words"?
   - What's between "words" and "Day 88"?

6. Reference number pattern
   - H1D-D17-D29-D38-D3N_
   - Do the D numbers refer to rows?
   - What does H1D mean?
   - What does D3N mean?

7. "thedenisopen"
   - Is this the final answer?
   - Or is it a clue to find submission location?
   - Does it decode to something?
""")

print("\n" + "=" * 80)
print("NEXT: DEEP ANALYSIS OF HIDDEN MEANINGS")
print("=" * 80)

