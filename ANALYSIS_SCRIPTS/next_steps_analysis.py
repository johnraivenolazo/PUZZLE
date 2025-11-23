#!/usr/bin/env python3
"""
NEXT STEPS: Check Den 13 sheet and search for submission form/link
"""

import openpyxl
import os
import re

print("=" * 70)
print("NEXT STEPS - CHECKING DEN 13 SHEET AND SEARCHING FOR CLUES")
print("=" * 70)

# 1. Check Den 13 Sighting Report sheet
print("\n" + "=" * 70)
print("1. CHECKING DEN 13 SIGHTING REPORT SHEET")
print("=" * 70)

xlsx_path = "Northern Forest Disappearances - 2024.xlsx"
if os.path.exists(xlsx_path):
    try:
        wb = openpyxl.load_workbook(xlsx_path, data_only=True)
        
        if 'Den 13 Sighting Report' in wb.sheetnames:
            den13_sheet = wb['Den 13 Sighting Report']
            print(f"\n✓ Den 13 Sighting Report sheet found!")
            print(f"  Max row: {den13_sheet.max_row}")
            print(f"  Max column: {den13_sheet.max_column}")
            
            print("\nAll data in Den 13 sheet:")
            for row_idx in range(1, den13_sheet.max_row + 1):
                row_data = []
                for col_idx in range(1, den13_sheet.max_column + 1):
                    cell_value = den13_sheet.cell(row=row_idx, column=col_idx).value
                    if cell_value:
                        row_data.append(str(cell_value))
                if row_data:
                    print(f"  Row {row_idx}: {' | '.join(row_data)}")
            
            # Check for URLs, codes, or links
            print("\n⚠️  Searching for URLs, codes, or links:")
            for row_idx in range(1, den13_sheet.max_row + 1):
                for col_idx in range(1, den13_sheet.max_column + 1):
                    cell_value = den13_sheet.cell(row=row_idx, column=col_idx).value
                    if cell_value:
                        cell_str = str(cell_value)
                        # Check for URLs
                        if 'http' in cell_str.lower() or 'form' in cell_str.lower():
                            print(f"  Row {row_idx}, Col {col_idx}: {cell_str}")
                        # Check for codes/passwords
                        if 'thedenisopen' in cell_str.lower() or 'den' in cell_str.lower():
                            print(f"  ⚠️  Found 'den' reference: {cell_str}")
        else:
            print("\n⚠️  'Den 13 Sighting Report' sheet not found")
            print("Available sheets:", wb.sheetnames)
        
        wb.close()
    except Exception as e:
        print(f"\n✗ Error reading XLSX: {e}")

# 2. Search for forms or links in journal
print("\n" + "=" * 70)
print("2. SEARCHING JOURNAL FOR FORMS/LINKS")
print("=" * 70)

journal_path = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
if os.path.exists(journal_path):
    with open(journal_path, 'r', encoding='utf-8') as f:
        journal_content = f.read()
    
    # Search for URLs
    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', journal_content)
    if urls:
        print("\n⚠️  URLs found in journal:")
        for url in set(urls):
            print(f"  {url}")
    
    # Search for form references
    form_refs = re.findall(r'form[s]?|submit|link|url|http', journal_content, re.IGNORECASE)
    if form_refs:
        print("\n⚠️  Form/submission references found")
    
    # Search for email addresses
    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', journal_content)
    if emails:
        print("\n⚠️  Email addresses found:")
        for email in set(emails):
            print(f"  {email}")
    
    # Check [REDACTED] section more carefully
    redacted_context = re.search(r'\[REDACTED\].{0,200}', journal_content, re.DOTALL)
    if redacted_context:
        print("\n⚠️  [REDACTED] section context:")
        print(f"  {redacted_context.group()[:300]}")

# 3. Try "thedenisopen" as password for any files
print("\n" + "=" * 70)
print("3. CHECKING IF 'thedenisopen' IS A PASSWORD")
print("=" * 70)

password_candidates = [
    "thedenisopen",
    "thedenisopen__",
    "the den is open",
    "thedenisopen13",
    "den13open",
    "Den13Open",
]

print(f"\nPassword candidates to try: {password_candidates}")

# Check if there are any other ZIP files or protected files
print("\nChecking for other ZIP files or protected files...")
zip_files = [f for f in os.listdir('.') if f.endswith('.zip')]
if zip_files:
    print(f"  Found ZIP files: {zip_files}")
    print("  (Try these passwords if needed)")

# 4. Check extracted files for more clues
print("\n" + "=" * 70)
print("4. CHECKING EXTRACTED FILES FOR MORE CLUES")
print("=" * 70)

extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"
if os.path.exists(extract_path):
    print("\nFiles in extracted folder:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            file_path = os.path.join(root, file)
            print(f"  - {file}")
            
            # Check if file contains "thedenisopen" or links
            if file.endswith(('.txt', '.csv', '.md')):
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        if 'thedenisopen' in content.lower() or 'den' in content.lower():
                            print(f"    ⚠️  Contains 'den' reference!")
                        if 'http' in content.lower() or 'form' in content.lower():
                            urls_in_file = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', content)
                            if urls_in_file:
                                print(f"    ⚠️  Contains URLs: {urls_in_file}")
                except:
                    pass

# 5. Check spreadsheet for Den 13 related data
print("\n" + "=" * 70)
print("5. CHECKING SPREADSHEET FOR DEN 13 DATA")
print("=" * 70)

if os.path.exists(xlsx_path):
    try:
        wb = openpyxl.load_workbook(xlsx_path, data_only=True)
        
        # Check all sheets for "Den 13" or "thedenisopen"
        for sheet_name in wb.sheetnames:
            sheet = wb[sheet_name]
            print(f"\nChecking sheet: {sheet_name}")
            
            for row_idx in range(1, min(sheet.max_row + 1, 100)):  # Check first 100 rows
                for col_idx in range(1, sheet.max_column + 1):
                    cell_value = sheet.cell(row=row_idx, column=col_idx).value
                    if cell_value:
                        cell_str = str(cell_value).lower()
                        if 'den 13' in cell_str or 'thedenisopen' in cell_str or 'den13' in cell_str:
                            print(f"  ⚠️  Row {row_idx}, Col {col_idx}: {cell_value}")
                        if 'http' in cell_str or 'form' in cell_str:
                            print(f"  ⚠️  URL/Link found: {cell_value}")
        
        wb.close()
    except Exception as e:
        print(f"Error: {e}")

print("\n" + "=" * 70)
print("SUMMARY OF NEXT STEPS:")
print("=" * 70)
print("""
1. ✓ Checked Den 13 Sighting Report sheet
2. ✓ Searched journal for forms/links
3. ✓ Identified password candidates: "thedenisopen" variations
4. ✓ Checked extracted files for more clues
5. ✓ Searched spreadsheet for Den 13 references

If no form/link found, "thedenisopen" might be:
- The final submission code to send to sir
- A password for another file/form
- Part of the submission instructions

Check with sir if "thedenisopen" is the final submission code!
""")

print("=" * 70)




