#!/usr/bin/env python3
"""
Try all simple passwords from the list
"""

import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

# Simple passwords to try
simple_passwords = [
    "watts",
    "Watts",
    "WATTS",
    "1987",
    "bearden",
    "Bearden",
    "BEARDEN",
    "report",
    "Report",
    "REPORT",
    "final",
    "Final",
    "FINAL",
    "watts1987",
    "bearden1987",
    "report1987",
]

print("=" * 70)
print("TRYING ALL SIMPLE PASSWORDS")
print("=" * 70)
print(f"\nTrying {len(simple_passwords)} passwords...\n")

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(simple_passwords, 1):
    print(f"  Trying #{i}: '{password}'...", end=' ')
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"✅✅✅ SUCCESS! ✅✅✅")
            print(f"\n" + "=" * 70)
            print("✅✅✅ PASSWORD FOUND! ✅✅✅")
            print("=" * 70)
            print(f"\nPassword: '{password}'")
            print(f"Attempt #{i} out of {len(simple_passwords)}")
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
                    
                    # If it's a PDF, mention it
                    if file.endswith('.pdf'):
                        print(f"    → PDF file extracted!")
            break
    except RuntimeError:
        print("❌")
        pass
    except Exception as e:
        if "password" not in str(e).lower() and "Bad" not in str(e):
            print(f"Error: {e}")
        else:
            print("❌")

if not success:
    print(f"\n❌ Tried all {len(simple_passwords)} simple passwords - none worked")
    print("\n" + "=" * 70)
    print("PASSWORD STILL NOT FOUND")
    print("=" * 70)
    print("""
Next steps:
1. Check Google Drive folder description
2. Check for other files in the folder
3. Ask professor for password
4. The password might be something else entirely
""")

print("\n" + "=" * 70)
