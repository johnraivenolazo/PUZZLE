#!/usr/bin/env python3
"""
ALTERNATIVE APPROACH - Find submission links
Maybe it's a Google Forms link, not Drive link!
Or maybe "thedenisopen" is submitted to original form!
"""

import openpyxl
import os
import re

print("=" * 80)
print("🔍 ALTERNATIVE: FIND SUBMISSION LINKS")
print("=" * 80)

print("\n💡 Since Drive links didn't work, checking for:")
print("   1. Google Forms links")
print("   2. Original form submission")
print("   3. Other URL patterns")
print("   4. 'WHERE THE ROAD LEADS' clue\n")

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

all_findings = []

# ============================================================================
# CHECK 1: Camera Recovery - "WHERE THE ROAD LEADS"
# ============================================================================
print("=" * 80)
print("🔍 CHECK 1: 'WHERE THE ROAD LEADS' - DEEP ANALYSIS")
print("=" * 80)

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    if "Camera Recovery" in wb.sheetnames:
        ws = wb["Camera Recovery"]
        
        print(f"\n📄 Camera Recovery Sheet - ALL DATA:")
        
        for row in ws.iter_rows():
            row_data = []
            for cell in row:
                if cell.value:
                    row_data.append(str(cell.value))
            
            if row_data:
                print(f"   {' | '.join(row_data)}")
                
                # Check for "WHERE THE ROAD LEADS"
                if 'WHERE THE ROAD LEADS' in ' '.join(row_data):
                    print(f"      ⭐⭐⭐ FOUND 'WHERE THE ROAD LEADS'!")
                    
                    # Check adjacent rows
                    row_num = row[0].row
                    print(f"\n   🔍 Checking row {row_num} and nearby rows:")
                    
                    for check_row in [row_num - 2, row_num - 1, row_num, row_num + 1, row_num + 2]:
                        if check_row >= 1 and check_row <= ws.max_row:
                            check_data = []
                            for cell in ws[check_row]:
                                if cell.value:
                                    check_data.append(str(cell.value))
                            if check_data:
                                print(f"      Row {check_row}: {' | '.join(check_data)}")
                                
                                # Decode hex if present
                                for item in check_data:
                                    if re.match(r'^[0-9A-Fa-f]{20,}$', item):
                                        try:
                                            decoded = bytes.fromhex(item).decode('utf-8', errors='ignore')
                                            print(f"         Decoded: {decoded}")
                                            if 'http' in decoded.lower() or 'google' in decoded.lower() or 'form' in decoded.lower():
                                                print(f"         ✅✅✅ URL FOUND!")
                                                all_findings.append({
                                                    'source': f'Camera Recovery Row {check_row}',
                                                    'type': 'URL',
                                                    'content': decoded
                                                })
                                        except:
                                            pass
        
        # Check all rows in Camera Recovery for hex patterns
        print(f"\n🔍 Decoding ALL hex in Camera Recovery:")
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_str = str(cell.value).strip()
                    if re.match(r'^[0-9A-Fa-f]{20,}$', cell_str):
                        try:
                            decoded = bytes.fromhex(cell_str).decode('utf-8', errors='ignore')
                            if any(x in decoded.lower() for x in ['http', 'google', 'form', 'submit', 'drive']):
                                print(f"   ✅ Found URL in {cell.coordinate}:")
                                print(f"      → {decoded}")
                                all_findings.append({
                                    'source': f'Camera Recovery {cell.coordinate}',
                                    'type': 'URL',
                                    'content': decoded
                                })
                        except:
                            pass
    
    wb.close()

