#!/usr/bin/env python3
"""
DECODE HEX URLS FOUND IN SPREADSHEET
These might be submission links!
"""

import openpyxl
import os
import re

print("=" * 80)
print("🔍 DECODING HEX URLS IN SPREADSHEET")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    # Check List of Disappearances sheet
    if "List of Disappearances" in wb.sheetnames:
        ws = wb["List of Disappearances"]
        
        print(f"\n📄 Sheet: List of Disappearances")
        print(f"   Checking Reference No. column (column E)...")
        
        # Get all hex strings in column E
        print(f"\n📋 ALL HEX STRINGS IN REFERENCE NO. COLUMN:")
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=5, max_col=5):
            cell = row[0]
            if cell.value:
                ref_code = str(cell.value).strip()
                
                # Check if it's hex
                if re.match(r'^[0-9A-Fa-f]{20,}$', ref_code):
                    try:
                        decoded = bytes.fromhex(ref_code).decode('utf-8', errors='ignore')
                        if decoded.strip():
                            print(f"\n   📍 Cell {cell.coordinate}:")
                            print(f"      Hex: {ref_code[:60]}...")
                            print(f"      Decoded: {decoded}")
                            
                            # Check if it's a URL
                            if 'http' in decoded.lower() or 'www' in decoded.lower() or '@' in decoded:
                                print(f"      ✅✅✅ FOUND URL/LINK! ✅✅✅")
                                
                                # Get corresponding name
                                name_cell = ws[f'A{cell.row}']
                                name = name_cell.value if name_cell.value else "N/A"
                                
                                print(f"      Name: {name}")
                                print(f"      → FULL URL: {decoded}")
                    except Exception as e:
                        pass
        
        # Also check Row 15 and 17 specifically (we found URLs there)
        print(f"\n" + "=" * 80)
        print(f"🔍 CHECKING SPECIFIC ROWS WITH URLS")
        print(f"=" * 80)
        
        # Row 17 (E17)
        e17 = ws['E17']
        if e17.value:
            hex_str = str(e17.value).strip()
            if re.match(r'^[0-9A-Fa-f]+$', hex_str):
                try:
                    decoded = bytes.fromhex(hex_str).decode('utf-8', errors='ignore')
                    print(f"\n   ✅ Row 17 (E17):")
                    print(f"      Hex: {hex_str}")
                    print(f"      Decoded: {decoded}")
                    
                    name = ws['A17'].value if ws['A17'].value else "N/A"
                    print(f"      Name: {name}")
                    print(f"      → FULL URL: {decoded}")
                    
                    # Extract full URL if incomplete
                    if 'drive.google.com/file/d/' in decoded:
                        print(f"\n      💡 This is a Google Drive file link!")
                        print(f"         Complete URL might be: {decoded}")
                except Exception as e:
                    print(f"      Error decoding: {e}")
        
        # Row 19 (E19)
        e19 = ws['E19']
        if e19.value:
            hex_str = str(e19.value).strip()
            if re.match(r'^[0-9A-Fa-f]+$', hex_str):
                try:
                    decoded = bytes.fromhex(hex_str).decode('utf-8', errors='ignore')
                    print(f"\n   ✅ Row 19 (E19):")
                    print(f"      Hex: {hex_str}")
                    print(f"      Decoded: {decoded}")
                    
                    name = ws['A19'].value if ws['A19'].value else "N/A"
                    print(f"      Name: {name}")
                    print(f"      → FULL URL: {decoded}")
                except Exception as e:
                    print(f"      Error decoding: {e}")
        
        # Row 15 (we saw something in the sample data)
        e15 = ws['E15']
        if e15.value:
            hex_str = str(e15.value).strip()
            if re.match(r'^[0-9A-Fa-f]+$', hex_str):
                try:
                    decoded = bytes.fromhex(hex_str).decode('utf-8', errors='ignore')
                    print(f"\n   ✅ Row 15 (E15):")
                    print(f"      Hex: {hex_str}")
                    print(f"      Decoded: {decoded}")
                    
                    name = ws['A15'].value if ws['A15'].value else "N/A"
                    print(f"      Name: {name}")
                    print(f"      → Decoded: {decoded}")
                except Exception as e:
                    print(f"      Error decoding: {e}")
    
    wb.close()

print("\n" + "=" * 80)
print("🎯 FINAL RECOMMENDATIONS")
print("=" * 80)

print("""
If URLs were found:
1. ✅ Open the Google Drive file link (Row 17)
2. ✅ Check if it contains submission instructions
3. ✅ The YouTube link (Row 19) might be a red herring

If no URLs:
1. ✅ Check FORM CONFIRMATION EMAIL (most likely)
2. ✅ Go back to ORIGINAL GOOGLE FORMS
3. ✅ Ask professor directly

The answer is confirmed: "thedenisopen"
Now we just need WHERE to submit it!
""")

print("\n" + "=" * 80)

