#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Check hex-encoded data in CSV Reference No. column
"""

import csv
import re

csv_file = "Northern Forest Disappearances - 2024 - List of Disappearances (2).csv"

print("=" * 80)
print("CHECKING HEX-ENCODED DATA IN CSV")
print("=" * 80)

with open(csv_file, 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    rows = list(reader)
    
    headers = rows[0]
    print(f"\nHeaders: {headers}")
    print(f"Total rows: {len(rows)}\n")
    
    # Check Reference No. column (index 4)
    ref_col_idx = 4
    
    print("=" * 80)
    print("DECODING HEX DATA IN REFERENCE NO. COLUMN:")
    print("=" * 80)
    
    for i, row in enumerate(rows[1:], 1):  # Skip header
        if len(row) > ref_col_idx:
            ref_no = row[ref_col_idx].strip()
            
            # Check if it looks like hex
            if ref_no and all(c in '0123456789ABCDEFabcdef' for c in ref_no):
                # Try to decode
                try:
                    if len(ref_no) % 2 == 0:  # Valid hex length
                        decoded = bytes.fromhex(ref_no).decode('utf-8', errors='ignore')
                        
                        # Check if decoded is meaningful
                        if decoded.isprintable() and len(decoded) > 3:
                            name = row[0] if row else "Unknown"
                            print(f"\nRow {i} ({name}):")
                            print(f"  Hex: {ref_no[:50]}...")
                            print(f"  Decoded: {decoded}")
                            
                            # Check if it's a URL
                            if 'http' in decoded.lower() or 'drive' in decoded.lower() or 'google' in decoded.lower():
                                print(f"  *** URL FOUND! ***")
                            
                            # Check if it contains password-like text
                            if any(keyword in decoded.lower() for keyword in ['pass', 'zip', 'f89', 'hwef', 'open', 'den']):
                                print(f"  *** PASSWORD CLUE FOUND! ***")
                
                except Exception as e:
                    pass

print("\n" + "=" * 80)
print("CHECKING FOR PASSWORD IN NOTES COLUMN:")
print("=" * 80)

# Check Notes column (index 3)
notes_col_idx = 3
for i, row in enumerate(rows[1:], 1):
    if len(row) > notes_col_idx:
        notes = row[notes_col_idx].strip()
        name = row[0] if row else "Unknown"
        
        # Check for password clues
        if notes and any(keyword in notes.lower() for keyword in ['pass', 'zip', 'f89', 'hwef', 'open', 'den', 'key', 'code']):
            print(f"\nRow {i} ({name}):")
            print(f"  Notes: {notes}")

print("\n" + "=" * 80)

