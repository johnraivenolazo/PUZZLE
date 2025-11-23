#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FIND SUBMISSION INSTRUCTIONS IN EXTRACTED FILES
Since we've come full circle, maybe the instructions are in the files
"""

import openpyxl
import binascii
import os

print("=" * 80)
print("FIND SUBMISSION INSTRUCTIONS - FULL CIRCLE ANALYSIS")
print("=" * 80)

print("""
We've come full circle:
1. Started with ZIP file → Extracted → Found journal → Found "thedenisopen"
2. Went to form → Got reference number → Clicked underscore → Spreadsheet
3. Combined rows → Got URL → Leads back to SAME ZIP file!

This means the submission instructions must be:
- In the extracted files (which we might have missed)
- In the Camera Recovery tab ("WHERE THE ROAD LEADS")
- Or we need to submit "thedenisopen" somewhere specific
""")

print("\n" + "=" * 80)
print("CHECKING CAMERA RECOVERY TAB FOR 'WHERE THE ROAD LEADS'")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

try:
    wb = openpyxl.load_workbook(xlsx_file)
    
    if "Camera Recovery" in wb.sheetnames:
        ws = wb["Camera Recovery"]
        
        print("\nFull Camera Recovery tab content:")
        for row in ws.iter_rows():
            row_data = []
            for cell in row:
                if cell.value:
                    row_data.append(str(cell.value))
                else:
                    row_data.append("")
            if any(row_data):
                print(f"  {' | '.join(row_data)}")
        
        # Focus on B8: "WHERE THE ROAD LEADS"
        print("\n" + "=" * 80)
        print("ANALYZING 'WHERE THE ROAD LEADS' (B8)")
        print("=" * 80)
        
        b8_value = ws['B8'].value
        print(f"\nB8: {b8_value}")
        
        # Check B9 (the row after "WHERE THE ROAD LEADS")
        b9_value = ws['B9'].value
        if b9_value:
            print(f"B9: {b9_value}")
            
            # Try to decode B9 if it's hex
            if isinstance(b9_value, str) and len(b9_value) > 10:
                if all(c in '0123456789ABCDEFabcdef' for c in b9_value):
                    try:
                        decoded = binascii.unhexlify(b9_value).decode('utf-8', errors='ignore')
                        print(f"  → Decoded: {decoded}")
                    except:
                        pass
        
        # Check B11: "what's incomprehensible?"
        b11_value = ws['B11'].value
        if b11_value:
            print(f"\nB11: {b11_value}")
            if isinstance(b11_value, str) and len(b11_value) > 10:
                if all(c in '0123456789ABCDEFabcdef' for c in b11_value):
                    try:
                        decoded = binascii.unhexlify(b11_value).decode('utf-8', errors='ignore')
                        print(f"  → Decoded: {decoded}")
                    except:
                        pass
    
    print("\n" + "=" * 80)
    print("CHECKING IF SUBMISSION IS BACK TO THE FORM")
    print("=" * 80)
    
    print("""
Maybe "WHERE THE ROAD LEADS" means:
- The road leads BACK to where we started
- Submit "thedenisopen" to the ORIGINAL FORM
- Or submit it via "Contact form owner" on the confirmation page

The puzzle has come full circle - maybe the submission is simply:
1. Submit "thedenisopen" to the form (already done)
2. On confirmation page, click "Contact form owner"
3. Send "thedenisopen" to the form owner via the contact dialog
""")
    
    wb.close()
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 80)
print("FINAL ANALYSIS")
print("=" * 80)

print("""
Since we've come full circle to the same ZIP file, the submission must be:

OPTION 1: Submit via "Contact form owner"
- After submitting "thedenisopen" to form
- Click "Contact form owner" on confirmation page
- Send message with "thedenisopen" as the solution

OPTION 2: "WHERE THE ROAD LEADS" = Back to the form
- The road leads back to where we started
- Submit "thedenisopen" directly in the form (already done)
- The form owner will see it and know it's solved

OPTION 3: Check Camera Recovery B9/B11 for hidden submission location
- "WHERE THE ROAD LEADS" might have a continuation
- "what's incomprehensible?" might be a clue
""")

