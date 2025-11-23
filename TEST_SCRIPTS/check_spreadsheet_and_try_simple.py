#!/usr/bin/env python3
"""
Check spreadsheet for Watts J, 1987, or Bear Den references
Also try simpler password combinations
"""

import openpyxl
import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

print("=" * 70)
print("CHECKING SPREADSHEET FOR CLUES")
print("=" * 70)

# Check spreadsheet
xlsx_path = "Northern Forest Disappearances - 2024.xlsx"
if os.path.exists(xlsx_path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    
    print("\nSearching all sheets for 'Watts', '1987', '09-13', 'Bear Den'...")
    
    found_clues = []
    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        for row_idx in range(1, min(sheet.max_row + 1, 100)):
            for col_idx in range(1, sheet.max_column + 1):
                cell_value = sheet.cell(row=row_idx, column=col_idx).value
                if cell_value:
                    cell_str = str(cell_value).lower()
                    if any(keyword in cell_str for keyword in ['watts', '1987', '09-13', 'bear den', 'bearden']):
                        col_letter = openpyxl.utils.get_column_letter(col_idx)
                        found_clues.append((sheet_name, row_idx, col_letter, str(cell_value)))
    
    if found_clues:
        print("\n⚠️  CLUES FOUND:")
        for sheet, row, col, value in found_clues:
            print(f"  Sheet: {sheet}, Row: {row}, Col: {col}")
            print(f"  Value: {value}")
            print()
    else:
        print("\nNo direct references found in spreadsheet")

# Try simpler passwords
print("\n" + "=" * 70)
print("TRYING SIMPLER PASSWORDS")
print("=" * 70)

simple_passwords = [
    # Very simple
    "watts",
    "Watts",
    "WATTS",
    "wattsj",
    "WattsJ",
    "WATTSJ",
    "jwatts",
    "JWatts",
    
    # With date (simple)
    "watts1987",
    "watts87",
    "1987watts",
    "87watts",
    
    # Bear Den simple
    "bearden",
    "Bearden",
    "BEARDEN",
    "beardenden",
    "BearDen",
    
    # Date only (various formats)
    "09131987",
    "9131987",
    "19870913",
    "1987913",
    "091387",
    "91387",
    "1987",
    "87",
    
    # Report
    "report",
    "Report",
    "REPORT",
    "finalreport",
    "FinalReport",
    
    # Combinations
    "report1987",
    "1987report",
    "wattsreport",
    "reportwatts",
    
    # Den 13
    "den13",
    "Den13",
    "DEN13",
    "den131987",
    
    # The filename itself variations
    "F89E9HWEFLKJ32",
    "f89e9hweflkj32",
]

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for password in simple_passwords:
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"\n✅✅✅ SUCCESS! Password found: '{password}' ✅✅✅")
            success = True
            
            print("\n" + "=" * 70)
            print("EXTRACTED FILES:")
            print("=" * 70)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    print(f"  - {rel_path}")
            break
    except RuntimeError:
        pass  # Wrong password
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"  Error with '{password}': {e}")

if not success:
    print("\n" + "=" * 70)
    print("PASSWORD STILL NOT FOUND")
    print("=" * 70)
    print("""
The ZIP file contains: F89E9HWEFLKJ32.pdf

Please check:
1. Google Drive folder description/comments - might have password hint
2. Check if there are other files in the Drive folder
3. The password might be in the PDF filename itself
4. Check if your professor gave you a password separately
5. Try checking the folder name or any text in the Drive interface

Common simple passwords to try manually:
- watts
- wattsj
- 1987
- bearden
- report
- den13
""")

print("\n" + "=" * 70)




