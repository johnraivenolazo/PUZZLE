#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
COMBINE ROWS 17, 29, 38 BASED ON REFERENCE NUMBER PATTERN
H1D-D17-D29-D38-D3N_ suggests combining these rows
"""

import binascii
import openpyxl

print("=" * 80)
print("COMBINE ROWS 17, 29, 38 - REFERENCE NUMBER PATTERN")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

try:
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["List of Disappearances"]
    
    # Get hex values from rows
    row17_hex = ws['E17'].value  # B47: Avery K. Price
    row29_hex = ws['E29'].value  # B48: Alex P. Carter
    row38_hex = ws['E38'].value  # B49: Zoe L. Ramirez
    
    print("\nReference Number Pattern: H1D-D17-D29-D38-D3N_")
    print("This suggests combining Rows 17, 29, and 38!")
    
    print("\n" + "=" * 80)
    print("DECODING EACH ROW:")
    print("=" * 80)
    
    row17_decoded = binascii.unhexlify(str(row17_hex)).decode('utf-8', errors='ignore')
    row29_decoded = binascii.unhexlify(str(row29_hex)).decode('utf-8', errors='ignore')
    row38_decoded = binascii.unhexlify(str(row38_hex)).decode('utf-8', errors='ignore')
    
    print(f"\nRow 17 (B47): {row17_decoded}")
    print(f"Row 29 (B48): {row29_decoded}")
    print(f"Row 38 (B49): {row38_decoded}")
    
    print("\n" + "=" * 80)
    print("COMBINING TO FORM COMPLETE URL:")
    print("=" * 80)
    
    # Row 17 starts with: https://drive.google.com/file/d/1Oea5K
    # Row 29 might be: QbiAuU9cskqG (middle part of file ID?)
    # Row 38 continues with: ou736XNKZdDtek4/view?usp=sharing
    
    # Try different combinations
    combinations = [
        row17_decoded + row29_decoded + row38_decoded,
        row17_decoded + "/" + row29_decoded + row38_decoded,
        row17_decoded + row29_decoded + "/" + row38_decoded,
    ]
    
    for i, combo in enumerate(combinations, 1):
        print(f"\nCombination {i}: {combo}")
        if 'drive.google.com' in combo and '/file/d/' in combo:
            print(f"  ⭐⭐⭐ VALID GOOGLE DRIVE URL!")
    
    # Also check if Row 29 needs to be decoded differently
    print("\n" + "=" * 80)
    print("ALTERNATIVE: ROW 29 AS BASE64?")
    print("=" * 80)
    
    try:
        import base64
        row29_b64 = base64.b64decode(str(row29_hex)).decode('utf-8', errors='ignore')
        print(f"Row 29 as Base64: {row29_b64}")
        
        combo_b64 = row17_decoded + row29_b64 + row38_decoded
        print(f"\nCombination with Base64: {combo_b64}")
        if 'drive.google.com' in combo_b64:
            print(f"  ⭐⭐⭐ VALID GOOGLE DRIVE URL!")
    except:
        pass
    
    # Check Camera Recovery for clues
    print("\n" + "=" * 80)
    print("CAMERA RECOVERY CLUES:")
    print("=" * 80)
    
    if "Camera Recovery" in wb.sheetnames:
        ws_cr = wb["Camera Recovery"]
        b8_value = ws_cr['B8'].value
        b11_value = ws_cr['B11'].value
        
        print(f"\nB8: {b8_value}")
        print(f"B11: {b11_value}")
        print("\nThese might be clues about what to do next!")
    
    wb.close()
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 80)
print("FINAL RECOMMENDATION:")
print("=" * 80)

print("""
Based on the reference number pattern H1D-D17-D29-D38-D3N_:

1. Row 17 (D17): https://drive.google.com/file/d/1Oea5K
2. Row 29 (D29): QbiAuU9cskqG  
3. Row 38 (D38): ou736XNKZdDtek4/view?usp=sharing

Try combining them to form the complete Google Drive URL!

The complete URL might be:
https://drive.google.com/file/d/1Oea5K[Row29][Row38]

Or check the Camera Recovery tab for "WHERE THE ROAD LEADS" clue!
""")

