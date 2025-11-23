#!/usr/bin/env python3
"""
Check if Cell H1 in spreadsheet contains instructions
The reference number is H1D-D17-D29-D38-D3N_
Maybe H1 contains the submission instructions?
"""

import openpyxl
import os

print("=" * 70)
print("CHECKING CELL H1 FOR SUBMISSION INSTRUCTIONS")
print("=" * 70)

xlsx_path = "Northern Forest Disappearances - 2024.xlsx"
if os.path.exists(xlsx_path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    
    # Check H1 in all sheets
    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        print(f"\nSheet: {sheet_name}")
        
        # Check H1 (Column H = 8, Row 1)
        h1_cell = sheet.cell(row=1, column=8)
        if h1_cell.value:
            print(f"  ⚠️  H1 has value: {h1_cell.value}")
        else:
            print(f"  H1 is empty")
        
        # Also check if Column H has any data
        print(f"\n  Checking Column H for any data:")
        found_h_data = False
        for row_idx in range(1, min(sheet.max_row + 1, 50)):
            h_cell = sheet.cell(row=row_idx, column=8)
            if h_cell.value:
                print(f"    Row {row_idx}: {h_cell.value}")
                found_h_data = True
        if not found_h_data:
            print(f"    No data in Column H (up to row 50)")
    
    wb.close()

print("\n" + "=" * 70)
print("ANALYSIS")
print("=" * 70)

print("""
The reference number is: H1D-D17-D29-D38-D3N_

This could mean:
- H1 = Column H, Row 1
- D = Column D
- 17, 29, 38, 3 = Row numbers
- N = Column N (Row 3?)

Maybe H1 contains instructions on how to submit "thedenisopen"?
Or maybe the instruction is to submit "thedenisopen" to Cell H1?

Let's check if H1 has any value or instructions!
""")

print("=" * 70)




