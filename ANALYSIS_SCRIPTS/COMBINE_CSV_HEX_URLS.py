#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Combine hex-encoded URLs from CSV to find complete links
"""

import csv

csv_file = "Northern Forest Disappearances - 2024 - List of Disappearances (2).csv"

print("=" * 80)
print("COMBINING HEX-ENCODED URLs FROM CSV")
print("=" * 80)

with open(csv_file, 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    rows = list(reader)
    
    # Row 16: B47: Avery K. Price
    row16_hex = rows[16][4]  # Reference No. column
    row16_decoded = bytes.fromhex(row16_hex).decode('utf-8', errors='ignore')
    print(f"\nRow 16 (B47): {row16_decoded}")
    
    # Row 37: B49: Zoe L. Ramirez  
    row37_hex = rows[37][4]
    row37_decoded = bytes.fromhex(row37_hex).decode('utf-8', errors='ignore')
    print(f"Row 37 (B49): {row37_decoded}")
    
    # Combine them
    combined = row16_decoded + row37_decoded
    print(f"\nCombined: {combined}")
    
    # Row 28: B48: Alex P. Carter
    row28_hex = rows[28][4]
    row28_decoded = bytes.fromhex(row28_hex).decode('utf-8', errors='ignore')
    print(f"\nRow 28 (B48): {row28_decoded}")
    
    # Check if this is a password candidate
    print(f"\n" + "=" * 80)
    print("PASSWORD CANDIDATES FROM CSV:")
    print("=" * 80)
    
    # Row 28 decoded: QbiAuU9cskqG
    print(f"\nRow 28 decoded: {row28_decoded}")
    print(f"  Could this be a password?")
    print(f"  Try: {row28_decoded.lower()}")
    print(f"  Try: {row28_decoded}")
    
    # Check other hex strings
    print(f"\nOther hex strings decoded:")
    for i in [36, 39]:  # Other rows with hex
        if len(rows[i]) > 4:
            hex_str = rows[i][4]
            if hex_str and all(c in '0123456789ABCDEFabcdef' for c in hex_str):
                try:
                    decoded = bytes.fromhex(hex_str).decode('utf-8', errors='ignore')
                    if decoded.isprintable():
                        print(f"  Row {i}: {decoded}")

print("\n" + "=" * 80)

