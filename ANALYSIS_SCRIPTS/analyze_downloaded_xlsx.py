#!/usr/bin/env python3
"""
Deep analysis of the downloaded XLSX file - check ALL cells including hidden ones
"""

import openpyxl
from openpyxl import load_workbook

print("=" * 70)
print("DEEP ANALYSIS OF DOWNLOADED XLSX FILE")
print("=" * 70)

wb = load_workbook("Northern Forest Disappearances - 2024.xlsx", data_only=True)

# Check all sheets
print(f"Number of sheets: {len(wb.sheetnames)}")
print(f"Sheet names: {wb.sheetnames}\n")

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    print("=" * 70)
    print(f"SHEET: {sheet_name}")
    print("=" * 70)
    
    print(f"Max row: {ws.max_row}")
    print(f"Max column: {ws.max_column}")
    
    # Check for hidden rows/columns
    hidden_rows = []
    hidden_cols = []
    
    for row_idx in range(1, ws.max_row + 1):
        if ws.row_dimensions[row_idx].hidden:
            hidden_rows.append(row_idx)
    
    for col_idx in range(1, ws.max_column + 1):
        col_letter = openpyxl.utils.get_column_letter(col_idx)
        if ws.column_dimensions[col_letter].hidden:
            hidden_cols.append(col_letter)
    
    if hidden_rows:
        print(f"\n⚠ Hidden rows: {hidden_rows}")
    if hidden_cols:
        print(f"⚠ Hidden columns: {hidden_cols}")
    
    # Read ALL cells up to column Z (26) to catch any hidden columns
    print("\n" + "=" * 70)
    print("READING ALL CELLS (INCLUDING POTENTIALLY HIDDEN ONES)")
    print("=" * 70)
    
    # Check Row 1 (Header) - especially Column H
    print("\nRow 1 (Header) - All columns A-Z:")
    for col in range(1, 27):  # A to Z
        cell = ws.cell(row=1, column=col)
        col_letter = openpyxl.utils.get_column_letter(col)
        value = cell.value
        if value:
            print(f"  {col_letter}1: {value}")
        # Also check if cell has comment
        if cell.comment:
            print(f"    COMMENT: {cell.comment.text}")
    
    # Check specific cells mentioned in pattern H1D1D9D2F3D
    print("\n" + "=" * 70)
    print("CHECKING PATTERN H1D1D9D2F3D CELLS")
    print("=" * 70)
    
    pattern_cells = [
        ("H1", 8, 1),   # Column H, Row 1
        ("D1", 4, 1),   # Column D, Row 1
        ("D9", 4, 9),   # Column D, Row 9
        ("D2", 4, 2),   # Column D, Row 2
        ("F3", 6, 3),   # Column F, Row 3
        ("D3", 4, 3),   # Column D, Row 3
    ]
    
    for name, col, row in pattern_cells:
        cell = ws.cell(row=row, column=col)
        col_letter = openpyxl.utils.get_column_letter(col)
        value = cell.value
        if value:
            print(f"  {name} ({col_letter}{row}): {value}")
        if cell.comment:
            print(f"    COMMENT: {cell.comment.text}")
    
    # Check ALL columns beyond E in ALL rows (up to row 50)
    print("\n" + "=" * 70)
    print("CHECKING COLUMNS F-Z IN ALL ROWS (up to row 50)")
    print("=" * 70)
    
    found_data = False
    for row_idx in range(1, min(51, ws.max_row + 1)):
        row_has_data = False
        row_data = []
        for col in range(6, 27):  # F to Z
            cell = ws.cell(row=row_idx, column=col)
            if cell.value:
                col_letter = openpyxl.utils.get_column_letter(col)
                row_data.append(f"{col_letter}{row_idx}: {cell.value}")
                row_has_data = True
        
        if row_has_data:
            found_data = True
            print(f"\nRow {row_idx} has data beyond Column E:")
            for item in row_data:
                print(f"  {item}")
    
    if not found_data:
        print("  No data found in columns F-Z")
    
    # Check for merged cells
    print("\n" + "=" * 70)
    print("CHECKING MERGED CELLS")
    print("=" * 70)
    if ws.merged_cells:
        for merged_range in ws.merged_cells.ranges:
            print(f"  Merged: {merged_range}")
            top_left = ws[merged_range.min_row][merged_range.min_col]
            if top_left.value:
                print(f"    Value: {top_left.value}")
    else:
        print("  No merged cells")
    
    # Check ALL comments in the sheet
    print("\n" + "=" * 70)
    print("CHECKING ALL CELL COMMENTS")
    print("=" * 70)
    
    comments_found = False
    for row in ws.iter_rows():
        for cell in row:
            if cell.comment:
                comments_found = True
                print(f"  {cell.coordinate}: {cell.comment.text}")
    
    if not comments_found:
        print("  No comments found")

wb.close()

print("\n" + "=" * 70)
print("ANALYSIS COMPLETE")
print("=" * 70)




