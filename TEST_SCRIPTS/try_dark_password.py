#!/usr/bin/env python3
"""
TRY "DARK" AND VARIATIONS AS PASSWORD FOR F89E9HWEFLKJ32.zip
"""

import zipfile
import os

print("=" * 80)
print("🔍 TRYING 'DARK' AS PASSWORD")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

if not os.path.exists(zip_file):
    print(f"❌ ZIP file not found: {zip_file}")
    exit()

# Password candidates
passwords = [
    "DARK",
    "dark",
    "Dark",
    "DARKafter",
    "afterDARK",
    "AFTERDARK",
    "after dark",
    "After Dark",
    "do not follow the road after dark",
    "DONOTFOLLOWTHEROADAFTERDARK",
    "donotfollowtheroadafterdark",
]

print(f"\n🔑 Trying {len(passwords)} password variations...\n")

for pwd in passwords:
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall(pwd=pwd.encode('utf-8'))
        
        print(f"✅✅✅ SUCCESS! Password is: '{pwd}'")
        print(f"\n📁 Extracted files:")
        with zipfile.ZipFile(zip_file, 'r') as zf:
            for name in zf.namelist():
                print(f"   - {name}")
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

print("\n" + "=" * 80)

