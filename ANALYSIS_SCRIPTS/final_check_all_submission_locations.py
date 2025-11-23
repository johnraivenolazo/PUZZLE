#!/usr/bin/env python3
"""
FINAL CHECK: All possible submission locations
Since folder description is empty and comments disabled
"""

import openpyxl
import os
import re

print("=" * 80)
print("🔍 FINAL CHECK: ALL SUBMISSION POSSIBILITIES")
print("=" * 80)

print("\n❌ CONFIRMED:")
print("   - Google Drive folder description: EMPTY")
print("   - Google Docs comments: DISABLED")
print("\n🔍 Checking all other possibilities...\n")

all_clues = []

# ============================================================================
# CHECK 1: Camera Recovery Sheet - "WHERE THE ROAD LEADS"
# ============================================================================
print("=" * 80)
print("🔍 CHECK 1: CAMERA RECOVERY - 'WHERE THE ROAD LEADS'")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    if "Camera Recovery" in wb.sheetnames:
        ws = wb["Camera Recovery"]
        
        print(f"\n📄 Camera Recovery Sheet Analysis:")
        print(f"   Dimensions: {ws.max_row} rows x {ws.max_column} columns")
        
        # Print ALL data
        print(f"\n📋 ALL DATA IN CAMERA RECOVERY SHEET:")
        for row_idx, row in enumerate(ws.iter_rows(), 1):
            row_data = []
            for cell in row:
                if cell.value:
                    row_data.append(str(cell.value))
            
            if row_data:
                print(f"   Row {row_idx:2d}: {' | '.join(row_data)}")
                
                # Check for "WHERE THE ROAD LEADS"
                row_text = ' '.join(row_data)
                if 'WHERE THE ROAD LEADS' in row_text:
                    print(f"      ⭐ FOUND 'WHERE THE ROAD LEADS' in Row {row_idx}!")
                    all_clues.append({
                        'source': f'Camera Recovery - Row {row_idx}',
                        'content': row_text
                    })
        
        # Check for hex/Base64 patterns
        print(f"\n🔍 Checking for encoded data:")
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_str = str(cell.value)
                    # Check if it's hex
                    if re.match(r'^[0-9A-Fa-f]{20,}$', cell_str):
                        print(f"   ✅ Possible hex: {cell_str[:50]}...")
                        try:
                            decoded = bytes.fromhex(cell_str).decode('utf-8', errors='ignore')
                            if decoded.strip() and len(decoded) > 5:
                                print(f"      Decoded: {decoded[:100]}")
                                if any(kw in decoded.lower() for kw in ['http', 'google', 'submit', 'form', 'email']):
                                    print(f"      ✅✅✅ FOUND URL/SUBMISSION LINK! ✅✅✅")
                                    all_clues.append({
                                        'source': 'Camera Recovery - Hex',
                                        'type': 'DECODED URL',
                                        'content': decoded
                                    })
                        except:
                            pass
                    
                    # Check if it's Base64
                    if re.match(r'^[A-Za-z0-9+/]{20,}={0,2}$', cell_str):
                        print(f"   ✅ Possible Base64: {cell_str[:50]}...")
                        try:
                            decoded = base64.b64decode(cell_str).decode('utf-8', errors='ignore')
                            if decoded.strip() and len(decoded) > 5:
                                print(f"      Decoded: {decoded[:100]}")
                                if any(kw in decoded.lower() for kw in ['http', 'google', 'submit', 'form', 'email']):
                                    print(f"      ✅✅✅ FOUND URL/SUBMISSION LINK! ✅✅✅")
                                    all_clues.append({
                                        'source': 'Camera Recovery - Base64',
                                        'type': 'DECODED URL',
                                        'content': decoded
                                    })
                        except:
                            pass
    
    wb.close()

# ============================================================================
# CHECK 2: All Spreadsheet Cells - Look for URLs
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 2: ALL SPREADSHEET CELLS - URL SEARCH")
print("=" * 80)

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    url_patterns = [
        r'https?://[^\s<>"{}|\\^`\[\]]+',
        r'www\.[^\s<>"{}|\\^`\[\]]+',
        r'[a-z0-9]+\.google\.[a-z]+[/\w]*',
        r'[a-z0-9]+\.forms\.[a-z]+[/\w]*',
        r'[a-z0-9]+@[a-z0-9]+\.[a-z]+',
    ]
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        
        found_urls = []
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_str = str(cell.value)
                    for pattern in url_patterns:
                        matches = re.findall(pattern, cell_str, re.IGNORECASE)
                        found_urls.extend(matches)
        
        if found_urls:
            print(f"\n   ✅ Sheet '{sheet_name}' has URLs:")
            for url in set(found_urls):
                print(f"      → {url}")
                all_clues.append({
                    'source': f'{sheet_name}',
                    'type': 'URL',
                    'content': url
                })
    
    wb.close()

