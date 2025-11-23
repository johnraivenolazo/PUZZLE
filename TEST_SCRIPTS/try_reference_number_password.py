#!/usr/bin/env python3
"""
TRY REFERENCE NUMBER AS PASSWORD
"""

import zipfile
import os

print("=" * 80)
print("🔍 TRYING REFERENCE NUMBER AS PASSWORD")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

if not os.path.exists(zip_file):
    print(f"❌ ZIP file not found: {zip_file}")
    exit()

reference = "H1D-D17-D29-D38-D3N_"

# Password candidates based on reference number
passwords = [
    reference,  # Full reference
    "H1D-D17-D29-D38-D3N",  # Without underscore
    "H1DD17D29D38D3N",  # No dashes/underscore
    "H1DD17D29D38D3N_",  # No dashes but underscore
    "H1D_D17_D29_D38_D3N_",  # Underscores instead of dashes
    "H1DD17D29D38D3N_",  # Alternative format
    reference.lower(),  # Lowercase
    reference.replace("-", "").replace("_", ""),  # No separators
]

print(f"\n🔑 Trying {len(passwords)} password variations...\n")

success = False
for pwd in passwords:
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall(pwd=pwd.encode('utf-8'))
        
        print(f"✅✅✅ SUCCESS! Password is: '{pwd}'")
        print(f"\n📁 Extracted files:")
        with zipfile.ZipFile(zip_file, 'r') as zf:
            for name in zf.namelist():
                print(f"   - {name}")
        success = True
        break
    
    except zipfile.BadZipFile:
        print(f"❌ '{pwd}' - Bad ZIP file")
        break
    except RuntimeError:
        print(f"❌ '{pwd}' - Wrong password")
        continue
    except Exception as e:
        print(f"❌ '{pwd}' - Error: {e}")
        continue

if not success:
    print(f"\n❌ None of the passwords worked")

print("\n" + "=" * 80)

