#!/usr/bin/env python3
"""
CAREFUL HEX ANALYSIS - Check ALL rows for URL patterns
Maybe the file ID is in multiple pieces across rows
"""

import openpyxl
import os
import re
import base64

print("=" * 80)
print("🔍 CAREFUL HEX ANALYSIS - ALL ROWS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["List of Disappearances"]
    
    print(f"\n📋 Analyzing ALL rows in Reference No. column (E)...\n")
    
    all_rows_data = []
    
    # Collect all data
    for row_num in range(1, ws.max_row + 1):
        cell_a = ws[f'A{row_num}']
        cell_e = ws[f'E{row_num}']
        
        name = cell_a.value if cell_a.value else ""
        ref_code = cell_e.value if cell_e.value else ""
        
        if ref_code:
            ref_str = str(ref_code).strip()
            all_rows_data.append({
                'row': row_num,
                'name': name,
                'ref': ref_str
            })
    
    # Decode ALL hex strings
    print("=" * 80)
    print("📊 ALL DECODED REFERENCE CODES")
    print("=" * 80)
    
    for item in all_rows_data:
        ref_str = item['ref']
        
        # Check if hex
        if re.match(r'^[0-9A-Fa-f]{10,}$', ref_str):
            try:
                decoded = bytes.fromhex(ref_str).decode('utf-8', errors='ignore')
                if decoded.strip():
                    print(f"\n   Row {item['row']:2d}: {item['name']}")
                    print(f"      Hex: {ref_str[:60]}...")
                    print(f"      Decoded: {decoded[:100]}")
                    
                    # Check for Google Drive patterns
                    if any(x in decoded.lower() for x in ['drive.google', 'file/d/', 'docs.google', 'forms.google']):
                        print(f"      ✅✅✅ GOOGLE URL FOUND!")
            except:
                pass
    
    # Try to find file ID pattern
    print("\n" + "=" * 80)
    print("🔍 LOOKING FOR FILE ID PATTERNS")
    print("=" * 80)
    
    print("\n💡 Google Drive file IDs are usually:")
    print("   - 33 characters long (or 25-44 chars)")
    print("   - Alphanumeric (A-Z, a-z, 0-9)")
    print("   - Format: https://drive.google.com/file/d/{FILE_ID}/view")
    
    # Try extracting file IDs from decoded strings
    file_id_candidates = []
    
    for item in all_rows_data:
        ref_str = item['ref']
        if re.match(r'^[0-9A-Fa-f]{20,}$', ref_str):
            try:
                decoded = bytes.fromhex(ref_str).decode('utf-8', errors='ignore')
                
                # Extract file ID if present
                file_id_match = re.search(r'/d/([A-Za-z0-9_-]{20,})', decoded)
                if file_id_match:
                    file_id = file_id_match.group(1)
                    file_id_candidates.append({
                        'row': item['row'],
                        'name': item['name'],
                        'file_id': file_id,
                        'full_decoded': decoded
                    })
                    print(f"\n   ✅ Row {item['row']:2d} ({item['name']}):")
                    print(f"      File ID: {file_id}")
                    print(f"      Length: {len(file_id)} chars")
                
                # Or check if entire decoded string is a file ID
                if re.match(r'^[A-Za-z0-9_-]{20,}$', decoded.strip()):
                    possible_id = decoded.strip()
                    if 20 <= len(possible_id) <= 44:
                        file_id_candidates.append({
                            'row': item['row'],
                            'name': item['name'],
                            'file_id': possible_id,
                            'full_decoded': decoded
                        })
                        print(f"\n   ✅ Row {item['row']:2d} ({item['name']}):")
                        print(f"      Possible File ID: {possible_id}")
                        print(f"      Length: {len(possible_id)} chars")
            except:
                pass
    
    # Try combining adjacent rows
    print("\n" + "=" * 80)
    print("🔍 TRYING TO COMBINE ADJACENT ROWS")
    print("=" * 80)
    
    # Row 17 and nearby rows
    row17 = next((d for d in all_rows_data if d['row'] == 17), None)
    row16 = next((d for d in all_rows_data if d['row'] == 16), None)
    row18 = next((d for d in all_rows_data if d['row'] == 18), None)
    row38 = next((d for d in all_rows_data if d['row'] == 38), None)
    
    if row17 and row38:
        print(f"\n💡 Row 17 + Row 38:")
        
        # Decode both
        ref17 = str(row17['ref']).strip()
        ref38 = str(row38['ref']).strip()
        
        try:
            decoded17 = bytes.fromhex(ref17).decode('utf-8', errors='ignore')
            decoded38 = bytes.fromhex(ref38).decode('utf-8', errors='ignore')
            
            print(f"   Row 17: {decoded17}")
            print(f"   Row 38: {decoded38}")
            
            # Try different combinations
            print(f"\n   🔗 Possible combinations:")
            
            # Option 1: File ID from Row 17 + Row 38
            match17 = re.search(r'/d/([^/\s]+)', decoded17)
            match38 = re.search(r'^([^/]+)/view', decoded38)
            
            if match17 and match38:
                id17 = match17.group(1)
                id38 = match38.group(1)
                
                # Combine
                combined1 = id17 + id38
                url1 = f"https://drive.google.com/file/d/{combined1}/view?usp=sharing"
                print(f"     1. Combined IDs: {combined1}")
                print(f"        → {url1}")
                
                # Or id38 alone
                url2 = f"https://drive.google.com/file/d/{id38}/view?usp=sharing"
                print(f"     2. Row 38 ID only: {id38}")
                print(f"        → {url2}")
            
            # Option 2: Extract everything between /d/ and /view
            full_pattern = decoded17 + decoded38
            file_id_match = re.search(r'/d/([^/]+)/view', full_pattern)
            if file_id_match:
                complete_id = file_id_match.group(1)
                url3 = f"https://drive.google.com/file/d/{complete_id}/view?usp=sharing"
                print(f"     3. Extracted from combined: {complete_id}")
                print(f"        → {url3}")
        
        except Exception as e:
            print(f"   Error: {e}")
    
    # Check if Jacques Euan is in the names
    print("\n" + "=" * 80)
    print("🔍 SEARCHING FOR JACQUES EUAN")
    print("=" * 80)
    
    jacques_found = False
    for item in all_rows_data:
        name_str = str(item['name']).upper()
        if 'JACQUES' in name_str or 'EUAN' in name_str:
            jacques_found = True
            print(f"\n   ✅✅✅ FOUND in Row {item['row']}:")
            print(f"      Name: {item['name']}")
            print(f"      Reference: {item['ref'][:60]}...")
            
            # Decode his reference code
            ref_str = str(item['ref']).strip()
            if re.match(r'^[0-9A-Fa-f]{10,}$', ref_str):
                try:
                    decoded = bytes.fromhex(ref_str).decode('utf-8', errors='ignore')
                    print(f"      Decoded: {decoded}")
                    if 'http' in decoded.lower() or 'google' in decoded.lower():
                        print(f"      ✅✅✅ URL FOUND FOR JACQUES EUAN!")
                except:
                    pass
    
    if not jacques_found:
        print(f"\n   ❌ Jacques Euan not found in spreadsheet")
    
    # Check Day 47 connection
    print("\n" + "=" * 80)
    print("🔍 DAY 47 CONNECTION")
    print("=" * 80)
    
    # Maybe Row 47 has something? Or row number 47?
    print(f"\n💡 Checking if Row 47 or Row number 47 has special data:")
    
    row47 = next((d for d in all_rows_data if d['row'] == 47), None)
    if row47:
        print(f"   ✅ Row 47 exists!")
        print(f"      Name: {row47['name']}")
        print(f"      Reference: {row47['ref'][:60]}...")
    else:
        print(f"   ❌ Row 47 doesn't exist (only {ws.max_row} rows)")
    
    # Check if any row number relates to Day 47
    for item in all_rows_data:
        if '47' in str(item['row']) or '47' in str(item['name']) or '47' in str(item['ref']):
            print(f"\n   ✅ Row {item['row']} has '47':")
            print(f"      Name: {item['name']}")
            print(f"      Reference: {item['ref'][:60]}...")

print("\n" + "=" * 80)
print("🎯 SUMMARY OF FINDINGS")
print("=" * 80)

print("""
✅ FOUND:
   - Row 17: https://drive.google.com/file/d/1Oea5K (incomplete)
   - Row 38: ou736XNKZdDtek4/view?usp=sharing (continuation?)

❌ TRIED:
   - https://drive.google.com/file/d/1Oea5K/view?usp=sharing (didn't work)
   - https://drive.google.com/file/d/1Oea5Kou736XNKZdDtek4/view?usp=sharing (didn't work)

💡 NEXT STEPS:
   1. Check if Jacques Euan is a person in the list
   2. Check Day 47 connection (maybe row 47?)
   3. Check form confirmation email
   4. Maybe file ID is in multiple pieces (need to combine more rows?)
   5. Maybe it's a Google Forms link, not Drive link?
""")

print("\n" + "=" * 80)

