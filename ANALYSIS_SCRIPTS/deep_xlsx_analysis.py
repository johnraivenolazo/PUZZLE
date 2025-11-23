#!/usr/bin/env python3
"""
Deep analysis of XLSX file - check comments, notes, and all cells
"""

import openpyxl
from openpyxl import load_workbook

print("=" * 70)
print("DEEP XLSX ANALYSIS - CHECKING COMMENTS AND ALL CELLS")
print("=" * 70)

wb = load_workbook("spreadsheet_hidden_check.xlsx")
ws = wb.active

print(f"Sheet: {ws.title}")
print(f"Max row: {ws.max_row}")
print(f"Max column: {ws.max_column}")

# Check for comments
print("\n" + "=" * 70)
print("CHECKING CELL COMMENTS")
print("=" * 70)

comments_found = False
for row in ws.iter_rows():
    for cell in row:
        if cell.comment:
            comments_found = True
            print(f"  {cell.coordinate}: {cell.comment.text}")

if not comments_found:
    print("  No comments found in cells")

# Read ALL cells to see if there's any data we missed
print("\n" + "=" * 70)
print("READING ALL CELLS (COMPLETE DATA)")
print("=" * 70)

# Check if there are more columns than max_column suggests
all_data = []
for row_idx in range(1, ws.max_row + 1):
    row_data = []
    col_idx = 1
    while True:
        cell = ws.cell(row=row_idx, column=col_idx)
        if cell.value is None and col_idx > ws.max_column:
            break
        row_data.append(cell.value)
        col_idx += 1
        if col_idx > 20:  # Safety limit
            break
    all_data.append(row_data)
    if len(row_data) > ws.max_column:
        print(f"Row {row_idx} has {len(row_data)} columns (more than max_column {ws.max_column})")

# Check Row 1 specifically for any hidden data
print("\nRow 1 (Header) - All columns:")
for col in range(1, 15):  # Check A to N
    cell = ws.cell(row=1, column=col)
    col_letter = openpyxl.utils.get_column_letter(col)
    value = cell.value
    if value:
        print(f"  {col_letter}1: {value}")
    # Also check font color (might be white on white)
    if cell.font and cell.font.color:
        if cell.font.color.rgb:
            print(f"    Font color: {cell.font.color.rgb}")

# Check specific rows mentioned in reference number
print("\n" + "=" * 70)
print("CHECKING KEY ROWS FROM REFERENCE NUMBER")
print("=" * 70)

key_rows = [1, 3, 17, 29, 38]
for row_num in key_rows:
    print(f"\nRow {row_num}:")
    for col in range(1, 15):  # Check A to N
        cell = ws.cell(row=row_num, column=col)
        col_letter = openpyxl.utils.get_column_letter(col)
        if cell.value:
            print(f"  {col_letter}{row_num}: {cell.value}")

# Check for merged cells
print("\n" + "=" * 70)
print("CHECKING MERGED CELLS")
print("=" * 70)
if ws.merged_cells:
    print("Merged cell ranges:")
    for merged_range in ws.merged_cells.ranges:
        print(f"  {merged_range}")
        # Get value from top-left cell
        top_left = ws[merged_range.min_row][merged_range.min_col]
        if top_left.value:
            print(f"    Value: {top_left.value}")
else:
    print("No merged cells found")

# Check row/column dimensions for hidden status
print("\n" + "=" * 70)
print("CHECKING HIDDEN ROWS/COLUMNS")
print("=" * 70)

hidden_rows_list = []
for row_idx in range(1, ws.max_row + 1):
    if ws.row_dimensions[row_idx].hidden:
        hidden_rows_list.append(row_idx)
        print(f"  Row {row_idx} is HIDDEN")

hidden_cols_list = []
for col_idx in range(1, ws.max_column + 1):
    col_letter = openpyxl.utils.get_column_letter(col_idx)
    if ws.column_dimensions[col_letter].hidden:
        hidden_cols_list.append(col_letter)
        print(f"  Column {col_letter} is HIDDEN")

if not hidden_rows_list and not hidden_cols_list:
    print("  No hidden rows or columns detected")

# Even if not marked as hidden, read them anyway
if hidden_rows_list:
    print("\nReading hidden rows:")
    for row_idx in hidden_rows_list:
        print(f"  Row {row_idx}:")
        for col in range(1, ws.max_column + 1):
            cell = ws.cell(row=row_idx, column=col)
            if cell.value:
                col_letter = openpyxl.utils.get_column_letter(col)
                print(f"    {col_letter}{row_idx}: {cell.value}")

wb.close()

print("\n" + "=" * 70)




