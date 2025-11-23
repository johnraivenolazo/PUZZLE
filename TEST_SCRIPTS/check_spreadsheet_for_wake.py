#!/usr/bin/env python3
"""
Check spreadsheet for 'wake' and DENWAKESCODE clues
"""

import openpyxl
import os

print("=" * 80)
print("📊 CHECKING SPREADSHEET FOR DENWAKESCODE CLUES")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

if not os.path.exists(xlsx_file):
    print(f"\n❌ Spreadsheet not found: {xlsx_file}")
    print("\nPlease make sure the file exists.")
    exit()

wb = openpyxl.load_workbook(xlsx_file)

print(f"\n📋 Sheets in workbook: {wb.sheetnames}")

# ============================================================================
# CHECK DEN 13 SHEET
# ============================================================================
if "Den 13 Sighting Report" in wb.sheetnames:
    print("\n" + "=" * 80)
    print("🔍 ANALYZING: Den 13 Sighting Report")
    print("=" * 80)
    
    ws = wb["Den 13 Sighting Report"]
    
    # Get all data
    print(f"\n📊 Sheet dimensions: {ws.max_row} rows x {ws.max_column} columns")
    
    # Search for 'wake' or 'code'
    wake_found = []
    code_found = []
    
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
        for cell in row:
            if cell.value:
                cell_str = str(cell.value).lower()
                if 'wake' in cell_str:
                    wake_found.append({
                        'cell': cell.coordinate,
                        'value': cell.value
                    })
                if 'code' in cell_str:
                    code_found.append({
                        'cell': cell.coordinate,
                        'value': cell.value
                    })
    
    if wake_found:
        print(f"\n✅ Found 'wake' in {len(wake_found)} cell(s):")
        for item in wake_found:
            print(f"  📍 {item['cell']}: {item['value']}")
    else:
        print(f"\n❌ No 'wake' found in Den 13 sheet")
    
    if code_found:
        print(f"\n✅ Found 'code' in {len(code_found)} cell(s):")
        for item in code_found:
            print(f"  📍 {item['cell']}: {item['value']}")
    else:
        print(f"\n❌ No 'code' found in Den 13 sheet")
    
    # Print all data for manual inspection
    print(f"\n" + "=" * 80)
    print("📋 ALL DATA IN DEN 13 SHEET:")
    print("=" * 80)
    
    for row_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=min(20, ws.max_row), 
                                                 min_col=1, max_col=ws.max_column), 1):
        row_data = [str(cell.value) if cell.value else "" for cell in row]
        if any(row_data):  # Only print non-empty rows
            print(f"  Row {row_idx:2d}: {' | '.join(row_data)}")

# ============================================================================
# CHECK ALL SHEETS FOR 'WAKE' OR 'CODE'
# ============================================================================
print("\n" + "=" * 80)
print("🔍 SEARCHING ALL SHEETS FOR 'WAKE' OR 'CODE'")
print("=" * 80)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    
    wake_count = 0
    code_count = 0
    
    for row in ws.iter_rows():
        for cell in row:
            if cell.value:
                cell_str = str(cell.value).lower()
                if 'wake' in cell_str:
                    wake_count += 1
                if 'code' in cell_str:
                    code_count += 1
    
    if wake_count > 0 or code_count > 0:
        print(f"\n  📄 {sheet_name}:")
        if wake_count > 0:
            print(f"    ✓ 'wake' found {wake_count} time(s)")
        if code_count > 0:
            print(f"    ✓ 'code' found {code_count} time(s)")

# ============================================================================
# CHECK FOR HIDDEN PATTERNS
# ============================================================================
print("\n" + "=" * 80)
print("🔍 CHECKING FOR HIDDEN PATTERNS")
print("=" * 80)

# Check if there are any cells with formulas
print("\n📐 Checking for formulas...")
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    formula_cells = []
    
    for row in ws.iter_rows():
        for cell in row:
            if cell.data_type == 'f':  # Formula
                formula_cells.append({
                    'cell': cell.coordinate,
                    'formula': cell.value
                })
    
    if formula_cells:
        print(f"\n  📄 {sheet_name}:")
        for item in formula_cells:
            print(f"    📍 {item['cell']}: {item['formula']}")

# ============================================================================
# GENERATE PASSWORD FROM SPREADSHEET DATA
# ============================================================================
print("\n" + "=" * 80)
print("🔑 POSSIBLE PASSWORDS FROM SPREADSHEET")
print("=" * 80)

possible_passwords = []

# Check Den 13 sheet for specific data
if "Den 13 Sighting Report" in wb.sheetnames:
    ws = wb["Den 13 Sighting Report"]
    
    # Get first few cells that might contain password hints
    for row in ws.iter_rows(min_row=1, max_row=10, min_col=1, max_col=10):
        for cell in row:
            if cell.value and isinstance(cell.value, str):
                # Remove spaces and special chars
                clean_value = ''.join(c for c in str(cell.value) if c.isalnum())
                if 5 <= len(clean_value) <= 20:  # Reasonable password length
                    possible_passwords.append(clean_value)

if possible_passwords:
    print(f"\nFound {len(possible_passwords)} potential passwords from spreadsheet:")
    for i, pwd in enumerate(possible_passwords[:10], 1):  # Show first 10
        print(f"  {i:2d}. {pwd}")
else:
    print("\n❌ No obvious password candidates found in spreadsheet")

print("\n" + "=" * 80)
print("💡 CONCLUSION")
print("=" * 80)
print("""
If no 'wake' or 'code' found in spreadsheet, then:

1. ✅ DENWAKESCODE is a META-CLUE (tells us the password exists)
2. ✅ Password is in Google Drive folder description
3. ✅ Password is in another file in the folder
4. ✅ Ask your professor for the password

The riddle confirms we're on the right track, but the actual
password must be obtained from the Google Drive folder.
""")

print("\n" + "=" * 80)




