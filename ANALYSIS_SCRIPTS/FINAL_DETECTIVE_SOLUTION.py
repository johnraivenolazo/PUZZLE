#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FINAL DETECTIVE SOLUTION - Find the ONE correct submission location
The URL we found is just the ZIP we already have - so instructions must be elsewhere
"""

import os
import re
import openpyxl
import binascii

print("=" * 80)
print("FINAL DETECTIVE ANALYSIS - FINDING THE ONE ANSWER")
print("=" * 80)

print("""
DETECTIVE OBSERVATION:
- The URL we found (E17+E29+E38) is just "Forest Road Incident – DO NOT OPEN"
- We already extracted and analyzed that ZIP
- So submission instructions are NOT there
- They must be somewhere else

KEY CLUE FROM PROFESSOR:
"malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"
= "They will know it's solved when they see the instructions on how to submit it"

This means:
1. Instructions ARE part of the puzzle
2. They should be visible/findable
3. Finding them = proof puzzle is solved
""")

print("\n" + "=" * 80)
print("RE-ANALYZING THE CLUES:")
print("=" * 80)

# Check Camera Recovery again
xlsx_file = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_file)
ws = wb["Camera Recovery"]

print("\nCamera Recovery - Key rows:")
print(f"B8: {ws['B8'].value}")
print(f"B9: {str(ws['B9'].value)[:100]}...")

# Decode B9 completely
b9_value = str(ws['B9'].value)
hex_match = re.search(r'^([0-9A-Fa-f]+)', b9_value)
if hex_match:
    hex_str = hex_match.group(1)
    even_hex = hex_str[:len(hex_str)//2*2]
    b9_decoded = binascii.unhexlify(even_hex).decode('utf-8', errors='ignore')
    print(f"\nB9 decoded: {b9_decoded}")

print("\n" + "=" * 80)
print("DETECTIVE REASONING:")
print("=" * 80)

print("""
OBSERVATION 1:
- B8: "WHERE THE ROAD LEADS"
- B9: "do you know which road leads" (incomplete)
- B3: "THEROAD" (repeated)

OBSERVATION 2:
- Reference number: H1D-D17-D29-D38-D3N_
- D17, D29, D38 led us to the ZIP file (already extracted)
- So that's not where instructions are

OBSERVATION 3:
- Solution: "thedenisopen" ✅
- But WHERE to submit it?

OBSERVATION 4:
- "WHERE THE ROAD LEADS" = asking where to submit
- "which road leads" = incomplete question
- Maybe the answer is in the spreadsheet itself?

DETECTIVE HYPOTHESIS:
Since the URL we found is just the ZIP we already have,
and the professor said instructions will be visible once solved,
maybe the instructions are:
1. In the spreadsheet itself (a cell we haven't checked)
2. In the journal (maybe [REDACTED] can be revealed now?)
3. Or maybe "thedenisopen" needs to be used to decode something?
""")

# Check if there are other cells with submission keywords
print("\n" + "=" * 80)
print("CHECKING ALL SHEETS FOR SUBMISSION KEYWORDS:")
print("=" * 80)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    
    for row in ws.iter_rows():
        for cell in row:
            if cell.value:
                cell_value = str(cell.value).lower()
                
                # Look for submission keywords
                if any(kw in cell_value for kw in ['submit', 'send to', 'email to', 'contact', 'where to submit', 'how to submit']):
                    print(f"\n*** FOUND IN {sheet_name} - {cell.coordinate}:")
                    print(f"   {str(cell.value)[:200]}")

# Check reference number pattern more carefully
print("\n" + "=" * 80)
print("ANALYZING REFERENCE NUMBER PATTERN:")
print("=" * 80)

ref_num = "H1D-D17-D29-D38-D3N_"
print(f"\nReference: {ref_num}")

print("""
Pattern analysis:
- H1D - H = Hawk (first animal), 1D = ?
- D17, D29, D38 - Led to ZIP file (already have)
- D3N - D3N = ? (we haven't checked this!)

Maybe D3N is the key?
Or maybe the underscore "_" at the end is clickable and leads somewhere?
""")

# Check if D3N means something
print("\nChecking if D3N refers to something:")
print("  - D3N could be: Row 3, Column N?")
print("  - Or: D3 + N = ?")
print("  - Or: D3N is a code that needs decoding?")

# Check Row 3, Column N in all sheets
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    if ws.max_column >= 14:  # Column N is 14
        cell = ws.cell(row=3, column=14)
        if cell.value:
            print(f"\n  {sheet_name} - N3: {str(cell.value)[:100]}")

wb.close()

print("\n" + "=" * 80)
print("DETECTIVE'S FINAL DEDUCTION:")
print("=" * 80)

print("""
Since the URL we found is just the ZIP we already extracted,
and instructions should be visible once puzzle is solved,
the most logical place for instructions is:

1. In the spreadsheet - a cell we haven't fully checked
2. The reference number's underscore "_" - might be clickable
3. Or "thedenisopen" itself - maybe it IS the submission location?

But wait - the professor said instructions will be VISIBLE.
Maybe they're in:
- The spreadsheet description/comments (we can't see offline)
- The Google Drive folder description (we checked - empty)
- Or maybe submitting "thedenisopen" somewhere reveals them?

The smartest answer: Since we have "thedenisopen" and need to find WHERE,
and "WHERE THE ROAD LEADS" asks that question, maybe the answer is:
- Email the professor directly with "thedenisopen"?
- Or there's a submission form/link we haven't found?

But the professor said instructions should be VISIBLE in the puzzle...

Let me check one more thing - maybe "thedenisopen" decodes to the submission location?
""")

print("\n" + "=" * 80)

