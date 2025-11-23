#!/usr/bin/env python3
"""
TRY "thedenisopen" AS PASSWORD FOR F89E9HWEFLKJ32.zip
This might be the key - if it works, instructions might be inside!
"""

import zipfile
import os

print("=" * 80)
print("TRYING 'thedenisopen' AS ZIP PASSWORD")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

if not os.path.exists(zip_file):
    print(f"ERROR: ZIP file not found: {zip_file}")
    exit()

# Try "thedenisopen" and variations
passwords = [
    "thedenisopen",
    "THEDENISOPEN",
    "TheDenIsOpen",
    "the den is open",
    "THEDENISOPEN_",
    "thedenisopen_",
]

print(f"\nTrying {len(passwords)} password variations...\n")

success = False
for pwd in passwords:
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall(pwd=pwd.encode('utf-8'))
        
        print(f"*** SUCCESS! Password is: '{pwd}' ***")
        print(f"\nExtracted files:")
        with zipfile.ZipFile(zip_file, 'r') as zf:
            for name in zf.namelist():
                print(f"  - {name}")
                
                # Check if it's a text file with instructions
                if name.endswith(('.txt', '.md', '.doc', '.docx')):
                    print(f"    -> This might contain submission instructions!")
        
        success = True
        break
    
    except zipfile.BadZipFile:
        print(f"ERROR '{pwd}' - Bad ZIP file")
        break
    except RuntimeError:
        print(f"FAILED '{pwd}' - Wrong password")
        continue
    except Exception as e:
        print(f"ERROR '{pwd}' - {e}")
        continue

if not success:
    print(f"\nNone of the passwords worked")
    print(f"\nThe password might be something else, or we need to find instructions another way")

print("\n" + "=" * 80)

