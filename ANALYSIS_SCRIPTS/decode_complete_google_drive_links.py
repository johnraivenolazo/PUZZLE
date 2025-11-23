#!/usr/bin/env python3
"""
DECODE COMPLETE GOOGLE DRIVE LINKS FROM SPREADSHEET
Row 17 and Row 38 might combine to form complete link!
"""

import openpyxl
import os
import re

print("=" * 80)
print("🔍 DECODING COMPLETE GOOGLE DRIVE LINKS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["List of Disappearances"]
    
    # Row 17
    e17 = ws['E17']
    name17 = ws['A17'].value
    
    # Row 38
    e38 = ws['E38']
    name38 = ws['A38'].value
    
    print(f"\n📋 KEY ROWS:")
    print(f"   Row 17: {name17}")
    print(f"   Row 38: {name38}")
    
    # Decode Row 17
    if e17.value:
        hex_str = str(e17.value).strip()
        try:
            decoded17 = bytes.fromhex(hex_str).decode('utf-8', errors='ignore')
            print(f"\n   ✅ Row 17 (E17):")
            print(f"      Decoded: {decoded17}")
        except:
            decoded17 = ""
    else:
        decoded17 = ""
    
    # Decode Row 38
    if e38.value:
        hex_str = str(e38.value).strip()
        try:
            decoded38 = bytes.fromhex(hex_str).decode('utf-8', errors='ignore')
            print(f"\n   ✅ Row 38 (E38):")
            print(f"      Decoded: {decoded38}")
        except:
            decoded38 = ""
    else:
        decoded38 = ""
    
    # Try to combine them
    if decoded17 and decoded38:
        print(f"\n💡 COMBINING ROWS 17 + 38:")
        
        # Row 17 ends with: .../1Oea5K
        # Row 38 starts with: ou736XNKZdDtek4/view?usp=sharing
        
        # They might combine!
        if 'drive.google.com/file/d/' in decoded17 and 'view?usp=sharing' in decoded38:
            # Extract file ID from Row 17
            file_id_match = re.search(r'/d/([^/]+)', decoded17)
            if file_id_match:
                file_id = file_id_match.group(1)
                print(f"      File ID from Row 17: {file_id}")
            
            # Row 38 has the view part
            combined = decoded17 + decoded38
            print(f"      Combined: {combined}")
            
            # Or they might need to be merged differently
            if file_id_match:
                # Try: https://drive.google.com/file/d/{file_id}/view?usp=sharing
                complete_link = f"https://drive.google.com/file/d/{file_id}/view?usp=sharing"
                print(f"\n   ✅✅✅ COMPLETE GOOGLE DRIVE LINK:")
                print(f"      → {complete_link}")
        
        # Or Row 38 might be complete on its own
        if decoded38.startswith('ou') or 'view?usp=sharing' in decoded38:
            # This looks like it's meant to be appended
            # Check what Row 17 ends with
            if decoded17.endswith('K'):
                # Maybe: https://drive.google.com/file/d/1Oea5K{decoded38}/view?usp=sharing
                # Or maybe decoded38 replaces something
                print(f"\n   💡 Row 38 might be continuation or complete path")
                print(f"      Try: https://drive.google.com/file/d/1Oea5K/...{decoded38}")
    
    # Check all rows around these for clues
    print(f"\n" + "=" * 80)
    print(f"🔍 CHECKING NEARBY ROWS FOR CLUES")
    print(f"=" * 80)
    
    for row_num in [15, 16, 17, 18, 19, 37, 38, 39]:
        name = ws[f'A{row_num}'].value
        ref = ws[f'E{row_num}'].value
        
        if ref:
            hex_str = str(ref).strip()
            if re.match(r'^[0-9A-Fa-f]{20,}$', hex_str):
                try:
                    decoded = bytes.fromhex(hex_str).decode('utf-8', errors='ignore')
                    if 'http' in decoded.lower() or 'view' in decoded.lower() or 'usp' in decoded.lower():
                        print(f"\n   Row {row_num}: {name}")
                        print(f"      → {decoded}")
                except:
                    pass
    
    wb.close()

print("\n" + "=" * 80)
print("🎯 SUMMARY")
print("=" * 80)

print("""
✅ FOUND HEX-ENCODED URLS:
   - Row 17: https://drive.google.com/file/d/1Oea5K
   - Row 38: ou736XNKZdDtek4/view?usp=sharing
   - Row 19: https://youtube.com/ (probably red herring)

💡 POSSIBLE COMPLETE LINKS:
   1. https://drive.google.com/file/d/1Oea5K/view?usp=sharing
   2. Row 17 + Row 38 combined
   3. Row 38 alone as continuation

🚀 ACTION:
   Try opening Row 17 link: https://drive.google.com/file/d/1Oea5K
   Or complete it with Row 38: https://drive.google.com/file/d/1Oea5K/view?usp=sharing
""")

print("\n" + "=" * 80)

