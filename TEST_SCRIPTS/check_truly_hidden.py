#!/usr/bin/env python3
"""
Check for truly hidden rows/columns and read ALL cells including empty ones
"""

import openpyxl
from openpyxl import load_workbook

print("=" * 70)
print("CHECKING FOR TRULY HIDDEN ROWS/COLUMNS")
print("=" * 70)

wb = load_workbook("Northern Forest Disappearances - 2024.xlsx", data_only=True)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    print(f"\n{'='*70}")
    print(f"SHEET: {sheet_name}")
    print(f"{'='*70}")
    
    # Check row/column dimensions
    print(f"\nRow dimensions (checking up to row 100):")
    hidden_rows_found = []
    for row_idx in range(1, 101):
        dim = ws.row_dimensions.get(row_idx)
        if dim and dim.hidden:
            hidden_rows_found.append(row_idx)
            # Read the hidden row anyway
            row_data = []
            for col in range(1, 27):  # A to Z
                cell = ws.cell(row=row_idx, column=col)
                if cell.value:
                    col_letter = openpyxl.utils.get_column_letter(col)
                    row_data.append(f"{col_letter}{row_idx}: {cell.value}")
            if row_data:
                print(f"  Hidden Row {row_idx}: {row_data}")
    
    if not hidden_rows_found:
        print("  No hidden rows found (up to row 100)")
    
    print(f"\nColumn dimensions (checking A-Z):")
    hidden_cols_found = []
    for col_idx in range(1, 27):  # A to Z
        col_letter = openpyxl.utils.get_column_letter(col_idx)
        dim = ws.column_dimensions.get(col_letter)
        if dim and dim.hidden:
            hidden_cols_found.append(col_letter)
            # Read the hidden column anyway
            col_data = []
            for row in range(1, min(101, ws.max_row + 1)):
                cell = ws.cell(row=row, column=col_idx)
                if cell.value:
                    col_data.append(f"{col_letter}{row}: {cell.value}")
            if col_data:
                print(f"  Hidden Column {col_letter}: {col_data[:5]}...")  # First 5
    
    if not hidden_cols_found:
        print("  No hidden columns found (A-Z)")
    
    # Check if max_row/max_column might be wrong
    # Sometimes empty rows/columns at the end aren't counted
    print(f"\nChecking beyond max_row ({ws.max_row}) and max_column ({ws.max_column}):")
    
    # Check rows beyond max_row
    found_beyond = False
    for row_idx in range(ws.max_row + 1, ws.max_row + 11):
        for col in range(1, 27):
            cell = ws.cell(row=row_idx, column=col)
            if cell.value:
                found_beyond = True
                col_letter = openpyxl.utils.get_column_letter(col)
                print(f"  Found data at {col_letter}{row_idx}: {cell.value}")
    
    if not found_beyond:
        print("  No data beyond max_row")
    
    # Check columns beyond max_column
    found_beyond_col = False
    for col_idx in range(ws.max_column + 1, 27):
        col_letter = openpyxl.utils.get_column_letter(col_idx)
        for row in range(1, min(51, ws.max_row + 1)):
            cell = ws.cell(row=row, column=col_idx)
            if cell.value:
                found_beyond_col = True
                print(f"  Found data at {col_letter}{row}: {cell.value}")
    
    if not found_beyond_col:
        print("  No data beyond max_column")

wb.close()

print("\n" + "=" * 70)
print("If no hidden cells found, the password might be:")
print("1. Derived from a combination of visible data")
print("2. In cell comments (we already checked - none found)")
print("3. In the file metadata")
print("4. Needs to be decoded from the pattern H1D1D9D2F3D")
print("=" * 70)




