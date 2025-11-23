#!/usr/bin/env python3
"""
Try passwords based on [REDACTED] section clues
- Day 88
- "split between words"
- Context around REDACTED
"""

import zipfile
import os

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

# Passwords based on [REDACTED] section clues
redacted_passwords = [
    # Day 88 (from context after REDACTED)
    "Day88",
    "day88",
    "DAY88",
    "Day 88",
    "day 88",
    "Day-88",
    "day-88",
    "Day_88",
    "day_88",
    "88",
    
    # Day 88 + Den
    "Day88Den",
    "day88den",
    "DAY88DEN",
    "Day88Den13",
    "day88den13",
    
    # Split between words
    "splitbetweenwords",
    "splitbetween",
    "split between words",
    "splitbetweenwords",
    "SplitBetweenWords",
    
    # Words around REDACTED
    "splitwords",
    "betweenwords",
    "splitbetween",
    
    # Day 84 (where REDACTED is)
    "Day84",
    "day84",
    "DAY84",
    "Day 84",
    "day 84",
    
    # Bearden (found in journal)
    "Bearden",
    "bearden",
    "BEARDEN",
    "BeardenRidge",
    "beardenridge",
    "BeardenReserve",
    "beardenreserve",
    
    # Combinations
    "Day88Bearden",
    "day88bearden",
    "BeardenDay88",
    "beardenday88",
]

print("=" * 70)
print("TRYING PASSWORDS FROM [REDACTED] SECTION CLUES")
print("=" * 70)
print("\nBased on journal clue: 'there's something hidden in the split between words: [REDACTED]'")
print("Context: Day 88, Den, Bearden")
print(f"\nTrying {len(redacted_passwords)} passwords...\n")

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(redacted_passwords, 1):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"\n✅✅✅ SUCCESS! Password found: '{password}' ✅✅✅")
            print(f"Attempt #{i}")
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
            break
    except RuntimeError:
        if i % 10 == 0:
            print(f"  Attempted {i}/{len(redacted_passwords)} passwords...")
        pass
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"  Error: {e}")

if not success:
    print(f"\n❌ Tried {len(redacted_passwords)} passwords from [REDACTED] clues - not found")
    print("\n" + "=" * 70)
    print("PASSWORD STILL NOT FOUND")
    print("=" * 70)
    print("""
The password is NOT in:
- [REDACTED] section clues
- Day 88 references
- "split between words" interpretation
- Bearden references

PLEASE CHECK:
1. ✅ Are there OTHER FILES in the Google Drive folder?
2. ✅ Check folder description/comments
3. ✅ Ask professor for password
4. ✅ The password might be very simple: watts, 1987, bearden, etc.
""")

print("\n" + "=" * 70)




