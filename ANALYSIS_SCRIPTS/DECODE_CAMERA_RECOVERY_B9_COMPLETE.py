#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DECODE CAMERA RECOVERY B9 COMPLETE
Check what's in B9 - seems incomplete
"""

import openpyxl
import binascii

def decode_hex(hex_str):
    try:
        hex_clean = hex_str.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
        decoded = binascii.unhexlify(hex_clean)
        return decoded.decode('utf-8', errors='ignore')
    except Exception as e:
        return None

wb = openpyxl.load_workbook('Northern Forest Disappearances - 2024 (1).xlsx')

if "Camera Recovery" in wb.sheetnames:
    ws = wb["Camera Recovery"]
    
    print("=" * 80)
    print("CAMERA RECOVERY SHEET - COMPLETE ANALYSIS")
    print("=" * 80)
    
    print("\nALL ROWS IN CAMERA RECOVERY:\n")
    
    for row_idx in range(1, ws.max_row + 1):
        a_cell = ws.cell(row=row_idx, column=1)
        b_cell = ws.cell(row=row_idx, column=2)
        
        a_val = a_cell.value if a_cell.value else ""
        b_val = b_cell.value if b_cell.value else ""
        
        print(f"Row {row_idx}:")
        print(f"  A{row_idx}: {a_val}")
        
        # Check if B is hex
        if b_val:
            b_str = str(b_val).strip()
            hex_clean = b_str.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
            
            if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
                decoded = decode_hex(b_str)
                if decoded:
                    print(f"  B{row_idx} (hex): {b_str[:80]}...")
                    print(f"  B{row_idx} (decoded): {decoded}")
                else:
                    print(f"  B{row_idx}: {b_str[:100]}")
            else:
                print(f"  B{row_idx}: {b_str[:150]}")
        
        print()
    
    # Focus on B9
    print("=" * 80)
    print("SPECIAL FOCUS: B9")
    print("=" * 80)
    
    b9 = ws['B9'].value
    if b9:
        b9_str = str(b9).strip()
        print(f"\nB9 raw value: {b9_str}")
        
        # Try to decode as hex
        hex_clean = b9_str.replace(' ', '').replace('0x', '').replace('0X', '').replace('\n', '').replace('\t', '')
        
        if len(hex_clean) > 4 and all(c in '0123456789abcdefABCDEF' for c in hex_clean) and len(hex_clean) % 2 == 0:
            decoded = decode_hex(b9_str)
            print(f"B9 decoded (hex): {decoded}")
        else:
            print(f"B9 is not hex format")
            
            # Check if it contains hex patterns
            import re
            hex_patterns = re.findall(r'[0-9a-fA-F]{20,}', b9_str)
            if hex_patterns:
                print(f"\nFound hex patterns in B9:")
                for pattern in hex_patterns:
                    decoded = decode_hex(pattern)
                    if decoded:
                        print(f"  Pattern: {pattern[:50]}...")
                        print(f"  Decoded: {decoded}")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE")
print("=" * 80)

