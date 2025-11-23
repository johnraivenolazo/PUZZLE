#!/usr/bin/env python3
"""
TRY "AFTERDARK" VARIATIONS AS PASSWORD
"""

import zipfile
import os

print("=" * 80)
print("🔍 TRYING 'AFTERDARK' VARIATIONS AS PASSWORD")
print("=" * 80)

zip_file = "F89E9HWEFLKJ32.zip"

if not os.path.exists(zip_file):
    print(f"❌ ZIP file not found: {zip_file}")
    exit()

# Password candidates based on "after dark"
passwords = [
    "afterdark",
    "AFTERDARK",
    "AfterDark",
    "after-dark",
    "after_dark",
    "afterdark23",  # Frame 23 is "dark frame to end"
    "afterdark09",  # Frame 09 is "dark silhouette"
    "AFTERDARK23",
    "AFTERDARK09",
    "afterdarkframe23",
    "afterdarkframe09",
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
    print(f"\n💡 Maybe we need to check Frame 10 for hidden data?")

print("\n" + "=" * 80)

