#!/usr/bin/env python3
"""
Search ALL files for specific password hints related to:
- Watts J
- 1987
- Bear Den
- Final Report
- Codes, dates, patterns
"""

import os
import re

print("=" * 70)
print("SEARCHING ALL FILES FOR PASSWORD HINTS")
print("=" * 70)

# Files to search
files_to_search = [
    "BRN_OBS47_Journal_Kessler_EXTRACTED.txt",
    "Northern Forest Disappearances - 2024.xlsx",
    "incident_notes.txt",
    "footage_index.csv",
]

# Keywords to search for
keywords = [
    r'watts',
    r'1987',
    r'09-13',
    r'0913',
    r'bear den',
    r'bearden',
    r'final report',
    r'password',
    r'pass',
    r'code',
    r'hint',
    r'clue',
    r'zip',
    r'F89E9HWEFLKJ32',
    r'[A-Z]{2,}\d+',  # Codes like AB123
    r'\d{4}',  # Years
    r'\d{1,2}-\d{1,2}-\d{4}',  # Dates
]

print("\n" + "=" * 70)
print("SEARCHING JOURNAL FILE")
print("=" * 70)

journal_path = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
if os.path.exists(journal_path):
    with open(journal_path, 'r', encoding='utf-8') as f:
        journal = f.read()
    
    print(f"\nJournal length: {len(journal)} characters")
    
    # Search for specific patterns
    print("\n⚠️  SEARCHING FOR SPECIFIC PATTERNS:")
    
    # Look for dates
    dates = re.findall(r'\d{1,2}[-/]\d{1,2}[-/]\d{2,4}', journal)
    if dates:
        print(f"\n  Dates found: {set(dates)}")
    
    # Look for years
    years = re.findall(r'\b(19|20)\d{2}\b', journal)
    if years:
        print(f"  Years found: {set(years)}")
    
    # Look for codes (letters + numbers)
    codes = re.findall(r'\b[A-Z]{2,}\d+\b', journal, re.IGNORECASE)
    if codes:
        print(f"  Codes found: {set(codes[:20])}")  # First 20
    
    # Look for "Watts" mentions
    watts_mentions = re.findall(r'.{0,100}watts.{0,100}', journal, re.IGNORECASE)
    if watts_mentions:
        print(f"\n  'Watts' mentioned {len(watts_mentions)} times:")
        for mention in watts_mentions[:3]:
            cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', mention)
            cleaned = ' '.join(cleaned.split())
            print(f"    {cleaned[:150]}...")
    
    # Look for "1987" mentions
    year_mentions = re.findall(r'.{0,100}1987.{0,100}', journal, re.IGNORECASE)
    if year_mentions:
        print(f"\n  '1987' mentioned {len(year_mentions)} times:")
        for mention in year_mentions[:3]:
            cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', mention)
            cleaned = ' '.join(cleaned.split())
            print(f"    {cleaned[:150]}...")
    
    # Look for "Bear Den" or "Bearden"
    bearden_mentions = re.findall(r'.{0,100}(bear\s*den|bearden).{0,100}', journal, re.IGNORECASE)
    if bearden_mentions:
        print(f"\n  'Bear Den/Bearden' mentioned {len(bearden_mentions)} times:")
        for mention in bearden_mentions[:3]:
            cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', mention)
            cleaned = ' '.join(cleaned.split())
            print(f"    {cleaned[:150]}...")
    
    # Look for "Final Report"
    report_mentions = re.findall(r'.{0,100}(final\s*report|report).{0,100}', journal, re.IGNORECASE)
    if report_mentions:
        print(f"\n  'Final Report/Report' mentioned {len(report_mentions)} times:")
        for mention in report_mentions[:3]:
            cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', mention)
            cleaned = ' '.join(cleaned.split())
            print(f"    {cleaned[:150]}...")
    
    # Look for [REDACTED] section context
    redacted_context = re.search(r'(.{0,200})\[REDACTED\](.{0,200})', journal, re.DOTALL | re.IGNORECASE)
    if redacted_context:
        print(f"\n  [REDACTED] context:")
        before = redacted_context.group(1)
        after = redacted_context.group(2)
        print(f"    Before: {before[-100:]}")
        print(f"    After: {after[:100]}")
        
        # Extract words around REDACTED
        words_before = re.findall(r'\b\w+\b', before[-50:])
        words_after = re.findall(r'\b\w+\b', after[:50])
        print(f"    Last 5 words before: {words_before[-5:]}")
        print(f"    First 5 words after: {words_after[:5]}")

# Check spreadsheet
print("\n" + "=" * 70)
print("SEARCHING SPREADSHEET")
print("=" * 70)

try:
    import openpyxl
    xlsx_path = "Northern Forest Disappearances - 2024.xlsx"
    if os.path.exists(xlsx_path):
        wb = openpyxl.load_workbook(xlsx_path, data_only=True)
        
        print("\nSearching all sheets for 'Watts', '1987', 'Bear Den'...")
        
        found_clues = []
        for sheet_name in wb.sheetnames:
            sheet = wb[sheet_name]
            for row_idx in range(1, min(sheet.max_row + 1, 100)):
                for col_idx in range(1, sheet.max_column + 1):
                    cell_value = sheet.cell(row=row_idx, column=col_idx).value
                    if cell_value:
                        cell_str = str(cell_value).lower()
                        if any(keyword in cell_str for keyword in ['watts', '1987', '09-13', 'bear den', 'bearden', 'final report']):
                            col_letter = openpyxl.utils.get_column_letter(col_idx)
                            found_clues.append((sheet_name, row_idx, col_letter, str(cell_value)))
        
        if found_clues:
            print("\n⚠️  CLUES FOUND IN SPREADSHEET:")
            for sheet, row, col, value in found_clues[:10]:  # First 10
                print(f"  Sheet: {sheet}, Row: {row}, Col: {col}")
                print(f"  Value: {value[:100]}")
                print()
        else:
            print("\n  No 'Watts', '1987', or 'Bear Den' found in spreadsheet")
except Exception as e:
    print(f"  Error reading spreadsheet: {e}")

# Check extracted files
print("\n" + "=" * 70)
print("SEARCHING EXTRACTED FILES")
print("=" * 70)

extract_path = "Forest_Road_Incident_Extracted_Final/Forest Road Incident – DO NOT OPEN"
if os.path.exists(extract_path):
    for file in os.listdir(extract_path):
        if file.endswith(('.txt', '.csv')):
            file_path = os.path.join(extract_path, file)
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    if any(keyword in content.lower() for keyword in ['watts', '1987', 'bear den', 'bearden']):
                        print(f"\n  ⚠️  Found keywords in {file}:")
                        # Find context
                        for keyword in ['watts', '1987', 'bear den', 'bearden']:
                            if keyword in content.lower():
                                matches = re.findall(rf'.{{0,100}}{keyword}.{{0,100}}', content, re.IGNORECASE)
                                for match in matches[:2]:
                                    print(f"    {match[:150]}...")
            except:
                pass

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print("""
Checked:
- Journal file for dates, codes, keywords
- Spreadsheet for clues
- Extracted files for references

If no specific password hints found, the password might be:
1. In another file in the Google Drive folder
2. Given separately by professor
3. A very simple word we haven't tried
""")

print("=" * 70)




