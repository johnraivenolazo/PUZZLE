#!/usr/bin/env python3
"""
Deep analysis of spreadsheet CSV for hidden patterns or data
"""

import csv
import re

print("=" * 70)
print("DEEP ANALYSIS OF SPREADSHEET DATA")
print("=" * 70)

with open("spreadsheet_data.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    rows = list(reader)

print(f"Total rows: {len(rows)}")

# Check for data in unexpected columns
print("\nChecking for data beyond column E (Reference No.)...")
for i, row in enumerate(rows):
    if len(row) > 5:
        print(f"Row {i+1} has extra columns: {row[5:]}")

# Check for patterns in Reference Numbers
print("\nChecking Reference Number patterns...")
hex_refs = []
for i, row in enumerate(rows[1:], 2):
    if len(row) >= 5:
        ref = row[4]
        if len(ref) > 0:
            # Check length
            print(f"Row {i}: Length {len(ref)}")
            
            # Special check for Row 1 (Header) - skipped
            
            # Highlight specific rows
            if i in [17, 29, 38]:
                print(f"  -> KEY ROW {i} (Used for link)")
            
            if i in [15, 19, 37, 40]:
                print(f"  -> SUSPICIOUS ROW {i}")

# Re-examine the Reference Number decoding specifically for clues
print("\nRe-decoding suspicious reference numbers...")

suspicious_indices = [15, 19, 37, 40]
for idx in suspicious_indices:
    # Adjust for 0-based index (Row 15 is index 14)
    if idx-1 < len(rows):
        row = rows[idx-1]
        ref = row[4]
        print(f"\nRow {idx} ({row[0]}):")
        print(f"  Ref: {ref}")
        try:
            decoded = bytes.fromhex(ref).decode('utf-8')
            print(f"  Decoded: {decoded}")
        except:
            print("  Decode failed")

# Look for "Hidden Cells" Logic
# Maybe the reference number H1D-D17-D29-D38-D3N_ points to HIDDEN cells?
# H1D -> Header? Hidden 1?
# D3N_ -> Missing symbol might point to a specific hidden cell?

# Check Row 44 (Last row in CSV)
if len(rows) >= 44:
    print(f"\nRow 44: {rows[43]}")

# Concatenate all reference numbers to see if they form a file
print("\nChecking if reference numbers form a larger file...")
all_hex = "".join([row[4] for row in rows[1:] if len(row) >= 5])
print(f"Total hex length: {len(all_hex)}")
# Try to save as binary
try:
    with open("combined_hex.bin", "wb") as f:
        f.write(bytes.fromhex(all_hex))
    print("Saved combined hex to combined_hex.bin (Check file type)")
except:
    print("Could not combine all hex")

# Look for specific text "Password" or "Key"
print("\nSearching for keywords 'Password' or 'Key'...")
for i, row in enumerate(rows):
    for col in row:
        if "password" in col.lower() or "key" in col.lower():
            print(f"Found in Row {i+1}: {col}")

print("\n" + "=" * 70)




