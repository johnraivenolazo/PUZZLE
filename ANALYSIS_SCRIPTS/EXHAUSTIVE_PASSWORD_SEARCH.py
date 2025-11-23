#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EXHAUSTIVE PASSWORD SEARCH - LEAVE NO STONE UNTURNED
"""

import binascii
import base64
import openpyxl
import zipfile
import os
import re
from itertools import product, permutations

print("=" * 80)
print("EXHAUSTIVE PASSWORD SEARCH - WHATEVER IT TAKES")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

if not os.path.exists(zip_file):
    print(f"❌ {zip_file} not found!")
    exit()

# ============================================================================
# COLLECT ALL POSSIBLE CLUES
# ============================================================================
print("\n" + "=" * 80)
print("COLLECTING ALL POSSIBLE CLUES")
print("=" * 80)

all_passwords = set()

# 1. From filename
filename = "F89E9HWEFLKJ32"
all_passwords.add(filename)
all_passwords.add(filename.lower())
all_passwords.add(filename.upper())
all_passwords.add(filename[::-1])

# Extract parts
letters = ''.join(c for c in filename if c.isalpha())
numbers = ''.join(c for c in filename if c.isdigit())
all_passwords.update([letters, letters.lower(), letters.upper()])
all_passwords.update([numbers])

# 2. From reference number
ref_num = "H1D-D17-D29-D38-D3N"
all_passwords.add(ref_num)
all_passwords.add(ref_num.replace('-', ''))
all_passwords.add(ref_num.replace('-', '').lower())
all_passwords.add("H1DD17D29D38D3N")
all_passwords.add("H1D17D29D38D3N")
all_passwords.add("D17D29D38D3N")
all_passwords.add("172938383N")
all_passwords.add("172938383")

# 3. From Camera Recovery B6
b6_value = "H1D1D9D2F3D"
all_passwords.add(b6_value)
all_passwords.add(b6_value.lower())
all_passwords.add(b6_value.upper())
all_passwords.add(b6_value.replace('1', 'I').replace('3', 'E'))
all_passwords.add(b6_value.replace('H', '').replace('D', '').replace('F', ''))
all_passwords.add("H1D1D9D2F3")
all_passwords.add("1D1D9D2F3D")
all_passwords.add("D1D9D2F3D")
all_passwords.add("11923")  # Numbers only

# 4. From solution
solution = "thedenisopen"
all_passwords.add(solution)
all_passwords.add(solution.upper())
all_passwords.add(solution.capitalize())
all_passwords.add("thedenisopen1987")
all_passwords.add("thedenisopenwatts")

# 5. From folder name components
folder_words = ["watts", "j", "final", "report", "bear", "den", "1987", "09", "13"]
all_passwords.update(folder_words)
all_passwords.update([w.upper() for w in folder_words])
all_passwords.update([w.capitalize() for w in folder_words])

# 6. Combinations of folder words
for combo in product(folder_words[:4], repeat=2):  # Limit to avoid too many
    all_passwords.add(''.join(combo))
    all_passwords.add(''.join(combo).lower())

# 7. Date variations
dates = ["1987", "19870913", "09131987", "09-13-1987", "1987-09-13", "091387", "91387"]
all_passwords.update(dates)

# 8. Simple combinations
simple = ["watts", "1987", "bearden", "report", "final", "wattsj", "watts1987", 
          "bearden1987", "finalreport", "bear den", "bearden", "wattsjfinalreport"]
all_passwords.update(simple)
all_passwords.update([s.upper() for s in simple])
all_passwords.update([s.capitalize() for s in simple])

# 9. From spreadsheet - read all tabs
print("\nReading spreadsheet for more clues...")
xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

try:
    wb = openpyxl.load_workbook(xlsx_file)
    
    # Check all cells for potential passwords
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    val = str(cell.value).strip()
                    # If it looks like a password (short, alphanumeric)
                    if 3 <= len(val) <= 20 and val.replace(' ', '').isalnum():
                        all_passwords.add(val)
                        all_passwords.add(val.lower())
                        all_passwords.add(val.upper())
                    
                    # Try to decode hex
                    if len(val) > 10 and all(c in '0123456789ABCDEFabcdef' for c in val):
                        try:
                            decoded = binascii.unhexlify(val).decode('utf-8', errors='ignore')
                            if decoded.isprintable() and 3 <= len(decoded) <= 20:
                                all_passwords.add(decoded)
                                all_passwords.add(decoded.lower())
                        except:
                            pass
    
    wb.close()
except Exception as e:
    print(f"Error reading spreadsheet: {e}")

# 10. From journal
print("Reading journal for clues...")
journal_file = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
if os.path.exists(journal_file):
    with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
        journal = f.read()
        
        # Extract potential passwords (short words, dates, codes)
        words = re.findall(r'\b[a-zA-Z]{3,15}\b', journal)
        for word in words[:100]:  # Limit to avoid too many
            if word.lower() not in ['the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'her', 'was', 'one', 'our', 'out', 'day', 'get', 'has', 'him', 'his', 'how', 'its', 'may', 'new', 'now', 'old', 'see', 'two', 'way', 'who', 'boy', 'did', 'its', 'let', 'put', 'say', 'she', 'too', 'use']:
                all_passwords.add(word.lower())
                all_passwords.add(word.upper())
        
        # Look for dates
        dates_found = re.findall(r'\d{4}', journal)
        all_passwords.update(dates_found)
        
        # Look for codes
        codes = re.findall(r'[A-Z]{2,10}\d{0,5}', journal)
        all_passwords.update([c.lower() for c in codes[:50]])

# 11. Try "ROAD6120" variations (the first ZIP password)
road_passwords = ["ROAD6120", "road6120", "Road6120", "ROAD", "road", "6120"]
all_passwords.update(road_passwords)

# 12. Try "THEROAD" variations
theroad = ["THEROAD", "theroad", "TheRoad", "THEROAD1987", "theroad1987"]
all_passwords.update(theroad)

# 13. Try Camera Recovery entries
camera_entries = ["WHERE THE ROAD LEADS", "wheretheroadleads", "WHERETHEROADLEADS"]
all_passwords.update(camera_entries)

# 14. Try Den 13 patterns
den13 = ["DEN13", "den13", "Den13", "DEN", "den"]
all_passwords.update(den13)

# 15. Try B47, B48, B49 (the rows we used)
b_rows = ["B47", "b47", "B48", "b48", "B49", "b49", "B47B48B49", "b47b48b49"]
all_passwords.update(b_rows)

# 16. Try combinations with solution
solution_combos = [
    solution + "1987",
    solution + "watts",
    solution + "bearden",
    "1987" + solution,
    "watts" + solution,
]
all_passwords.update(solution_combos)

# Remove empty strings and very long ones
all_passwords = {p for p in all_passwords if p and len(p) <= 50}

print(f"\nCollected {len(all_passwords)} unique password candidates")

# ============================================================================
# TRY ALL PASSWORDS
# ============================================================================
print("\n" + "=" * 80)
print("TRYING ALL PASSWORDS")
print("=" * 80)

success = False
tried = 0
for password in sorted(all_passwords, key=len):  # Try shorter ones first
    tried += 1
    if tried % 100 == 0:
        print(f"  Tried {tried}/{len(all_passwords)} passwords...")
    
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
            print(f"\n✅✅✅✅✅ SUCCESS! PASSWORD FOUND: '{password}'")
            print(f"   Tried {tried} passwords before finding it!")
            success = True
            break
    except zipfile.BadZipFile:
        pass
    except RuntimeError:
        pass  # Wrong password
    except Exception as e:
        if "Bad password" not in str(e) and "Bad CRC" not in str(e):
            print(f"  Error with '{password}': {e}")

if not success:
    print(f"\n❌ Tried {tried} passwords - none worked")
    
    # ============================================================================
    # TRY MORE CREATIVE APPROACHES
    # ============================================================================
    print("\n" + "=" * 80)
    print("TRYING CREATIVE APPROACHES")
    print("=" * 80)
    
    # Try filename as different encodings
    creative_passwords = []
    
    # Try filename parts in different orders
    parts = ["F89E9H", "WEFLKJ", "32"]
    for perm in permutations(parts):
        creative_passwords.append(''.join(perm))
        creative_passwords.append(''.join(perm).lower())
    
    # Try reference number without separators in different ways
    ref_parts = ["H1D", "D17", "D29", "D38", "D3N"]
    for i in range(1, len(ref_parts) + 1):
        for combo in product(ref_parts[:i], repeat=1):
            creative_passwords.append(''.join(combo))
            creative_passwords.append(''.join(combo).lower())
    
    # Try B6 variations we might have missed
    b6_variations = [
        "H1D1D9D2F3D",
        "H1D-1D-9D-2F-3D",
        "H1D1D9D2F3",
        "1D1D9D2F3D",
        "D1D9D2F3D",
        "H1D1D9D2F3D".replace('D', '').replace('F', ''),
        "H1D1D9D2F3D".replace('H', '').replace('D', '').replace('F', ''),
    ]
    creative_passwords.extend(b6_variations)
    
    print(f"Trying {len(creative_passwords)} creative combinations...")
    
    for password in creative_passwords:
        if not password or len(password) > 50:
            continue
        try:
            with zipfile.ZipFile(zip_file, 'r') as zf:
                zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
                print(f"\n✅✅✅✅✅ SUCCESS! PASSWORD FOUND: '{password}'")
                success = True
                break
        except:
            pass

if success:
    print("\n" + "=" * 80)
    print("PASSWORD FOUND! ZIP FILE EXTRACTED!")
    print("=" * 80)
    print("\nCheck the F89E9HWEFLKJ32_Extracted folder for contents!")
else:
    print("\n" + "=" * 80)
    print("PASSWORD STILL NOT FOUND")
    print("=" * 80)
    print("\n💡 The password might be:")
    print("   1. A very specific combination we haven't tried")
    print("   2. Hidden in image metadata or steganography")
    print("   3. In a file we haven't checked yet")
    print("   4. A word/phrase from the puzzle story we missed")
    print("   5. Intentionally very difficult to find")

print("\n" + "=" * 80)