# ============================================================================
# CHECK 2: Search for Google Forms links
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 2: SEARCH FOR GOOGLE FORMS LINKS")
print("=" * 80)

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    forms_patterns = [
        r'https?://docs\.google\.com/forms/[^\s<>"{}|\\^`\[\]]+',
        r'https?://forms\.google\.com/[^\s<>"{}|\\^`\[\]]+',
        r'[A-Za-z0-9]+\.forms\.google\.com/[^\s<>"{}|\\^`\[\]]+',
    ]
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_str = str(cell.value)
                    
                    # Direct text
                    for pattern in forms_patterns:
                        matches = re.findall(pattern, cell_str, re.IGNORECASE)
                        if matches:
                            for match in matches:
                                print(f"   ✅ Found Google Forms link in {sheet_name} - {cell.coordinate}:")
                                print(f"      → {match}")
                                all_findings.append({
                                    'source': f'{sheet_name} - {cell.coordinate}',
                                    'type': 'GOOGLE FORMS LINK',
                                    'content': match
                                })
                    
                    # Hex encoded
                    if re.match(r'^[0-9A-Fa-f]{20,}$', cell_str):
                        try:
                            decoded = bytes.fromhex(cell_str).decode('utf-8', errors='ignore')
                            for pattern in forms_patterns:
                                matches = re.findall(pattern, decoded, re.IGNORECASE)
                                if matches:
                                    for match in matches:
                                        print(f"   ✅ Found Google Forms link (hex) in {sheet_name} - {cell.coordinate}:")
                                        print(f"      → {match}")
                                        all_findings.append({
                                            'source': f'{sheet_name} - {cell.coordinate} (hex)',
                                            'type': 'GOOGLE FORMS LINK',
                                            'content': match
                                        })
                        except:
                            pass
    
    wb.close()

# ============================================================================
# CHECK 3: Original Form - Check if "thedenisopen" should be submitted there
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 3: ORIGINAL GOOGLE FORMS")
print("=" * 80)

print("""
💡 POSSIBILITY: "thedenisopen" should be submitted to ORIGINAL FORM!

Original form: Campus Experience Feedback Survey
- You submitted: JOHN RAIVEN OLAZO
- Got reference: H1D-D17-D29-D38-D3N_

Maybe:
1. Go back to original form
2. Submit "thedenisopen" in another field?
3. Or check "View your response" for submission link?
4. Or form has updated with new submission field?

🔍 ACTION:
   1. Check your email for form confirmation
   2. Look for "View your response" link
   3. Check if form has another submission field
   4. Or ask: "Where do I submit 'thedenisopen'?"
""")

# ============================================================================
# CHECK 4: "B47" in Row 17 - Special Code?
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 4: 'B47' CODE ANALYSIS")
print("=" * 80)

print("""
💡 Row 17: "B47: Avery K. Price"
   - Name starts with "B47"
   - Journal starts at Day 47
   - Connection: B47 = Day 47?

Possible meanings:
1. "B47" = Code/password
2. "B47" = File ID or part of URL
3. "B47" = Reference to Day 47
4. "B47" + something = complete code

Try:
- B47 as password
- B47 as file ID: https://drive.google.com/file/d/B47/...
- B47day47, B47den13, etc.
""")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("🎯 SUMMARY - SUBMISSION POSSIBILITIES")
print("=" * 80)

if all_findings:
    print(f"\n✅ Found {len(all_findings)} submission links:\n")
    for i, finding in enumerate(all_findings, 1):
        print(f"{i}. [{finding['type']}] from {finding['source']}")
        print(f"   → {finding['content']}")
        print()
else:
    print("\n❌ No Google Forms links found")

print("""
🎯 FINAL POSSIBILITIES:

1. **ORIGINAL GOOGLE FORMS** (MOST LIKELY!)
   → Submit "thedenisopen" to original form
   → Or check form confirmation email for submission link
   → Or form has new field for solution submission

2. **"WHERE THE ROAD LEADS"** clue
   → Camera Recovery sheet, Row 8
   → "Road" = Forest Road Incident
   → "Leads" = where it leads = submission location
   → Check hex in that row and nearby rows

3. **"B47" code**
   → Row 17: "B47: Avery K. Price"
   → Journal starts: Day 47
   → B47 might be code/password/file ID

4. **Ask Professor**
   → "Sir, I solved it. Answer is 'thedenisopen'"
   → "Where should I submit this?"
   → Show your work

5. **Form Confirmation Email**
   → Check your email inbox
   → Look for submission instructions
   → Most likely place!
""")

print("\n" + "=" * 80)
print("🚀 ACTION NOW:")
print("=" * 80)

print("""
1. ✅ Check ORIGINAL GOOGLE FORMS
   → Go back to Campus Experience Feedback Survey
   → Check if there's a submission field for solution
   → Or "View your response" link

2. ✅ Check EMAIL
   → Form confirmation email
   → Look for submission instructions
   → Most likely place!

3. ✅ Check "WHERE THE ROAD LEADS" hex
   → Camera Recovery, Row 8
   → Decode hex in that row and nearby

4. ✅ Try "B47" as code
   → Might be password or file ID
""")

print("\n" + "=" * 80)

