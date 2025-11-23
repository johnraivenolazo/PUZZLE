#!/usr/bin/env python3
"""
Deep analysis of spreadsheet - looking for hidden patterns
"""

import csv
import re

print("=" * 70)
print("DEEP SPREADSHEET ANALYSIS - FINDING HIDDEN PATTERNS")
print("=" * 70)

with open("spreadsheet_data.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    rows = list(reader)

# Check all columns for any data
print("\nChecking ALL columns for data beyond visible ones...")
for i, row in enumerate(rows):
    if len(row) > 5:
        print(f"Row {i+1} has {len(row)} columns:")
        for j, cell in enumerate(row[5:], start=6):
            if cell.strip():
                print(f"  Column {chr(64+j)}: {cell}")

# Analyze the pattern in Reference Numbers
print("\n" + "=" * 70)
print("ANALYZING REFERENCE NUMBER PATTERNS")
print("=" * 70)

# Group by length
length_groups = {}
for i, row in enumerate(rows[1:], 2):
    if len(row) >= 5:
        ref = row[4]
        length = len(ref)
        if length not in length_groups:
            length_groups[length] = []
        length_groups[length].append((i, ref))

print("\nReference Numbers grouped by length:")
for length in sorted(length_groups.keys()):
    print(f"\nLength {length}: {len(length_groups[length])} entries")
    for row_num, ref in length_groups[length]:
        print(f"  Row {row_num}: {ref[:30]}...")

# Check for acrostic in Names
print("\n" + "=" * 70)
print("CHECKING FOR ACROSTIC IN NAMES")
print("=" * 70)
names = [row[0] for row in rows[1:] if len(row) > 0]
first_letters = "".join([n[0] for n in names if n])
print(f"First letters of names: {first_letters}")

# Check for pattern in dates
print("\n" + "=" * 70)
print("CHECKING DATE PATTERNS")
print("=" * 70)
dates = [row[1] for row in rows[1:] if len(row) > 1]
print(f"First date: {dates[0]}")
print(f"Last date: {dates[-1]}")

# Check Notes column for hidden message
print("\n" + "=" * 70)
print("ANALYZING NOTES COLUMN FOR HIDDEN MESSAGE")
print("=" * 70)
notes = [row[3] for row in rows[1:] if len(row) > 3]
print("All Notes:")
for i, note in enumerate(notes, 2):
    print(f"  Row {i}: {note}")

# Check if Notes form a sentence
all_notes = " ".join(notes)
print(f"\nCombined Notes: {all_notes}")

# Check for capital letters pattern
capitals_in_notes = "".join([c for c in all_notes if c.isupper()])
print(f"\nCapital letters in Notes: {capitals_in_notes}")

# Check Row 1 (Header) - maybe H1D refers to Header Row 1, Column D?
print("\n" + "=" * 70)
print("CHECKING HEADER ROW (H1)")
print("=" * 70)
if len(rows) > 0:
    header = rows[0]
    print(f"Header row: {header}")
    if len(header) >= 4:
        print(f"Column D (Notes): {header[3]}")
    if len(header) >= 5:
        print(f"Column E (Reference No.): {header[4]}")

# Check Row 3 specifically (D3N)
print("\n" + "=" * 70)
print("CHECKING ROW 3 (D3N)")
print("=" * 70)
if len(rows) >= 3:
    row3 = rows[2]
    print(f"Row 3: {row3}")
    print(f"  Name: {row3[0] if len(row3) > 0 else 'N/A'}")
    print(f"  Date: {row3[1] if len(row3) > 1 else 'N/A'}")
    print(f"  Location: {row3[2] if len(row3) > 2 else 'N/A'}")
    print(f"  Notes: {row3[3] if len(row3) > 3 else 'N/A'}")
    print(f"  Reference No.: {row3[4] if len(row3) > 4 else 'N/A'}")

# Check if there's a pattern in the "B47", "B48", "B49" prefixes
print("\n" + "=" * 70)
print("CHECKING B47, B48, B49 PATTERN")
print("=" * 70)
b_rows = []
for i, row in enumerate(rows[1:], 2):
    if len(row) > 0 and row[0].startswith("B"):
        b_rows.append((i, row[0]))
        print(f"Row {i}: {row[0]}")

# B47, B48, B49 might be clues
# B47 = Row 17
# B48 = Row 29  
# B49 = Row 38
# Pattern: B47 -> B48 -> B49 (increments)
# Row numbers: 17 -> 29 -> 38 (not sequential)
# But B47, B48, B49 are sequential!

# What if password is related to B47, B48, B49?
print("\nPossible password candidates from B-prefix pattern:")
print("  B47B48B49")
print("  B47-B48-B49")
print("  B47B48B49Camera")  # Row 29 has "Camera"

print("\n" + "=" * 70)




