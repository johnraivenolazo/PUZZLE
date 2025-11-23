#!/usr/bin/env python3
"""
Try PDF filename and variations as password
Also check the table at the end of PDF for hidden clues
"""

import zipfile
import os
import pdfplumber
import re

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"
pdf_path = "BRN_OBS47_Journal_Kessler.pdf"

print("=" * 70)
print("TRYING PDF FILENAME AS PASSWORD")
print("=" * 70)

# PDF filename variations
pdf_filename_passwords = [
    # Full filename
    "BRN_OBS47_Journal_Kessler.pdf",
    "BRN_OBS47_Journal_Kessler",
    "brn_obs47_journal_kessler",
    "BRN_OBS47_JOURNAL_KESSLER",
    
    # Without extension
    "BRN_OBS47_Journal_Kessler",
    "brn_obs47_journal_kessler",
    
    # Parts
    "BRN_OBS47",
    "brn_obs47",
    "BRNOBS47",
    "brnobs47",
    "OBS47",
    "obs47",
    "BRN",
    "brn",
    
    # With underscores/dashes
    "BRN-OBS47-Journal-Kessler",
    "brn-obs47-journal-kessler",
    "BRN_OBS47_Journal_Kessler",
    
    # Journal Kessler
    "Journal_Kessler",
    "journal_kessler",
    "JournalKessler",
    "journalkessler",
    "Kessler",
    "kessler",
    
    # OBS47 variations
    "OBS47",
    "obs47",
    "OBS_47",
    "obs_47",
    "OBS-47",
    "obs-47",
]

print(f"\nTrying {len(pdf_filename_passwords)} PDF filename variations...\n")

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(pdf_filename_passwords, 1):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"\n✅✅✅ SUCCESS! Password found: '{password}' ✅✅✅")
            print(f"Attempt #{i}")
            success = True
            
            print("\n" + "=" * 70)
            print("EXTRACTED FILES:")
            print("=" * 70)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    size = os.path.getsize(file_path)
                    print(f"  ✓ {rel_path} ({size:,} bytes)")
            break
    except RuntimeError:
        if i % 10 == 0:
            print(f"  Attempted {i}/{len(pdf_filename_passwords)} passwords...")
        pass
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"  Error: {e}")

# Check PDF table at the end
print("\n" + "=" * 70)
print("CHECKING PDF TABLE AT THE END")
print("=" * 70)

try:
    with pdfplumber.open(pdf_path) as pdf:
        # Check last page (where table should be)
        last_page = pdf.pages[-1]
        text = last_page.extract_text()
        
        print(f"\nLast page text length: {len(text)} characters")
        
        # Check for table
        tables = last_page.extract_tables()
        if tables:
            print(f"\n⚠️  Found {len(tables)} table(s) on last page")
            
            for table_idx, table in enumerate(tables):
                print(f"\n  Table {table_idx + 1}:")
                print(f"  Rows: {len(table)}, Columns: {len(table[0]) if table else 0}")
                
                # Try to read table data
                print("\n  Table content (first 20 rows):")
                for row_idx, row in enumerate(table[:20]):
                    if row:
                        non_empty = [str(cell) if cell else '' for cell in row]
                        if any(cell.strip() for cell in non_empty):
                            print(f"    Row {row_idx}: {non_empty[:10]}")  # First 10 columns
                            
                            # Check if any cell contains password-like text
                            for cell in non_empty:
                                if cell and len(cell.strip()) > 3 and cell.strip().isalnum():
                                    cell_clean = cell.strip()
                                    # Try as password
                                    try:
                                        with zipfile.ZipFile(zip_path, 'r') as zf:
                                            zf.extractall(extract_path, pwd=cell_clean.encode('utf-8'))
                                            print(f"\n      ✅✅✅ PASSWORD FOUND IN TABLE: '{cell_clean}' ✅✅✅")
                                            success = True
                                            break
                                    except:
                                        pass
                
                # Try reading columns vertically
                if len(table) > 0 and len(table[0]) > 0:
                    print("\n  Reading columns vertically (first 20 columns):")
                    for col_idx in range(min(len(table[0]), 20)):
                        col_data = []
                        for row in table[:50]:  # First 50 rows
                            if col_idx < len(row) and row[col_idx]:
                                col_data.append(str(row[col_idx]).strip())
                        
                        if col_data:
                            combined_col = ''.join(col_data)
                            if len(combined_col) > 5 and combined_col.isalnum():
                                print(f"    Col {col_idx}: {combined_col[:50]}...")
                                
                                # Try as password
                                try:
                                    with zipfile.ZipFile(zip_path, 'r') as zf:
                                        zf.extractall(extract_path, pwd=combined_col.encode('utf-8'))
                                        print(f"      ✅✅✅ PASSWORD FOUND IN COLUMN: '{combined_col}' ✅✅✅")
                                        success = True
                                        break
                                except:
                                    pass
        else:
            print("\n  No tables found on last page")
            
            # Check if there's text that might be a password
            if text:
                # Look for alphanumeric strings
                potential_passwords = re.findall(r'\b[A-Za-z0-9_]{5,}\b', text)
                if potential_passwords:
                    print(f"\n  Found {len(set(potential_passwords))} potential passwords in text:")
                    for pwd in list(set(potential_passwords))[:20]:
                        print(f"    {pwd}")
                        
                        # Try as password
                        try:
                            with zipfile.ZipFile(zip_path, 'r') as zf:
                                zf.extractall(extract_path, pwd=pwd.encode('utf-8'))
                                print(f"      ✅✅✅ PASSWORD FOUND: '{pwd}' ✅✅✅")
                                success = True
                                break
                        except:
                            pass

except Exception as e:
    print(f"\nError reading PDF: {e}")
    import traceback
    traceback.print_exc()

if not success:
    print("\n" + "=" * 70)
    print("PASSWORD NOT FOUND")
    print("=" * 70)
    print("""
Tried:
- PDF filename variations
- Table cells
- Column readings
- Text patterns

NEXT STEPS:
1. Check Google Docs comments
2. Check Google Drive folder description
3. Check for other files in folder
4. Try very simple passwords: watts, 1987, bearden
""")

print("\n" + "=" * 70)




