#!/usr/bin/env python3
"""
FINAL COMPREHENSIVE SEARCH FOR SUBMISSION INSTRUCTIONS
Focus: Where to submit "thedenisopen"
"""

import openpyxl
import os
import re

print("=" * 80)
print("🎯 FINAL SEARCH: WHERE TO SUBMIT")
print("=" * 80)

print("\n📝 DECODED MESSAGE:")
print("   'DEN = ME IS THE SOIL' = The submission is IN the foundation/base")
print("   'thedenisopen' = THE ANSWER (confirmed)")
print("\n🔍 Now finding WHERE to submit it...\n")

all_findings = []

# ============================================================================
# CHECK 1: Spreadsheet - Re-check EVERYTHING
# ============================================================================
print("=" * 80)
print("📊 CHECK 1: SPREADSHEET - RE-CHECK EVERY CELL")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        
        print(f"\n📄 Sheet: {sheet_name}")
        
        # Check EVERY cell for submission-related content
        submission_keywords = [
            'submit', 'submission', 'send', 'email', 'upload', 'form',
            'ipasa', 'instruction', 'where', 'how', 'solution', 'answer',
            'thedenisopen', 'denisopen', 'den', 'open'
        ]
        
        found_cells = []
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_str = str(cell.value).lower()
                    for keyword in submission_keywords:
                        if keyword in cell_str:
                            found_cells.append({
                                'cell': cell.coordinate,
                                'keyword': keyword,
                                'value': cell.value
                            })
        
        if found_cells:
            print(f"   ✅ Found {len(found_cells)} cells with keywords:")
            for item in found_cells[:10]:  # Show first 10
                print(f"      {item['cell']}: '{item['keyword']}' in '{str(item['value'])[:80]}'")
                all_findings.append({
                    'source': f'{sheet_name} - {item["cell"]}',
                    'type': 'KEYWORD MATCH',
                    'content': str(item['value'])
                })
        else:
            print(f"   ❌ No submission keywords found")

# ============================================================================
# CHECK 2: Check for Hidden Sheets or Worksheets
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 2: HIDDEN SHEETS")
print("=" * 80)

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    all_sheets = wb.sheetnames
    print(f"\n📋 All sheets: {all_sheets}")
    
    for sheet in wb.worksheets:
        if sheet.sheet_state == 'hidden' or sheet.sheet_state == 'veryHidden':
            print(f"   ✅ HIDDEN SHEET FOUND: {sheet.title}")
            all_findings.append({
                'source': 'Workbook',
                'type': 'HIDDEN SHEET',
                'content': sheet.title
            })
            # Unhide and check
            sheet.sheet_state = 'visible'
            wb.save('temp_unhidden.xlsx')
            print(f"      → Unhidden and saved to temp_unhidden.xlsx")

# ============================================================================
# CHECK 3: Check Spreadsheet Header/Footer
# ============================================================================
print("\n" + "=" * 80)
print("📋 CHECK 3: SPREADSHEET HEADERS/FOOTERS")
print("=" * 80)

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        
        # Check header/footer (if any)
        if ws.header_footer:
            print(f"\n   Sheet {sheet_name} has header/footer")
            if ws.header_footer.oddHeader:
                print(f"      Header: {ws.header_footer.oddHeader}")
            if ws.header_footer.oddFooter:
                print(f"      Footer: {ws.header_footer.oddFooter}")

# ============================================================================
# CHECK 4: Look for Instructions in Filename
# ============================================================================
print("\n" + "=" * 80)
print("📝 CHECK 4: FILENAMES FOR CLUES")
print("=" * 80)

print(f"\n📂 File: F89E9HWEFLKJ32.zip")
print(f"   Try decoding:")
print(f"   - Hex: {bytes.fromhex('F89E9HWEFLKJ32'[:len('F89E9HWEFLKJ32')//2*2]).decode('utf-8', errors='ignore') if len('F89E9HWEFLKJ32') % 2 == 0 else 'Odd length'}")

# Try to decode filename
filename = "F89E9HWEFLKJ32"
print(f"\n   Filename analysis:")
print(f"   - Length: {len(filename)}")
print(f"   - Characters: {set(filename)}")
print(f"   - Might be Base64, hex, or encoded")

# ============================================================================
# CHECK 5: The [REDACTED] Section - What Could Be There
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECK 5: [REDACTED] SECTION ANALYSIS")
print("=" * 80)

print("""
📝 Context:
   "(there's something hidden in the split between words: [REDACTED])"

💡 Interpretation:
   - "split between words" = Between "words" and "Day"
   - [REDACTED] = What's hidden there
   - Could be:
     1. Submission URL
     2. Email address
     3. Form link
     4. Password
     5. Instruction text

🔍 Possible content in [REDACTED]:
   - "submit to: [email/url]"
   - "answer is thedenisopen"
   - "check folder description"
   - URL to submission form
""")

# ============================================================================
# FINAL RECOMMENDATIONS
# ============================================================================
print("\n" + "=" * 80)
print("🎯 FINAL RECOMMENDATIONS")
print("=" * 80)

print("""
Based on "DEN = ME IS THE SOIL" (foundation/base):

1. ✅ GOOGLE DRIVE FOLDER DESCRIPTION (MOST LIKELY!)
   → "DEN = ME IS THE SOIL" = "I am the foundation"
   → The BASE folder must contain submission instructions
   → Right-click folder → Details → Check description

2. ✅ CHECK FORM CONFIRMATION EMAIL
   → Your original Google Forms submission
   → Email confirmation might have submission link
   → Check inbox/spam folder

3. ✅ THE [REDACTED] IS INTENTIONALLY HIDDEN
   → Professor wants you to find it another way
   → Maybe in Google Drive folder description
   → Or in the original form

4. ✅ ASK PROFESSOR DIRECTLY
   → "Sir, I found the answer 'thedenisopen', where do I submit it?"
   → Show your work/proof
   → This is valid - you solved the puzzle!

5. ✅ CHECK IF ZIP FILENAME DECODES TO SOMETHING
   → F89E9HWEFLKJ32 might decode to URL or instruction
""")

print("\n" + "=" * 80)
print("💡 SUMMARY")
print("=" * 80)

print("""
✅ ANSWER FOUND: "thedenisopen"
❌ WHERE TO SUBMIT: Still unknown

Most likely locations:
1. Google Drive folder description
2. Form confirmation email
3. Original Google Forms (check for submission link)

Action: Check these 3 places NOW!
""")

print("\n" + "=" * 80)

