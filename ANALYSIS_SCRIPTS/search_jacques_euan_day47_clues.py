#!/usr/bin/env python3
"""
Search for Jacques Euan and analyze Day 47 connection
Focus on NON-OBVIOUS clues
"""

import openpyxl
import os
import re
import zipfile

print("=" * 80)
print("🔍 SEARCHING: JACQUES EUAN + DAY 47 NON-OBVIOUS CLUES")
print("=" * 80)

print("\n💡 Key insight: Obvious = distractions, NON-OBVIOUS = real clues!\n")

# ============================================================================
# SEARCH 1: Find Jacques Euan in Spreadsheet
# ============================================================================
print("=" * 80)
print("🔍 SEARCH 1: FIND JACQUES EUAN IN SPREADSHEET")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if os.path.exists(xlsx_file):
    wb = openpyxl.load_workbook(xlsx_file)
    
    found_jacques = False
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        
        print(f"\n📄 Checking sheet: {sheet_name}")
        
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    cell_str = str(cell.value).upper()
                    if 'JACQUES' in cell_str or 'EUAN' in cell_str:
                        found_jacques = True
                        print(f"   ✅✅✅ FOUND 'Jacques' or 'Euan' in {cell.coordinate}!")
                        print(f"      Value: {cell.value}")
                        print(f"      Row: {cell.row}, Column: {cell.column}")
                        
                        # Get full row data
                        row_data = [str(cell.value) if cell.value else "" for cell in ws[cell.row]]
                        print(f"      Full row: {' | '.join(row_data)}")
    
    if not found_jacques:
        print(f"\n   ❌ 'Jacques Euan' not found in spreadsheet")
        print(f"   💡 Might be in another file or hidden")
    
    wb.close()

# ============================================================================
# SEARCH 2: Day 47 Connection to Reference Number
# ============================================================================
print("\n" + "=" * 80)
print("🔍 SEARCH 2: DAY 47 + REFERENCE NUMBER CONNECTION")
print("=" * 80)

reference = "H1D-D17-D29-D38-D3N_"

print(f"\n📝 Reference number: {reference}")
print(f"   Breakdown:")
print(f"   - H1D")
print(f"   - D17 ← Row 17 in spreadsheet (has URL!)")
print(f"   - D29")
print(f"   - D38 ← Row 38 in spreadsheet (has URL continuation!)")
print(f"   - D3N_")

print(f"\n💡 Connection:")
print(f"   - Journal starts: Day 47")
print(f"   - Reference has: D17, D29, D38")
print(f"   - D17 = Row 17 = https://drive.google.com/file/d/1Oea5K")
print(f"   - D38 = Row 38 = ou736XNKZdDtek4/view?usp=sharing")

print(f"\n🔍 Pattern:")
print(f"   - Reference D17, D38 = Spreadsheet Row 17, 38")
print(f"   - These rows have HEX-ENCODED URLs")
print(f"   - NOT OBVIOUS (hidden in hex!)")
print(f"   - These are the REAL submission links!")

# ============================================================================
# SEARCH 3: Day 47 as Code/Password
# ============================================================================
print("\n" + "=" * 80)
print("🔍 SEARCH 3: DAY 47 AS PASSWORD/CODE")
print("=" * 80)

day47_passwords = [
    "day47",
    "Day47",
    "DAY47",
    "47",
    "dayfourtyseven",
    "DayFourtySeven",
    "dayfourtyseven",
    "JacquesEuan",
    "jacquesEuan",
    "JACQUESEUAN",
    "jacqueseuan",
]

print(f"\n🔑 Trying Day 47 and Jacques Euan as passwords...")

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(day47_passwords, 1):
    print(f"  Trying #{i}: '{password}'...", end=' ')
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"✅✅✅ SUCCESS! ✅✅✅")
            print(f"\n" + "=" * 80)
            print("🎉🎉🎉 PASSWORD FOUND! 🎉🎉🎉")
            print("=" * 80)
            print(f"\n🔑 Password: '{password}'")
            print(f"📖 Source: Day 47 / Jacques Euan analysis")
            success = True
            
            print("\n" + "=" * 80)
            print("📂 EXTRACTED FILES:")
            print("=" * 80)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    size = os.path.getsize(file_path)
                    print(f"  ✓ {rel_path} ({size:,} bytes)")
            break
    except RuntimeError:
        print("❌")
        pass
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"Error: {e}")
        else:
            print("❌")

if not success:
    print(f"\n❌ Day 47 / Jacques Euan passwords didn't work")

# ============================================================================
# SEARCH 4: What's Special About Day 47?
# ============================================================================
print("\n" + "=" * 80)
print("🔍 SEARCH 4: WHAT'S SPECIAL ABOUT DAY 47?")
print("=" * 80)

print("""
📝 Why Day 47?

1. **47 = Key Number**
   - First entry in journal
   - Not Day 1 (why skip 46 days?)
   - Might be code/key

2. **47 Connections:**
   - Transcript #14 (header)
   - Den 13
   - Sector B-12
   - 47 - 14 = 33
   - 47 - 13 = 34
   - 47 - 12 = 35

3. **47 Might Be:**
   - Password/code
   - File ID number
   - Start date (April 7?)
   - Year (1947?)
   - Code from puzzle creator

4. **47 + Jacques Euan:**
   - Jacques = J (10th letter)
   - Euan = E (5th letter)
   - 10 + 5 = 15
   - 47 - 15 = 32
   - 47 + 15 = 62
""")

# ============================================================================
# FINAL SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("🎯 FINAL SUMMARY: NON-OBVIOUS CLUES")
print("=" * 80)

print("""
✅ NON-OBVIOUS CLUES (REAL CLUES):

1. **Row 17 and Row 38 URLs** (D17, D38 in reference)
   → https://drive.google.com/file/d/1Oea5K
   → These match your reference number!
   → Hidden in HEX encoding (not obvious!)
   → THIS IS WHERE TO SUBMIT!

2. **Day 47 START**
   → Why not Day 1?
   → 47 might be code/password
   → Or related to submission

3. **Jacques Euan**
   → Not found in files (yet)
   → Might be password or email
   → Or submission location

4. **"WHERE THE ROAD LEADS"**
   → In Camera Recovery sheet
   → "Road" = Forest Road Incident
   → "Leads" = where to go next

❌ OBVIOUS (DISTRACTIONS):
   - "thedenisopen" (too obvious, repeated 3x)
   - DENWAKESCODE (acrostic, might be red herring)
   - Folder names (Watts J, 1987, etc.)
   - Simple words (watts, bearden, etc.)

🚀 ACTION:
   1. Open: https://drive.google.com/file/d/1Oea5K/view?usp=sharing
   2. This is NON-OBVIOUS (hidden in hex!)
   3. This matches D17 in your reference!
   4. Submit: "thedenisopen" (or "day47" if password needed)
""")

print("\n" + "=" * 80)

