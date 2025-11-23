#!/usr/bin/env python3
"""
Try DENWAKESCODE - the hidden riddle from first letters!
"""

import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

# The hidden riddle passwords
passwords = [
    "DENWAKESCODE",
    "denwakescode",
    "DenWakesCode",
    "Denwakescode",
    "denWakesCode",
]

print("=" * 80)
print("🔑 TRYING HIDDEN RIDDLE: DENWAKESCODE")
print("=" * 80)
print("\n💡 Found by taking FIRST LETTER of each Day entry!")
print("   Day 47: Deeply → D")
print("   Day 51: Everything → E")
print("   Day 58: Now → N")
print("   Day 63: We → W")
print("   Day 67: All → A")
print("   Day 71: Keep → K")
print("   Day 75: Everything → E")
print("   Day 79: Silence → S")
print("   Day 81: Can't → C")
print("   Day 84: Oh → O")
print("   Day 88: Den → D")
print("   Day 92: Eat → E")
print("\n   = DENWAKESCODE")
print("\n" + "=" * 80)

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(passwords, 1):
    print(f"\n  Trying #{i}: '{password}'...", end=' ')
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"✅✅✅ SUCCESS! ✅✅✅")
            print(f"\n" + "=" * 80)
            print("🎉🎉🎉 PASSWORD FOUND FROM HIDDEN RIDDLE! 🎉🎉🎉")
            print("=" * 80)
            print(f"\n🔑 Password: '{password}'")
            print(f"📖 Source: First letters of each Day entry")
            print(f"🧩 Riddle: D-E-N-W-A-K-E-S-C-O-D-E")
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
            
            print("\n" + "=" * 80)
            print("🎯 NEXT STEP: Analyze extracted files for submission instructions!")
            print("=" * 80)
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
    print(f"\n\n❌ DENWAKESCODE variations didn't work")
    print("\n" + "=" * 80)
    print("💡 ALTERNATIVE INTERPRETATIONS")
    print("=" * 80)
    print("""
The riddle might mean:
1. "DEN WAKES CODE" - The den wakes/activates a code
2. "DEN WAKE'S CODE" - The code that wakes the den
3. Password might be in Google Drive folder description
4. Password might be in another file in the folder
""")

print("\n" + "=" * 80)




