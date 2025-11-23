#!/usr/bin/env python3
"""
DECODE ROW 9 IN CAMERA RECOVERY - "WHERE THE ROAD LEADS" context
This might have the submission link!
"""

import openpyxl
import os
import re

print("=" * 80)
print("🔍 DECODING CAMERA RECOVERY ROW 9 - WHERE THE ROAD LEADS")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    ws = wb["Camera Recovery"]
    
    print(f"\n📋 Camera Recovery - Rows around 'WHERE THE ROAD LEADS':\n")
    
    # Row 8: WHERE THE ROAD LEADS
    # Row 9: Hex encoded - THIS MIGHT BE THE SUBMISSION LINK!
    
    row9 = None
    for row in ws.iter_rows(min_row=9, max_row=9):
        for cell in row:
            if cell.column == 2 and cell.value:  # Column B (Log Entry)
                row9 = str(cell.value).strip()
                break
    
    if row9:
        print(f"📝 Row 9 (Log Entry): {row9}")
        
        # Check if it's hex
        if re.match(r'^[0-9A-Fa-f]+$', row9):
            print(f"\n✅ Row 9 is hex encoded!")
            print(f"   Length: {len(row9)} characters")
            
            # Decode
            try:
                decoded = bytes.fromhex(row9).decode('utf-8', errors='ignore')
                print(f"\n✅✅✅ DECODED:")
                print(f"   → {decoded}")
                
                # Clean it up (remove corruption characters)
                cleaned = re.sub(r'[^\x20-\x7E]+', '', decoded)  # ASCII only
                print(f"\n   Cleaned (ASCII only):")
                print(f"   → {cleaned}")
                
                # Extract URLs
                url_patterns = [
                    r'https?://[^\s<>"{}|\\^`\[\]]+',
                    r'www\.[^\s<>"{}|\\^`\[\]]+',
                    r'[a-z0-9]+\.google\.[a-z]+[/\w]*',
                    r'[a-z0-9]+\.forms\.[a-z]+[/\w]*',
                ]
                
                print(f"\n🔍 Searching for URLs:")
                for pattern in url_patterns:
                    matches = re.findall(pattern, cleaned + decoded, re.IGNORECASE)
                    if matches:
                        print(f"   ✅ Found URLs:")
                        for url in matches:
                            print(f"      → {url}")
                
                # Look for "which road leads" pattern
                if 'which road leads' in decoded.lower() or 'which road' in decoded.lower():
                    print(f"\n💡 Found 'which road leads' pattern!")
                    print(f"   Full decoded: {decoded}")
                    
                    # Try to extract what comes after
                    match = re.search(r'which road leads[^\s]*\s*(.+)', decoded, re.IGNORECASE)
                    if match:
                        after = match.group(1)
                        print(f"\n   After 'which road leads': {after}")
                
                # Check for file IDs or codes
                # The decoded might say "which road leads to X" where X is submission location
                
            except Exception as e:
                print(f"\n   Error decoding: {e}")
        
        # Check Row 7 too (has "thisisnotthepassword")
        row7 = None
        for row in ws.iter_rows(min_row=7, max_row=7):
            for cell in row:
                if cell.column == 2 and cell.value:
                    row7 = str(cell.value).strip()
                    break
        
        if row7 and re.match(r'^[0-9A-Fa-f]+$', row7):
            try:
                decoded7 = bytes.fromhex(row7).decode('utf-8', errors='ignore')
                print(f"\n📝 Row 7: {decoded7}")
                print(f"   → 'thisisnotthepassword' (red herring)")
            except:
                pass
        
        # Check Row 6 (H1D1D9D2F3D)
        row6 = None
        for row in ws.iter_rows(min_row=6, max_row=6):
            for cell in row:
                if cell.column == 2 and cell.value:
                    row6 = str(cell.value).strip()
                    break
        
        if row6:
            print(f"\n📝 Row 6: {row6}")
            if row6 == "H1D1D9D2F3D":
                print(f"   → Looks like reference number pattern!")
                print(f"   → Similar to: H1D-D17-D29-D38-D3N_")
    
    # Check Row 9 more carefully - it might have multiple pieces
    print(f"\n" + "=" * 80)
    print("🔍 DEEP ANALYSIS OF ROW 9")
    print("=" * 80)
    
    if row9 and re.match(r'^[0-9A-Fa-f]+$', row9):
        # Try different decoding approaches
        print(f"\n📝 Row 9 hex: {row9[:100]}...")
        print(f"   Full length: {len(row9)} characters")
        
        # Split into chunks and decode separately
        print(f"\n💡 Trying to decode in chunks:")
        chunk_size = len(row9) // 3
        
        for i in range(0, len(row9) - chunk_size + 1, chunk_size):
            chunk = row9[i:i+chunk_size*2]  # Take more for hex
            if len(chunk) >= 10:  # Minimum hex length
                try:
                    decoded_chunk = bytes.fromhex(chunk).decode('utf-8', errors='ignore')
                    if decoded_chunk.strip() and any(c.isprintable() for c in decoded_chunk):
                        print(f"   Chunk {i//chunk_size + 1}: {decoded_chunk[:80]}")
                        if 'http' in decoded_chunk.lower() or 'google' in decoded_chunk.lower():
                            print(f"      ✅✅✅ URL FOUND IN CHUNK!")
                except:
                    pass

print("\n" + "=" * 80)
print("🎯 SUMMARY")
print("=" * 80)

print("""
✅ FOUND:
   - Row 8: "WHERE THE ROAD LEADS"
   - Row 9: Hex encoded (might contain submission link)
   - Row 7: "thisisnotthepassword" (red herring)

🔍 Row 9 decoded might contain:
   - "which road leads to X" where X = submission location
   - Google Forms/Drive link
   - Submission instructions

🚀 ACTION:
   1. Decode Row 9 completely
   2. Look for URLs or submission instructions
   3. Check original Google Forms
   4. Check email for confirmation
""")

print("\n" + "=" * 80)

