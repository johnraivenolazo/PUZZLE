#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DECODE B9 - WHERE THE ROAD LEADS CONTINUATION
"""

import binascii
import openpyxl
import re

print("=" * 80)
print("DECODE B9 - WHERE THE ROAD LEADS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

try:
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["Camera Recovery"]
    
    b9_value = ws['B9'].value
    print(f"\nB9 raw value: {b9_value}")
    
    # Extract hex part
    hex_match = re.search(r'([0-9A-Fa-f]+)', str(b9_value))
    if hex_match:
        hex_str = hex_match.group(1)
        print(f"\nExtracted hex: {hex_str}")
        
        try:
            decoded = binascii.unhexlify(hex_str).decode('utf-8', errors='ignore')
            print(f"Decoded: {decoded}")
        except:
            pass
    
    # Also check for "ROAD6120" pattern (the password we found)
    if 'ROAD' in str(b9_value).upper() or '6120' in str(b9_value):
        print(f"\n⭐ Found ROAD/6120 reference in B9!")
        print("This was the ZIP password - maybe it's also a clue?")
    
    # Check what "what's incomprehensible?" means
    b11_value = ws['B11'].value
    print(f"\nB11: {b11_value}")
    
    if isinstance(b11_value, str) and all(c in '0123456789ABCDEFabcdef' for c in b11_value):
        try:
            decoded_b11 = binascii.unhexlify(b11_value).decode('utf-8', errors='ignore')
            print(f"B11 decoded: {decoded_b11}")
            print("\n'what's incomprehensible?' might refer to:")
            print("- The corrupted text in B9")
            print("- The submission instructions themselves")
            print("- Or something we haven't decoded yet")
        except:
            pass
    
    print("\n" + "=" * 80)
    print("INTERPRETATION")
    print("=" * 80)
    
    print("""
"WHERE THE ROAD LEADS" (B8) followed by B9 suggests:

The road leads back to where we started - the form!

Since we've come full circle:
1. ZIP → Journal → "thedenisopen"
2. Form → Reference number → Spreadsheet → URL → Back to ZIP

The submission must be:
- Submit "thedenisopen" to the form (DONE)
- Click "Contact form owner" on confirmation page
- Send "thedenisopen" as the solution

OR

The "road" is the form itself - submitting "thedenisopen" 
to the form IS the submission!
""")
    
    wb.close()
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

