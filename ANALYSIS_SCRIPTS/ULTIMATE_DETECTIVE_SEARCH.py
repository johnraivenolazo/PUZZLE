#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ULTIMATE DETECTIVE SEARCH - Think outside the box
Maybe submission instructions are in a way we haven't thought of
"""

import os
import re
import openpyxl
import binascii
import urllib.parse

print("=" * 80)
print("ULTIMATE DETECTIVE SEARCH - THINKING OUTSIDE THE BOX")
print("=" * 80)

# ============================================================================
# 1. FILENAME DECODING - ALL METHODS
# ============================================================================
print("\n" + "=" * 80)
print("1. FILENAME: u8x31u98x11xx12 - ALL DECODING METHODS")
print("=" * 80)

filename = "u8x31u98x11xx12"
print(f"Filename: {filename}")

# Try as URL encoding with different patterns
print("\nTrying URL decoding variations:")
# u8 = %u8? x31 = %x31?
parts = filename.split('x')
print(f"Split by 'x': {parts}")

# Try each part as URL encoded
for i, part in enumerate(parts):
    if part:
        # Try %u + part
        try:
            decoded1 = urllib.parse.unquote(f'%u{part}')
            if decoded1 != f'%u{part}':
                print(f"  Part {i} (%u{part}): {decoded1}")
        except:
            pass
        
        # Try % + hex
        if all(c in '0123456789abcdefABCDEF' for c in part):
            try:
                decoded2 = bytes.fromhex(part).decode('utf-8', errors='ignore')
                if any(c.isprintable() for c in decoded2):
                    print(f"  Part {i} (hex {part}): {decoded2}")
            except:
                pass

# Try as complete URL
print("\nTrying as complete URL pattern:")
# Maybe u8x31u98x11xx12 = URL encoded submission link?
try:
    # Try different URL encoding patterns
    test1 = urllib.parse.unquote(filename.replace('u', '%u').replace('x', '%x'))
    print(f"  Pattern 1: {test1}")
except:
    pass

# ============================================================================
# 2. CHECK IF "thedenisopen" + SOMETHING = SUBMISSION
# ============================================================================
print("\n" + "=" * 80)
print("2. CHECKING IF 'thedenisopen' + CLUES = SUBMISSION LOCATION")
print("=" * 80)

solution = "thedenisopen"

# Combine with "THEROAD"
theroad = "THEROAD"
print(f"\nSolution: {solution}")
print(f"THEROAD: {theroad}")

combinations = [
    f"{solution}@{theroad.lower()}.neu.edu.ph",
    f"{theroad.lower()}@{solution}.neu.edu.ph",
    f"{solution}{theroad.lower()}@neu.edu.ph",
    f"{theroad.lower()}{solution}@neu.edu.ph",
]

print("\nPossible email combinations:")
for combo in combinations:
    print(f"  - {combo}")

# Combine with animal order
animals = ["Hawk", "Fox", "Wolf", "Boar", "Serpent"]
first_letters = ''.join([a[0] for a in animals])
animal_code = first_letters.lower()

print(f"\nAnimal code: {animal_code}")
print(f"Combinations:")
print(f"  - {solution}@{animal_code}.neu.edu.ph")
print(f"  - {animal_code}@{solution}.neu.edu.ph")

# ============================================================================
# 3. CHECK IF REFERENCE NUMBER DECODES TO SUBMISSION
# ============================================================================
print("\n" + "=" * 80)
print("3. REFERENCE NUMBER AS SUBMISSION CODE")
print("=" * 80)

ref_num = "H1D-D17-D29-D38-D3N_"
print(f"Reference: {ref_num}")

# Maybe the reference number itself is the submission code?
# Or maybe it needs to be submitted somewhere?

print("\nPossible interpretations:")
print(f"  - Submit reference number: {ref_num}")
print(f"  - Submit solution + reference: {solution} + {ref_num}")
print(f"  - Reference number is a code to use somewhere")

# ============================================================================
# 4. CHECK IF "WHERE THE ROAD LEADS" ANSWER IS IN FILENAME
# ============================================================================
print("\n" + "=" * 80)
print("4. CHECKING IF FILENAME IS THE ANSWER")
print("=" * 80)

print(f"\nFilename: {filename}")
print("Maybe 'the road' leads to decoding the filename?")
print("Or maybe filename IS the submission location?")

# Try filename as email
print(f"\nAs email: {filename}@neu.edu.ph")
print(f"Or: submit@{filename}.neu.edu.ph")

# ============================================================================
# 5. CHECK IF SUBMISSION IS IN THE FORM ITSELF
# ============================================================================
print("\n" + "=" * 80)
print("5. CHECKING IF SUBMISSION IS IN FORM")
print("=" * 80)

print("""
The form gave us the reference number.
Maybe after submitting "thedenisopen" to the form correctly,
instructions appear?

Or maybe the form itself has a hidden submission field
that only appears with the correct answer?

The form URL was from the QR code - maybe that's the submission location?
""")

# ============================================================================
# 6. CHECK IF "THEROAD" + SOLUTION = ANSWER
# ============================================================================
print("\n" + "=" * 80)
print("6. 'THEROAD' + SOLUTION ANALYSIS")
print("=" * 80)

print(f"""
B3: "THEROAD" (repeated)
B8: "WHERE THE ROAD LEADS"
B9: "which road leads" (incomplete)

Maybe:
- "the road" = the puzzle path
- "leads to" = submission location
- Answer might be: "the road leads to [SUBMIT 'thedenisopen' TO...]"

Or maybe "THEROAD" itself needs to be decoded differently?
""")

# Try "THEROAD" as different things
print("\nTHEROAD interpretations:")
print(f"  - Email: theroad@neu.edu.ph")
print(f"  - URL: https://theroad.neu.edu.ph")
print(f"  - Code: THEROAD")
print(f"  - Combined: {theroad.lower()}{solution}@neu.edu.ph")

# ============================================================================
# 7. CHECK IF SUBMISSION IS THE ORIGINAL FORM URL
# ============================================================================
print("\n" + "=" * 80)
print("7. CHECKING IF ORIGINAL FORM IS SUBMISSION LOCATION")
print("=" * 80)

print("""
The QR code led to a Google Form.
We submitted our name and got reference number.

Maybe:
- The form IS the submission location
- We need to submit "thedenisopen" to the form
- Or edit our previous response with "thedenisopen"
- Instructions might appear after correct submission

The form URL from QR code might be where to submit!
""")

print("\n" + "=" * 80)
print("DETECTIVE'S FINAL THOUGHTS:")
print("=" * 80)

print("""
Since we can't find submission instructions in puzzle files,
the most logical places are:

1. THE FORM ITSELF
   - Submit "thedenisopen" to the original Google Form
   - Maybe in a specific field or as an edit to previous response
   - Instructions might appear after correct submission

2. "THEROAD" AS SUBMISSION LOCATION
   - theroad@neu.edu.ph
   - Or submit "thedenisopen" to "THEROAD" location

3. FILENAME AS CLUE
   - u8x31u98x11xx12 might decode to submission location
   - Or be part of submission URL

4. REFERENCE NUMBER
   - Maybe submit reference number + solution somewhere
   - Or reference number is a code to use

The professor said instructions will be VISIBLE once solved.
Since we solved it (thedenisopen), maybe we need to:
- Submit it to the form to reveal instructions
- Or the instructions are in the form confirmation
""")

print("\n" + "=" * 80)

