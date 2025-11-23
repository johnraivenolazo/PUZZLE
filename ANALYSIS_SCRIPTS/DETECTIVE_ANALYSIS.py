#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DETECTIVE ANALYSIS - Find the ONE correct answer
Be smart, analyze patterns, find the single solution
"""

import openpyxl
import re
import binascii

print("=" * 80)
print("DETECTIVE ANALYSIS - FINDING THE ONE ANSWER")
print("=" * 80)

print("\n" + "=" * 80)
print("CLUE ANALYSIS - CONNECTING THE DOTS")
print("=" * 80)

# ============================================================================
# ANALYZE THE PATTERN
# ============================================================================
print("\n1. THE PATTERN IN CAMERA RECOVERY:")
print("-" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_file)
ws = wb["Camera Recovery"]

# Get the key rows
b3 = ws['B3'].value
b8 = ws['B8'].value
b9 = ws['B9'].value

print(f"\nB3: {str(b3)[:100]}...")
print(f"B8: {b8}")
print(f"B9: {str(b9)[:100]}...")

# Decode B3
b3_hex = str(b3).strip()
even_hex = b3_hex[:len(b3_hex)//2*2]
b3_decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
print(f"\nB3 decoded: {b3_decoded[:50]}...")

# Decode B9
b9_hex_match = re.search(r'^([0-9A-Fa-f]+)', str(b9))
if b9_hex_match:
    b9_hex = b9_hex_match.group(1)
    even_hex = b9_hex[:len(b9_hex)//2*2]
    b9_decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
    print(f"B9 decoded: {b9_decoded}")

print("\n" + "=" * 80)
print("DETECTIVE REASONING:")
print("=" * 80)

print("""
OBSERVATION 1: The Structure
- B8 asks: "WHERE THE ROAD LEADS"
- B9 asks: "which road leads" (incomplete)
- B3 answers: "THEROAD" (repeated)

OBSERVATION 2: The Question Pattern
- "WHERE THE ROAD LEADS" = Statement/Question
- "which road leads" = Incomplete question
- Missing part: "which road leads to WHAT?"

OBSERVATION 3: B3 Content
- "THEROAD" repeated many times
- This is just "THE ROAD" written together
- Not a location, just the phrase itself

DETECTIVE HYPOTHESIS:
The incomplete question in B9 is asking "which road leads to [WHAT]?"
But B3 doesn't give us a destination - it just repeats "THE ROAD"

Maybe "the road" IS the destination?
Or maybe we need to look elsewhere for what "the road" leads to?
""")

# ============================================================================
# CHECK REFERENCE NUMBER PATTERN
# ============================================================================
print("\n" + "=" * 80)
print("2. REFERENCE NUMBER PATTERN:")
print("=" * 80)

ref_num = "H1D-D17-D29-D38-D3N_"
print(f"\nReference: {ref_num}")

print("""
OBSERVATION:
- H1D - H = Hawk (first animal)
- D17, D29, D38 - Spreadsheet rows
- D3N - D3N = ?

Maybe "the road" is the path through these rows?
Following D17 → D29 → D38 leads to... what?
""")

# Check what's in those rows
ws_main = wb["List of Disappearances"]
for row_num in [17, 29, 38]:
    cell_d = ws_main[f'D{row_num}']
    cell_e = ws_main[f'E{row_num}']
    if cell_d.value or cell_e.value:
        print(f"\nRow {row_num}:")
        if cell_d.value:
            print(f"  D{row_num}: {str(cell_d.value)[:50]}")
        if cell_e.value:
            e_value = str(cell_e.value)
            # Check if hex
            hex_match = re.match(r'^([0-9A-Fa-f]+)$', e_value)
            if hex_match:
                even_hex = hex_match.group(1)[:len(hex_match.group(1))//2*2]
                try:
                    decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
                    print(f"  E{row_num} decoded: {decoded[:100]}")
                except:
                    pass
            else:
                print(f"  E{row_num}: {e_value[:50]}")

# ============================================================================
# CHECK ANIMAL ORDER
# ============================================================================
print("\n" + "=" * 80)
print("3. ANIMAL ORDER CONNECTION:")
print("=" * 80)

print("""
OBSERVATION:
- "In this order, speak the words they left behind"
- Animal order: Hawk, Fox, Wolf, Boar, Serpent, Observer
- First letters: H, F, W, B, S, O

Maybe "the road" = following the animal order?
And "where the road leads" = where does following this order lead?

But we already followed it and got "thedenisopen"...

Wait - maybe "the road" leads to WHERE TO SUBMIT "thedenisopen"?
""")

# ============================================================================
# THE KEY INSIGHT
# ============================================================================
print("\n" + "=" * 80)
print("DETECTIVE'S KEY INSIGHT:")
print("=" * 80)

print("""
ANALYZING THE CLUES:

1. Solution: "thedenisopen" ✅ (confirmed)
2. "WHERE THE ROAD LEADS" - asking where to submit
3. "which road leads" - incomplete question
4. B3: "THEROAD" - just "THE ROAD" repeated

THE SMART DEDUCTION:

If "WHERE THE ROAD LEADS" is asking where to submit,
and "the road" = the path through the puzzle,
then "where the road leads" = where does solving the puzzle lead?

The answer should be: WHERE TO SUBMIT "thedenisopen"

But B3 just says "THEROAD" - that's not a location.

UNLESS... "THEROAD" needs to be interpreted differently.

Let me check: What if "THEROAD" is actually:
- "THE ROAD" = the path
- But we need to find WHERE it leads

Or maybe "THEROAD" is a code that decodes to the submission location?

Or maybe "the road" refers to something specific in the puzzle?
""")

# ============================================================================
# CHECK IF "THEROAD" DECODES TO SOMETHING
# ============================================================================
print("\n" + "=" * 80)
print("4. DECODING 'THEROAD':")
print("=" * 80)

theroad = "THEROAD"

# Try as hex
if all(c in '0123456789abcdefABCDEF' for c in theroad):
    print("THEROAD is hex!")
else:
    print("THEROAD is not hex")

# Try Base64
try:
    import base64
    decoded = base64.b64decode(theroad + '==').decode('utf-8', errors='ignore')
    print(f"Base64: {decoded}")
except:
    pass

# Check if it's an anagram
print(f"\nAnagram possibilities:")
print(f"  - THE ROAD")
print(f"  - DEATH OR")
print(f"  - READ HOT")
print(f"  - HATED OR")

# Check if it's part of email/URL
print(f"\nAs email: {theroad.lower()}@neu.edu.ph")
print(f"As URL: https://{theroad.lower()}.neu.edu.ph")

wb.close()

print("\n" + "=" * 80)
print("DETECTIVE'S CONCLUSION:")
print("=" * 80)

print("""
After careful analysis, the most logical answer is:

"WHERE THE ROAD LEADS" = Where to submit "thedenisopen"

The incomplete question "which road leads" is asking:
"which road leads to [SUBMISSION LOCATION]?"

B3 says "THEROAD" - but this might mean:
1. "THE ROAD" itself is the answer (submit to "theroad@neu.edu.ph")
2. OR "THEROAD" needs to be combined with something
3. OR "the road" = animal order, and following it leads to submission location

The smartest deduction: Since we have the solution "thedenisopen",
and we need to find WHERE to submit it, and "WHERE THE ROAD LEADS"
asks exactly that question, then "THEROAD" or "theroad@neu.edu.ph"
is the most logical submission location.

BUT - I need ONE answer, not multiple options.

Let me check one more thing...
""")

