#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Try passwords related to PDF file inside ZIP
"""

import zipfile
import re

zip_file = "F89E9HWEFLKJ32.zip"
pdf_name = "F89E9HWEFLKJ32.pdf"

# Extract filename parts
filename = "F89E9HWEFLKJ32"
letters = re.sub(r'[^A-Za-z]', '', filename)  # FEHWEFLKJ
numbers = re.sub(r'[^0-9]', '', filename)  # 89932

# Password candidates related to PDF
passwords = [
    # PDF-related
    "pdf",
    "PDF",
    "Pdf",
    f"{filename}pdf",
    f"{filename}PDF",
    
    # Filename without extension
    filename.lower(),
    filename.upper(),
    filename,
    
    # Main identifier
    "HWEFLKJ",
    "hweflkj",
    "HWEFLKJ32",
    "hweflkj32",
    
    # Backwards
    letters[::-1].lower(),  # jklfewhef
    "JKLFEWH",
    "jklfewh",
    
    # Maybe password is the filename itself?
    pdf_name.lower().replace('.pdf', ''),
    pdf_name.upper().replace('.PDF', ''),
    
    # Common PDF passwords
    "123456",
    "password",
    "PASSWORD",
    
    # Journal/solution related
    "thedenisopen",
    "THEDENISOPEN",
    "kessler",
    "KESSLER",
    
    # Combinations with PDF
    f"thedenisopen{pdf_name.replace('.pdf', '')}",
    f"{pdf_name.replace('.pdf', '')}thedenisopen",
]

print("=" * 80)
print("TRYING PDF-RELATED PASSWORDS")
print("=" * 80)
print(f"ZIP: {zip_file}")
print(f"PDF inside: {pdf_name}")
print(f"Total passwords to try: {len(passwords)}\n")

success = False

try:
    with zipfile.ZipFile(zip_file, 'r') as z:
        # Confirm what's inside
        files = z.namelist()
        print(f"Files in ZIP: {files}\n")
        
        for i, password in enumerate(passwords, 1):
            try:
                password_bytes = password.encode('utf-8')
                z.extractall("F89E9HWEFLKJ32_EXTRACTED", pwd=password_bytes)
                print(f"✅✅✅ SUCCESS! ✅✅✅")
                print(f"Password is: '{password}'")
                print(f"\nFiles extracted to: F89E9HWEFLKJ32_EXTRACTED/")
                success = True
                break
            except Exception as e:
                if i % 5 == 0:
                    print(f"  Tried {i}/{len(passwords)}...", end='\r')
                continue
        
        if not success:
            print(f"\n❌ None of {len(passwords)} PDF-related passwords worked.")
            print(f"\n💡 The password might be:")
            print(f"   - Hidden in the spreadsheet (check browser)")
            print(f"   - In the PDF file name pattern itself")
            print(f"   - Related to journal/solution: 'thedenisopen'")
            print(f"   - Very simple: just the filename")
            print(f"\n📋 Next steps:")
            print(f"   1. Check spreadsheet for hidden cells")
            print(f"   2. Check Google Drive folder description")
            print(f"   3. Ask professor/classmates")
            print(f"   4. Check if password was given separately")

except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 80)

