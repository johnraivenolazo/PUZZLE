#!/usr/bin/env python3
"""
Comprehensive search for F89E9HWEFLKJ32.zip password
Check all possible sources systematically
"""

import zipfile
import os
import openpyxl
import re

zip_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32.zip"

def try_password(password, zip_file):
    """Try to extract ZIP with password"""
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("DOWNLOADED_FILES/F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
            print(f"\n{'='*70}")
            print(f"*** SUCCESS! PASSWORD FOUND: {password} ***")
            print(f"{'='*70}\n")
            return True
    except:
        return False

print("=" * 70)
print("COMPREHENSIVE F89E9HWEFLKJ32.zip PASSWORD SEARCH")
print("=" * 70)

# Source 1: Folder name - "Watts J - Final Report for Bear Den 09-13-1987"
print("\n1. CHECKING FOLDER NAME CLUES:")
print("-" * 70)
folder_clues = [
    "Watts J - Final Report for Bear Den 09-13-1987",
    "WattsJFinalReportforBearDen09-13-1987",
    "WattsJFinalReportforBearDen09131987",
    "WattsJ",
    "FinalReport",
    "BearDen",
    "09-13-1987",
    "09131987",
    "1987",
    "Watts",
    "Bearden",
    "report",
    "final",
    "bear",
    "den",
    "09",
    "13"
]
for pwd in folder_clues:
    print(f"  Trying: '{pwd}'")
    if try_password(pwd, zip_file):
        exit(0)

# Source 2: Spreadsheet - check ALL cells in ALL sheets
print("\n2. CHECKING SPREADSHEET (ALL SHEETS, ALL CELLS):")
print("-" * 70)
spreadsheet = "DOWNLOADED_FILES/Northern Forest Disappearances - 2024.xlsx"
if os.path.exists(spreadsheet):
    try:
        wb = openpyxl.load_workbook(spreadsheet, data_only=True)
        print(f"  Found {len(wb.sheetnames)} sheets")
        
        all_cell_values = []
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            print(f"    Sheet: {sheet_name} - Checking {ws.max_row} rows x {ws.max_column} cols...")
            
            # Check ALL cells
            for row in range(1, min(ws.max_row + 1, 200)):  # Limit to 200 rows
                for col in range(1, min(ws.max_column + 1, 30)):  # Limit to column AD
                    cell = ws.cell(row=row, column=col)
                    if cell.value:
                        val = str(cell.value).strip()
                        # Only collect potential passwords (3-50 chars)
                        if 3 <= len(val) <= 50 and any(c.isalnum() for c in val):
                            all_cell_values.append(val)
                    
                    # Check comments
                    if cell.comment:
                        comment = cell.comment.text.strip()
                        if 3 <= len(comment) <= 50:
                            all_cell_values.append(comment)
        
        # Try unique cell values
        unique_values = list(set(all_cell_values))
        print(f"  Found {len(unique_values)} unique potential passwords")
        for i, pwd in enumerate(unique_values[:200]):  # Limit to first 200
            if i % 50 == 0:
                print(f"    Progress: {i}/{len(unique_values)}")
            if try_password(pwd, zip_file):
                wb.close()
                exit(0)
        
        wb.close()
    except Exception as e:
        print(f"  Error reading spreadsheet: {e}")

# Source 3: Journal Day 88 - "Den is not a place"
print("\n3. CHECKING DAY 88 CLUES:")
print("-" * 70)
day88_clues = [
    "Den is not a place",
    "Denisnotaplace",
    "Den is not",
    "not a place",
    "Denisnot",
    "notaplace",
    "Den 13",
    "Den13",
    "Bearden",
    "bearden",
    "process",
    "folding inward",
    "foldinginward"
]
for pwd in day88_clues:
    print(f"  Trying: '{pwd}'")
    if try_password(pwd, zip_file):
        exit(0)

# Source 4: Try simple combinations we might have missed
print("\n4. TRYING SIMPLE COMBINATIONS:")
print("-" * 70)
simple_combos = [
    "open",
    "OPEN",
    "den",
    "DEN",
    "den13",
    "DEN13",
    "bearden1987",
    "watts1987",
    "report1987",
    "final1987",
    "bear1987",
    "den1987",
    "09-13-1987",
    "09131987",
    "september1987",
    "sep1987",
    "wattsj",
    "WattsJ",
    "WATTSJ"
]
for pwd in simple_combos:
    print(f"  Trying: '{pwd}'")
    if try_password(pwd, zip_file):
        exit(0)

# Source 5: Filename variations we might have missed
print("\n5. FILENAME VARIATIONS:")
print("-" * 70)
filename = "F89E9HWEFLKJ32"
filename_variations = [
    filename.replace("9", ""),
    filename.replace("F", ""),
    filename.replace("9", "9_"),
    "F89_E9_HWEFLKJ32",
    filename[:5],  # F89E9
    filename[5:],  # HWEFLKJ32
    filename[4:10],  # 9HWEFL
]
for pwd in filename_variations:
    print(f"  Trying: '{pwd}'")
    if try_password(pwd, zip_file):
        exit(0)

print("\n" + "=" * 70)
print("NO PASSWORD FOUND IN COMPREHENSIVE SEARCH")
print("=" * 70)
print("\nThe password might be:")
print("  1. In a hidden spreadsheet cell beyond row 200/column 30")
print("  2. In the Google Drive folder description (need to check manually)")
print("  3. Given separately by the professor")
print("  4. Very simple word we haven't tried yet")


