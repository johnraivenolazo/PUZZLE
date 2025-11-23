#!/usr/bin/env python3
"""
Check ALL cells in spreadsheet including beyond visible range (Column H+, Row 100+)
Looking for F89E9HWEFLKJ32.zip password
"""

import openpyxl
import os
import zipfile

zip_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32.zip"
spreadsheet = "DOWNLOADED_FILES/Northern Forest Disappearances - 2024.xlsx"

def try_password(password, zip_file):
    """Try to extract ZIP with password"""
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("DOWNLOADED_FILES/F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
            print(f"\n{'='*70}")
            print(f"✓✓✓ SUCCESS! PASSWORD FOUND: {password}")
            print(f"{'='*70}\n")
            return True
    except:
        return False

print("=" * 70)
print("CHECKING ALL SPREADSHEET CELLS (BEYOND VISIBLE RANGE)")
print("=" * 70)

if not os.path.exists(spreadsheet):
    print(f"[X] Spreadsheet not found: {spreadsheet}")
    exit(1)

try:
    wb = openpyxl.load_workbook(spreadsheet, data_only=True)
    
    print(f"\nFound {len(wb.sheetnames)} sheets:")
    for sheet_name in wb.sheetnames:
        print(f"  - {sheet_name}")
    
    print("\n" + "=" * 70)
    
    # Check ALL sheets
    for sheet_name in wb.sheetnames:
        print(f"\n[*] Analyzing sheet: '{sheet_name}'")
        print("-" * 70)
        
        ws = wb[sheet_name]
        print(f"Max row: {ws.max_row}")
        print(f"Max column: {ws.max_column}")
        
        # Check for hidden rows/columns
        hidden_rows = [r for r in range(1, ws.max_row + 1) if ws.row_dimensions[r].hidden]
        hidden_cols = [openpyxl.utils.get_column_letter(c) for c in range(1, ws.max_column + 1) 
                      if ws.column_dimensions[openpyxl.utils.get_column_letter(c)].hidden]
        
        if hidden_rows:
            print(f"[!] Hidden rows: {hidden_rows[:10]}{'...' if len(hidden_rows) > 10 else ''}")
        if hidden_cols:
            print(f"[!] Hidden columns: {hidden_cols}")
        
        # Check ALL cells for potential passwords
        potential_passwords = []
        
        # Check rows beyond 100
        print(f"\nChecking rows beyond 100 (up to {ws.max_row})...")
        for row in range(100, min(ws.max_row + 1, 1000)):  # Limit to 1000 for performance
            for col in range(1, min(ws.max_column + 1, 50)):  # Limit to column AX
                cell = ws.cell(row=row, column=col)
                if cell.value:
                    cell_value = str(cell.value).strip()
                    # Check if it looks like a password (5-50 chars, alphanumeric)
                    if 5 <= len(cell_value) <= 50 and any(c.isalnum() for c in cell_value):
                        col_letter = openpyxl.utils.get_column_letter(col)
                        potential_passwords.append((f"{col_letter}{row}", cell_value))
        
        # Check columns beyond H (column 8)
        print(f"\nChecking columns beyond H (up to column {openpyxl.utils.get_column_letter(min(ws.max_column, 50))})...")
        for col in range(9, min(ws.max_column + 1, 50)):
            for row in range(1, min(ws.max_row + 1, 1000)):
                cell = ws.cell(row=row, column=col)
                if cell.value:
                    cell_value = str(cell.value).strip()
                    if 5 <= len(cell_value) <= 50 and any(c.isalnum() for c in cell_value):
                        col_letter = openpyxl.utils.get_column_letter(col)
                        potential_passwords.append((f"{col_letter}{row}", cell_value))
        
        # Try all potential passwords
        if potential_passwords:
            print(f"\nFound {len(potential_passwords)} potential passwords. Trying them...")
            for cell_ref, password in potential_passwords[:100]:  # Limit to first 100
                print(f"  Trying {cell_ref}: '{password[:20]}...'")
                if try_password(password, zip_file):
                    print(f"  ✓ Password found in cell {cell_ref}!")
                    wb.close()
                    exit(0)
        
        # Also check cell comments
        print(f"\nChecking cell comments...")
        for row in range(1, min(ws.max_row + 1, 200)):
            for col in range(1, min(ws.max_column + 1, 20)):
                cell = ws.cell(row=row, column=col)
                if cell.comment:
                    comment_text = cell.comment.text.strip()
                    if 5 <= len(comment_text) <= 50:
                        print(f"  Found comment in {openpyxl.utils.get_column_letter(col)}{row}: '{comment_text[:30]}...'")
                        if try_password(comment_text, zip_file):
                            wb.close()
                            exit(0)
    
    wb.close()
    
except Exception as e:
    print(f"[X] Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 70)
print("NO PASSWORD FOUND IN SPREADSHEET")
print("=" * 70)

