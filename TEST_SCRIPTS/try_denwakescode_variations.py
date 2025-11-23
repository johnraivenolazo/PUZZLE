#!/usr/bin/env python3
"""
Try all DENWAKESCODE-based password variations
"""

import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

# All variations based on DENWAKESCODE riddle
passwords = [
    # Direct variations
    "denwakescode",
    "DENWAKESCODE",
    "DenWakesCode",
    # Den 13 + wakes
    "den13wakes",
    "Den13Wakes",
    "DEN13WAKES",
    "wakesden13",
    "WakesDen13",
    "WAKESDEN13",
    # Den 13 + code
    "den13code",
    "Den13Code",
    "DEN13CODE",
    "codeden13",
    "CodeDen13",
    "CODEDEN13",
    # thedenisopen + 13
    "thedenisopen13",
    "den13isopen",
    "Den13IsOpen",
    "DEN13ISOPEN",
    # awake/wakes variations
    "denawakes",
    "DenAwakes",
    "DENAWAKES",
    "awakenden",
    "AwakeDen",
    "AWAKEDEN",
    # With dates
    "den13wakes1987",
    "wakes091387",
    "den13091387",
    # From journal: "When I sleep, I wake up deeper"
    "wakeupdeeper",
    "WakeUpDeeper",
    "WAKEUPDEEPER",
    # "The mountain is awake now"
    "mountainawake",
    "MountainAwake",
    "MOUNTAINAWAKE",
    # Number sum from DENWAKESCODE = 109
    "109",
    "den109",
    "Den109",
    "DEN109",
    # Den 13 + 47 = 60
    "60",
    "den60",
    "Den60",
    # Den 13 + 92 = 105
    "105",
    "den105",
    "Den105",
]

print("=" * 80)
print("🔑 TRYING DENWAKESCODE-BASED PASSWORDS")
print("=" * 80)
print(f"\nTotal passwords to try: {len(passwords)}")
print("\n💡 Based on hidden riddle: D-E-N-W-A-K-E-S-C-O-D-E")
print("   (First letters of each Day entry)")
print("\n" + "=" * 80)

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(passwords, 1):
    print(f"  Trying #{i:2d}/{len(passwords)}: '{password}'...", end=' ')
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"✅✅✅ SUCCESS! ✅✅✅")
            print(f"\n" + "=" * 80)
            print("🎉🎉🎉 PASSWORD FOUND! 🎉🎉🎉")
            print("=" * 80)
            print(f"\n🔑 Password: '{password}'")
            print(f"📖 Source: DENWAKESCODE riddle interpretation")
            success = True
            
            print("\n" + "=" * 80)
            print("📂 EXTRACTED FILES:")
            print("=" * 80)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    size = os.path.getsize(file_path)
                    print(f"  ✓ {rel_path} ({size:,} bytes)")
            break
    except RuntimeError:
        print("❌")
        pass
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"Error: {e}")
        else:
            print("❌")

if not success:
    print(f"\n\n❌ Tried all {len(passwords)} DENWAKESCODE-based passwords - none worked")
    print("\n" + "=" * 80)
    print("💡 NEXT STEP: CHECK SPREADSHEET")
    print("=" * 80)
    print("""
The riddle 'DENWAKESCODE' is telling us WHERE to look!

Let's check the spreadsheet's "Den 13 Sighting Report" sheet
for any 'wake' or 'code' references.
""")

print("\n" + "=" * 80)




