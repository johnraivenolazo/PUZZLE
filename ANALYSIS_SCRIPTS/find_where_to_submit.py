#!/usr/bin/env python3
"""
CHECK IF WE NEED TO SUBMIT "thedenisopen" TO THE ORIGINAL FORM
OR FIND A SUBMISSION FORM LINK
"""

import re
import os

print("=" * 70)
print("FINDING SUBMISSION INSTRUCTIONS - WHERE TO SUBMIT 'thedenisopen'")
print("=" * 70)

# Original QR code form
original_form = "https://forms.gle/ACt1p4uKmWL1kAmL7"

print(f"\nOriginal QR Code Form: {original_form}")
print("\n⚠️  POSSIBILITY 1: Submit 'thedenisopen' to the original form!")
print("   Maybe there's a second submission field or a follow-up form?")

# Check if there are any other form links we found
print("\n" + "=" * 70)
print("CHECKING ALL FILES FOR FORM LINKS")
print("=" * 70)

form_links = []

# Check journal
journal_path = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
if os.path.exists(journal_path):
    with open(journal_path, 'r', encoding='utf-8') as f:
        journal = f.read()
    
    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', journal)
    for url in urls:
        if 'form' in url.lower() or 'docs.google.com' in url.lower():
            form_links.append(('Journal', url))

# Check extracted files
extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"
if os.path.exists(extract_path):
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            if file.endswith(('.txt', '.csv')):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', content)
                    for url in urls:
                        if 'form' in url.lower() or 'docs.google.com' in url.lower():
                            form_links.append((file, url))
                except:
                    pass

if form_links:
    print("\n⚠️  Form links found:")
    for source, url in form_links:
        print(f"  {source}: {url}")
else:
    print("\n  No additional form links found")

# Check spreadsheet for form links
print("\n" + "=" * 70)
print("CHECKING SPREADSHEET FOR FORM LINKS")
print("=" * 70)

import openpyxl
xlsx_path = "Northern Forest Disappearances - 2024.xlsx"
if os.path.exists(xlsx_path):
    try:
        wb = openpyxl.load_workbook(xlsx_path, data_only=True)
        
        for sheet_name in wb.sheetnames:
            sheet = wb[sheet_name]
            for row_idx in range(1, min(sheet.max_row + 1, 100)):
                for col_idx in range(1, sheet.max_column + 1):
                    cell_value = sheet.cell(row=row_idx, column=col_idx).value
                    if cell_value:
                        cell_str = str(cell_value)
                        if 'http' in cell_str.lower() and ('form' in cell_str.lower() or 'docs.google.com' in cell_str.lower()):
                            print(f"\n⚠️  Form link found in {sheet_name}, Row {row_idx}, Col {col_idx}:")
                            print(f"  {cell_str}")
                            form_links.append((f"{sheet_name} Row {row_idx}", cell_str))
        
        wb.close()
    except Exception as e:
        print(f"Error: {e}")

# Maybe the instruction is in the original form confirmation?
print("\n" + "=" * 70)
print("POSSIBLE SUBMISSION METHODS")
print("=" * 70)

print("""
Based on the instruction: "malalaman nila na nasolve na pag nakita nila yung instructions kung pano ipapasa"

Possible interpretations:

1. **Submit to Original Form**: 
   - Go back to: https://forms.gle/ACt1p4uKmWL1kAmL7
   - Maybe there's a second field or follow-up question
   - Submit "thedenisopen" as the answer

2. **Submit via Email**:
   - Maybe submit to sir's email with "thedenisopen" as subject/body
   - Check if there's an email address in any file

3. **Submit via Another Form**:
   - There might be a second form link we haven't found
   - Check the original form confirmation page again

4. **Submit via Spreadsheet**:
   - Maybe add "thedenisopen" to a specific cell in the spreadsheet
   - Check if there's a cell for final submission

5. **The Instruction IS "thedenisopen"**:
   - Maybe "thedenisopen" itself tells you HOW to submit
   - "The den is open" = submit through the "den" (maybe Den 13 sheet?)
   - Or submit through the original form that "opened" the den?

LET'S CHECK THE ORIGINAL FORM AGAIN - Maybe there's a second submission field!
""")

print("=" * 70)

# Check if we have the original form HTML saved
print("\n" + "=" * 70)
print("CHECKING IF WE HAVE ORIGINAL FORM CONFIRMATION")
print("=" * 70)

print("""
The user showed us the Campus form HTML earlier, but we need to check:
- The ORIGINAL QR code form confirmation (https://forms.gle/ACt1p4uKmWL1kAmL7)
- Maybe it has instructions on how to submit the final code

ACTION ITEM: Check the original QR code form confirmation page!
It might have instructions saying "Submit the final code here" or similar.
""")

print("=" * 70)




