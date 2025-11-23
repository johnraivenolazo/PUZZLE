#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ULTIMATE PASSWORD SEARCH - CHECK EVERYTHING
"""

import binascii
import base64
import openpyxl
import zipfile
import os
import re
from PIL import Image
from PIL.ExifTags import TAGS

print("=" * 80)
print("ULTIMATE PASSWORD SEARCH - CHECKING EVERYTHING")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

# ============================================================================
# 1. CHECK IMAGE METADATA
# ============================================================================
print("\n" + "=" * 80)
print("1. CHECKING IMAGE METADATA FOR PASSWORD")
print("=" * 80)

image_files = [
    "u8x31u98x11xx12.png",
    "qr_optimal_Adaptive_inv.png",
    "Forest Road Incident – DO NOT OPEN/camera_frame_08.jpg",
    "Forest Road Incident – DO NOT OPEN/camera_frame_12.jpg",
    "Forest Road Incident – DO NOT OPEN/camera_frame_15.png",
]

for img_path in image_files:
    if os.path.exists(img_path):
        try:
            img = Image.open(img_path)
            exifdata = img.getexif()
            
            if exifdata:
                print(f"\n{img_path} EXIF data:")
                for tag_id, value in exifdata.items():
                    tag = TAGS.get(tag_id, tag_id)
                    if isinstance(value, (str, bytes)):
                        val_str = str(value)
                        if len(val_str) > 3 and len(val_str) < 30:
                            print(f"  {tag}: {val_str}")
                            
                            # Try as password
                            try:
                                with zipfile.ZipFile(zip_file, 'r') as zf:
                                    zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=val_str.encode('utf-8'))
                                    print(f"  ***** PASSWORD FOUND IN EXIF: '{val_str}' *****")
                                    exit()
                            except:
                                pass
            
            # Check XMP metadata
            if hasattr(img, 'info'):
                for key, value in img.info.items():
                    if isinstance(value, str) and 3 <= len(value) <= 30:
                        print(f"  {key}: {value}")
                        try:
                            with zipfile.ZipFile(zip_file, 'r') as zf:
                                zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=value.encode('utf-8'))
                                print(f"  ***** PASSWORD FOUND IN METADATA: '{value}' *****")
                                exit()
                        except:
                            pass
        except Exception as e:
            pass

# ============================================================================
# 2. CHECK SPREADSHEET FOR HIDDEN CELLS/FORMULAS
# ============================================================================
print("\n" + "=" * 80)
print("2. CHECKING SPREADSHEET FOR HIDDEN DATA")
print("=" * 80)

xlsx_file = "Northern Forest Disappearances - 2024.xlsx"

try:
    wb = openpyxl.load_workbook(xlsx_file, data_only=False)  # Get formulas too
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        print(f"\nChecking '{sheet_name}' for formulas and hidden data...")
        
        for row in ws.iter_rows():
            for cell in row:
                if cell.value:
                    # Check formula
                    if cell.data_type == 'f':  # Formula
                        formula = str(cell.value)
                        if 3 <= len(formula) <= 30 and '=' not in formula:
                            print(f"  Formula in {cell.coordinate}: {formula}")
                            try:
                                with zipfile.ZipFile(zip_file, 'r') as zf:
                                    zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=formula.encode('utf-8'))
                                    print(f"  ***** PASSWORD FOUND: '{formula}' *****")
                                    exit()
                            except:
                                pass
                    
                    # Check comment
                    if cell.comment:
                        comment_text = cell.comment.text
                        if 3 <= len(comment_text) <= 30:
                            print(f"  Comment in {cell.coordinate}: {comment_text}")
                            try:
                                with zipfile.ZipFile(zip_file, 'r') as zf:
                                    zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=comment_text.encode('utf-8'))
                                    print(f"  ***** PASSWORD FOUND IN COMMENT: '{comment_text}' *****")
                                    exit()
                            except:
                                pass
    
    wb.close()
except Exception as e:
    print(f"Error: {e}")

# ============================================================================
# 3. CHECK ALL TEXT FILES FOR PASSWORD
# ============================================================================
print("\n" + "=" * 80)
print("3. CHECKING ALL TEXT FILES")
print("=" * 80)

text_files = [
    "BRN_OBS47_Journal_Kessler_EXTRACTED.txt",
    "Forest Road Incident – DO NOT OPEN/incident_notes.txt",
    "Forest Road Incident – DO NOT OPEN/footage_index.csv",
]

for txt_file in text_files:
    if os.path.exists(txt_file):
        try:
            with open(txt_file, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                
                # Look for potential passwords (short alphanumeric strings)
                potential_passwords = re.findall(r'\b[a-zA-Z0-9]{4,15}\b', content)
                
                for pwd in set(potential_passwords[:50]):  # Limit to avoid too many
                    if pwd.lower() not in ['this', 'that', 'with', 'from', 'have', 'been', 'were', 'will', 'your', 'what', 'when', 'where', 'which', 'there', 'their', 'these', 'those', 'would', 'could', 'should']:
                        try:
                            with zipfile.ZipFile(zip_file, 'r') as zf:
                                zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=pwd.encode('utf-8'))
                                print(f"  ***** PASSWORD FOUND IN {txt_file}: '{pwd}' *****")
                                exit()
                        except:
                            pass
        except Exception as e:
            pass

# ============================================================================
# 4. TRY SPECIFIC PATTERNS WE MIGHT HAVE MISSED
# ============================================================================
print("\n" + "=" * 80)
print("4. TRYING SPECIFIC PATTERNS")
print("=" * 80)

# Pattern: Maybe it's the folder name without spaces/special chars
folder_name = "Watts J - Final Report for Bear Den 09-13-1987"
patterns = [
    folder_name.replace(' ', '').replace('-', ''),
    folder_name.replace(' ', '').replace('-', '').lower(),
    folder_name.replace(' ', '_').replace('-', '_'),
    "WattsJFinalReportforBearDen09131987",
    "wattsjfinalreportforbearden09131987",
    "WATTSJFINALREPORTFORBEARDEN09131987",
]

# Pattern: Maybe it's related to the first ZIP password
first_zip_password = "ROAD6120"
road_patterns = [
    first_zip_password,
    first_zip_password.lower(),
    "ROAD1987",
    "road1987",
    "6120",
    "ROAD0913",
    "road0913",
]

# Pattern: Maybe it's the date in different formats
date_patterns = [
    "19870913",
    "09131987",
    "1987-09-13",
    "09-13-1987",
    "91387",
    "091387",
    "1987913",
]

# Pattern: Maybe it's a combination of solution + something
solution = "thedenisopen"
solution_patterns = [
    solution + "1987",
    solution + "watts",
    solution + "bearden",
    "1987" + solution,
    "watts" + solution,
    solution.upper() + "1987",
]

# Pattern: Maybe it's from B6 decoded differently
b6_patterns = [
    "H1D1D9D2F3D",
    "h1d1d9d2f3d",
    "H1D-1D-9D-2F-3D",
    "H1D1D9D2F3",
    "1D1D9D2F3D",
    "D1D9D2F3D",
    "11923",  # Numbers only
    "HIDID9D2FED",  # Replace 1 with I, 3 with E
]

all_patterns = patterns + road_patterns + date_patterns + solution_patterns + b6_patterns

print(f"Trying {len(all_patterns)} specific patterns...")

for pattern in all_patterns:
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=pattern.encode('utf-8'))
            print(f"  ***** PASSWORD FOUND: '{pattern}' *****")
            exit()
    except:
        pass

# ============================================================================
# 5. CHECK IF FILENAME DECODES TO SOMETHING
# ============================================================================
print("\n" + "=" * 80)
print("5. ADVANCED FILENAME DECODING")
print("=" * 80)

filename = "F89E9HWEFLKJ32"

# Try different interpretations
filename_variations = [
    filename,
    filename.lower(),
    filename.upper(),
    filename[::-1],
    filename.replace('F', '').replace('E', '').replace('H', '').replace('W', '').replace('K', '').replace('J', ''),  # Numbers only
    ''.join(c for c in filename if c.isalpha()),  # Letters only
    ''.join(c for c in filename if c.isdigit()),  # Numbers only
]

# Try as different bases
try:
    # Try interpreting as hex but different chunk sizes
    for chunk_size in [2, 3, 4]:
        chunks = [filename[i:i+chunk_size] for i in range(0, len(filename), chunk_size)]
        for chunk in chunks:
            if len(chunk) >= 2:
                try:
                    decoded = binascii.unhexlify(chunk).decode('utf-8', errors='ignore')
                    if decoded.isprintable() and 3 <= len(decoded) <= 20:
                        filename_variations.append(decoded)
                except:
                    pass
except:
    pass

print(f"Trying {len(filename_variations)} filename variations...")

for var in filename_variations:
    if not var or len(var) > 50:
        continue
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("F89E9HWEFLKJ32_Extracted", pwd=var.encode('utf-8'))
            print(f"  ***** PASSWORD FOUND: '{var}' *****")
            exit()
    except:
        pass

print("\n" + "=" * 80)
print("COMPREHENSIVE SEARCH COMPLETE")
print("=" * 80)
print("\nPassword still not found after checking:")
print("  - Image metadata (EXIF, XMP)")
print("  - Spreadsheet formulas and comments")
print("  - All text files")
print("  - Specific patterns")
print("  - Filename variations")
print("\nThe password might be:")
print("  1. In a file we don't have access to")
print("  2. A very specific phrase from the story")
print("  3. Intentionally very difficult")
print("  4. Given separately by professor")

