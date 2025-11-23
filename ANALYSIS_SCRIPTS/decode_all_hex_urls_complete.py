#!/usr/bin/env python3
"""
DECODE ALL HEX STRINGS IN REFERENCE NO. COLUMN
Find the COMPLETE submission link!
"""

import openpyxl
import os
import re

print("=" * 80)
print("🔍 DECODING ALL HEX STRINGS - FIND COMPLETE URL")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["List of Disappearances"]
    
    print(f"\n📋 Decoding ALL Reference No. (Column E) hex strings...\n")
    
    decoded_urls = []
    all_decoded = []
    
    # Check ALL rows in column E
    for row_num in range(2, ws.max_row + 1):
        cell_e = ws[f'E{row_num}']
        cell_a = ws[f'A{row_num}']
        
        if cell_e.value:
            ref_code = str(cell_e.value).strip()
            name = cell_a.value if cell_a.value else ""
            
            # Check if it's hex
            if re.match(r'^[0-9A-Fa-f]{20,}$', ref_code):
                try:
                    decoded = bytes.fromhex(ref_code).decode('utf-8', errors='ignore')
                    if decoded.strip():
                        all_decoded.append({
                            'row': row_num,
                            'name': name,
                            'hex': ref_code[:50] + '...' if len(ref_code) > 50 else ref_code,
                            'decoded': decoded
                        })
                        
                        # Check if it's a URL
                        if 'http' in decoded.lower() or 'google' in decoded.lower() or 'drive' in decoded.lower():
                            decoded_urls.append({
                                'row': row_num,
                                'name': name,
                                'decoded': decoded
                            })
                            print(f"   ✅ Row {row_num:2d} ({name}):")
                            print(f"      URL: {decoded}")
                            print()
                except:
                    pass
    
    wb.close()
    
    # ============================================================================
    # ANALYZE ALL DECODED STRINGS
    # ============================================================================
    print("\n" + "=" * 80)
    print("📊 ANALYSIS: ALL DECODED STRINGS")
    print("=" * 80)
    
    print(f"\n📋 Total hex strings decoded: {len(all_decoded)}")
    print(f"📋 URLs found: {len(decoded_urls)}")
    
    # Find URL pieces
    print(f"\n🔍 Looking for URL pieces:")
    
    # Row 17 (partial URL)
    row17 = next((d for d in all_decoded if d['row'] == 17), None)
    if row17:
        print(f"\n   Row 17: {row17['decoded']}")
        print(f"      → Looks like: https://drive.google.com/file/d/1Oea5K")
        print(f"      → File ID appears incomplete!")
    
    # Row 38 (continuation?)
    row38 = next((d for d in all_decoded if d['row'] == 38), None)
    if row38:
        print(f"\n   Row 38: {row38['decoded']}")
        print(f"      → Looks like: ou736XNKZdDtek4/view?usp=sharing")
        print(f"      → This might be continuation of file ID!")
    
    # Try combining Row 17 and Row 38
    if row17 and row38:
        print(f"\n💡 TRYING TO COMBINE ROW 17 + ROW 38:")
        
        # Extract file ID from Row 17
        file_id_match = re.search(r'/d/([^/\s]+)', row17['decoded'])
        if file_id_match:
            file_id_part1 = file_id_match.group(1)
            print(f"   Part 1 (Row 17): {file_id_part1}")
        
        # Extract from Row 38
        file_id_part2_match = re.search(r'^([^/]+)/view', row38['decoded'])
        if file_id_part2_match:
            file_id_part2 = file_id_part2_match.group(1)
            print(f"   Part 2 (Row 38): {file_id_part2}")
            
            # Combine
            complete_file_id = file_id_part1 + file_id_part2
            complete_url = f"https://drive.google.com/file/d/{complete_file_id}/view?usp=sharing"
            
            print(f"\n   ✅✅✅ COMPLETE URL:")
            print(f"      → {complete_url}")
        
        # Or Row 38 might be complete file ID
        complete_file_id2 = file_id_part2 if file_id_part2_match else row38['decoded'].split('/')[0]
        complete_url2 = f"https://drive.google.com/file/d/{complete_file_id2}/view?usp=sharing"
        print(f"\n   Alternative URL:")
        print(f"      → {complete_url2}")
    
    # Check other rows for more URL pieces
    print(f"\n" + "=" * 80)
    print("🔍 CHECKING OTHER ROWS FOR URL PIECES")
    print("=" * 80)
    
    for item in all_decoded:
        decoded = item['decoded']
        # Look for Google Drive patterns
        if any(x in decoded.lower() for x in ['drive.google.com', 'file/d/', 'view?', 'usp=', 'sharing']):
            print(f"\n   Row {item['row']:2d} ({item['name']}):")
            print(f"      → {decoded}")
    
    # Look for patterns that might be file IDs
    print(f"\n🔍 Looking for Google Drive file ID patterns:")
    for item in all_decoded:
        decoded = item['decoded']
        # Google Drive file IDs are usually 33 characters, alphanumeric
        if re.match(r'^[A-Za-z0-9]{25,}$', decoded.strip()):
            possible_file_id = decoded.strip()
            if len(possible_file_id) >= 25:  # Reasonable file ID length
                possible_url = f"https://drive.google.com/file/d/{possible_file_id}/view?usp=sharing"
                print(f"\n   Row {item['row']:2d} - Possible file ID: {possible_file_id[:30]}...")
                print(f"      → URL: {possible_url}")

print("\n" + "=" * 80)
print("🎯 FINAL URLS TO TRY")
print("=" * 80)

print("""
Based on Row 17 and Row 38:

1. PRIMARY (Row 17 file ID + Row 38 continuation):
   → https://drive.google.com/file/d/1Oea5Kou736XNKZdDtek4/view?usp=sharing

2. ALTERNATIVE (Row 38 as complete file ID):
   → https://drive.google.com/file/d/ou736XNKZdDtek4/view?usp=sharing

3. ORIGINAL (Row 17 only - incomplete):
   → https://drive.google.com/file/d/1Oea5K/view?usp=sharing (DIDN'T WORK ❌)

TRY OPTION 1 FIRST - That's the complete URL!
""")

print("\n" + "=" * 80)