# ============================================================================
# CHECK 3: Original Form Link - Need to Check
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 3: ORIGINAL GOOGLE FORMS")
print("=" * 80)

print("""
📝 Original Google Forms:
   - You submitted: Campus Experience Feedback Survey
   - Submitted name: JOHN RAIVEN OLAZO
   - Got reference: H1D-D17-D29-D38-D3N_

💡 ACTION REQUIRED:
   1. Go back to original Google Forms link
   2. Check confirmation page
   3. Check for "View your response" link
   4. Check email for confirmation with submission link
   5. The form might have updated with submission instructions
""")

# ============================================================================
# CHECK 4: F89E9HWEFLKJ32 - Decode Filename
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 4: DECODE ZIP FILENAME")
print("=" * 80)

filename = "F89E9HWEFLKJ32"

print(f"\n📝 Filename: {filename}")
print(f"   Length: {len(filename)} characters")

# Try hex decoding (partial)
try:
    if len(filename) % 2 == 0:
        decoded_hex = bytes.fromhex(filename).decode('utf-8', errors='ignore')
        print(f"   Hex decoded: {decoded_hex}")
except:
    pass

# Try Base64 decoding
try:
    import base64
    decoded_b64 = base64.b64decode(filename + '==').decode('utf-8', errors='ignore')
    print(f"   Base64 decoded: {decoded_b64}")
except:
    pass

# Check character patterns
print(f"\n   Character analysis:")
print(f"   - Alphanumeric: {all(c.isalnum() for c in filename)}")
print(f"   - Unique chars: {len(set(filename))}")

# ============================================================================
# CHECK 5: Check All Hex Codes in Spreadsheet
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 5: DECODE ALL HEX IN SPREADSHEET")
print("=" * 80)

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        
        print(f"\n📄 Sheet: {sheet_name}")
        hex_found = 0
        
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_str = str(cell.value).strip()
                    # Check if it looks like hex (long strings)
                    if re.match(r'^[0-9A-Fa-f]{30,}$', cell_str):
                        hex_found += 1
                        try:
                            decoded = bytes.fromhex(cell_str).decode('utf-8', errors='ignore')
                            if decoded.strip() and any(c.isprintable() for c in decoded):
                                # Check for URLs or submission keywords
                                if any(kw in decoded.lower() for kw in ['http', 'google', 'submit', 'form', 'email', '@']):
                                    print(f"   ✅✅✅ FOUND SUBMISSION CLUE in {cell.coordinate}:")
                                    print(f"      Hex: {cell_str[:50]}...")
                                    print(f"      Decoded: {decoded}")
                                    all_clues.append({
                                        'source': f'{sheet_name} - {cell.coordinate}',
                                        'type': 'HEX DECODED',
                                        'content': decoded
                                    })
                        except:
                            pass
        
        if hex_found > 0:
            print(f"   Total hex strings found: {hex_found}")
    
    wb.close()

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("🎯 SUMMARY OF ALL FINDINGS")
print("=" * 80)

if all_clues:
    print(f"\n✅ Found {len(all_clues)} potential clues:\n")
    for i, clue in enumerate(all_clues, 1):
        print(f"{i}. [{clue.get('type', 'CLUE')}] from {clue['source']}")
        print(f"   → {clue['content'][:150]}")
        print()
else:
    print("\n❌ No additional submission clues found in files")

# ============================================================================
# FINAL RECOMMENDATIONS
# ============================================================================
print("\n" + "=" * 80)
print("💡 FINAL RECOMMENDATIONS")
print("=" * 80)

print("""
Since folder description is empty and comments disabled:

1. ✅ CHECK FORM CONFIRMATION EMAIL
   → Most likely place for submission instructions
   → Check inbox/spam folder
   → Look for "Submit solution" link

2. ✅ GO BACK TO ORIGINAL GOOGLE FORMS
   → The form might have updated
   → Check for submission link
   → Check "View your response" page

3. ✅ ASK PROFESSOR DIRECTLY
   → Say: "Sir, I solved it. Answer is 'thedenisopen'"
   → Ask: "Where should I submit this?"
   → Show your work (all analysis documents)

4. ✅ CHECK "WHERE THE ROAD LEADS" IN CAMERA RECOVERY
   → That phrase might be a clue
   → "Road" = Forest Road Incident
   → "Leads" = where it leads to = submission location

The professor said: "malalaman nila na nasolve na pag nakita nila yung instructions"
= The instructions MUST be visible somewhere!

Most likely: FORM CONFIRMATION EMAIL or ORIGINAL FORMS!
""")

print("\n" + "=" * 80)

