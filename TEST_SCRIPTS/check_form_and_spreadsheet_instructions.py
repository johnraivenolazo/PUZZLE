#!/usr/bin/env python3
"""
ANALYZE THE FORM CONFIRMATION - Check if there are submission instructions
The confirmation shows: "_Reference No: H1D-D17-D29-D38-D3N_"
The underscore links to the spreadsheet - maybe instructions are there?
"""

import openpyxl
import os
import re

print("=" * 70)
print("ANALYZING FORM CONFIRMATION AND SPREADSHEET FOR INSTRUCTIONS")
print("=" * 70)

# The confirmation shows reference number with underscore
# The underscore links to: https://docs.google.com/spreadsheets/d/1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw/edit

print("\nForm Confirmation shows:")
print("  Reference No: H1D-D17-D29-D38-D3N_")
print("  Underscore (_) links to spreadsheet")

print("\n" + "=" * 70)
print("CHECKING SPREADSHEET FOR SUBMISSION INSTRUCTIONS")
print("=" * 70)

xlsx_path = "Northern Forest Disappearances - 2024.xlsx"
if os.path.exists(xlsx_path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    
    # Check ALL sheets for instructions
    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        print(f"\n{'='*70}")
        print(f"SHEET: {sheet_name}")
        print('='*70)
        
        # Check all cells for instruction-related text
        instruction_keywords = ['submit', 'send', 'email', 'form', 'instruction', 'how', 'where', 'final', 'code']
        
        for row_idx in range(1, min(sheet.max_row + 1, 200)):  # Check first 200 rows
            for col_idx in range(1, sheet.max_column + 1):
                cell_value = sheet.cell(row=row_idx, column=col_idx).value
                if cell_value:
                    cell_str = str(cell_value).lower()
                    # Check if cell contains instruction keywords
                    if any(keyword in cell_str for keyword in instruction_keywords):
                        col_letter = openpyxl.utils.get_column_letter(col_idx)
                        print(f"\n⚠️  Row {row_idx}, Col {col_letter} ({col_idx}):")
                        print(f"  {cell_value}")
                    
                    # Check if cell contains "thedenisopen" or "den is open"
                    if 'thedenisopen' in cell_str or 'den is open' in cell_str or 'denisopen' in cell_str:
                        col_letter = openpyxl.utils.get_column_letter(col_idx)
                        print(f"\n⚠️  Found 'thedenisopen' reference:")
                        print(f"  Row {row_idx}, Col {col_letter}: {cell_value}")
                    
                    # Check for URLs that might be submission forms
                    if 'http' in cell_str and ('form' in cell_str or 'submit' in cell_str):
                        col_letter = openpyxl.utils.get_column_letter(col_idx)
                        print(f"\n⚠️  Found form/submit URL:")
                        print(f"  Row {row_idx}, Col {col_letter}: {cell_value}")
        
        # Check specific cells from reference number
        print(f"\nChecking reference number cells:")
        ref_cells = [
            ('H', 1),  # H1
            ('D', 1),  # D1
            ('D', 17), # D17
            ('D', 29), # D29
            ('D', 38), # D38
            ('D', 3),  # D3
        ]
        
        for col_letter, row_idx in ref_cells:
            col_idx = openpyxl.utils.column_index_from_string(col_letter)
            if row_idx <= sheet.max_row and col_idx <= sheet.max_column:
                cell_value = sheet.cell(row=row_idx, column=col_idx).value
                if cell_value:
                    print(f"  {col_letter}{row_idx}: {cell_value}")
    
    wb.close()

# Check if we need to submit "thedenisopen" to the form
print("\n" + "=" * 70)
print("POSSIBLE SUBMISSION METHODS")
print("=" * 70)

print("""
Based on the form confirmation:

1. **Submit "thedenisopen" to the form**:
   - Maybe edit your response and add "thedenisopen"?
   - Or submit a new response with "thedenisopen"?

2. **Submit via Spreadsheet**:
   - Maybe add "thedenisopen" to a specific cell?
   - Check if there's a "Final Submission" cell

3. **Submit via Email**:
   - Maybe email "thedenisopen" to sir?
   - Check if there's an email address in the spreadsheet

4. **The Underscore Link**:
   - The underscore (_) in the reference number links to the spreadsheet
   - Maybe the instructions are in a specific cell that the underscore points to?
   - Or maybe clicking the underscore reveals instructions?

5. **Check if form has a second submission**:
   - Maybe after getting the reference number, there's a second form to submit?
   - Or maybe the form has a "Submit Final Code" field?
""")

print("=" * 70)

# Check if there's a cell that specifically says "Final Submission" or similar
print("\n" + "=" * 70)
print("SEARCHING FOR 'FINAL SUBMISSION' OR SIMILAR CELLS")
print("=" * 70)

if os.path.exists(xlsx_path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    
    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        for row_idx in range(1, min(sheet.max_row + 1, 200)):
            for col_idx in range(1, sheet.max_column + 1):
                cell_value = sheet.cell(row=row_idx, column=col_idx).value
                if cell_value:
                    cell_str = str(cell_value).lower()
                    if any(word in cell_str for word in ['final', 'submission', 'submit', 'code', 'thedenisopen']):
                        col_letter = openpyxl.utils.get_column_letter(col_idx)
                        print(f"\n⚠️  {sheet_name} - Row {row_idx}, Col {col_letter}:")
                        print(f"  {cell_value}")
    
    wb.close()

print("\n" + "=" * 70)

