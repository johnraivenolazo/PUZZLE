#!/usr/bin/env python3
"""
DENWAKESCODE - What does this riddle mean?
Analyze all possible interpretations and next steps
"""

import re
import os

print("=" * 80)
print("🧩 ANALYZING HIDDEN RIDDLE: DENWAKESCODE")
print("=" * 80)

riddle = "DENWAKESCODE"

print(f"\n📝 The Riddle: {riddle}")
print(f"   Length: {len(riddle)} characters")

# ============================================================================
# INTERPRETATION 1: Split into words
# ============================================================================
print("\n" + "=" * 80)
print("💡 INTERPRETATION 1: SPLIT INTO WORDS")
print("=" * 80)

interpretations = [
    "DEN WAKES CODE",
    "DEN WAKE'S CODE", 
    "DEN WAKES CO DE",
    "D EN WAKES CODE",
]

print("\nPossible word splits:")
for i, interp in enumerate(interpretations, 1):
    print(f"  {i}. {interp}")

print("\n🔍 Meaning Analysis:")
print("  - 'DEN WAKES CODE' → The den activates/reveals a code")
print("  - 'WAKES' → Something is waking up, being activated")
print("  - This might be telling us HOW to find the password")

# ============================================================================
# INTERPRETATION 2: Connect to Journal Content
# ============================================================================
print("\n" + "=" * 80)
print("💡 INTERPRETATION 2: CONNECTION TO JOURNAL")
print("=" * 80)

journal_text = open("BRN_OBS47_Journal_Kessler_EXTRACTED.txt", "r", encoding="utf-8").read()

# Key phrases from journal
key_phrases = [
    "thedenisopen",
    "It knows the code",
    "It is the code",
    "The den follows you",
    "Den is not a place",
    "DEN = ME IS THE SOIL",
]

print("\n🔗 Related phrases in journal:")
for phrase in key_phrases:
    count = journal_text.lower().count(phrase.lower())
    if count > 0:
        print(f"  ✓ '{phrase}' appears {count} time(s)")

# ============================================================================
# INTERPRETATION 3: DENWAKESCODE as instruction
# ============================================================================
print("\n" + "=" * 80)
print("💡 INTERPRETATION 3: AS AN INSTRUCTION")
print("=" * 80)

print("""
'DEN WAKES CODE' might mean:
1. ✅ The DEN (Den 13) wakes/reveals the code
2. ✅ We need to 'wake' something in the den to get the code
3. ✅ The code is hidden in something about 'waking'
4. ✅ Look for 'wake' or 'wakes' in the files
""")

# Search for "wake" in journal
wake_matches = re.finditer(r'.{50}wake.{50}', journal_text, re.IGNORECASE | re.DOTALL)
print("\n🔍 Searching for 'wake' in journal:")
for i, match in enumerate(wake_matches, 1):
    context = match.group(0).replace('\n', ' ')
    print(f"\n  Match #{i}:")
    print(f"    {context[:100]}...")

# ============================================================================
# INTERPRETATION 4: Number patterns in DENWAKESCODE
# ============================================================================
print("\n" + "=" * 80)
print("💡 INTERPRETATION 4: CONVERT TO NUMBERS")
print("=" * 80)

# Letter positions (A=1, B=2, etc.)
letter_positions = [ord(c) - ord('A') + 1 for c in riddle]
print(f"\n📊 Letter positions (A=1, Z=26):")
print(f"   {riddle}")
print(f"   {' '.join([f'{n:2d}' for n in letter_positions])}")
print(f"   = {'-'.join([str(n) for n in letter_positions])}")

# Sum
total = sum(letter_positions)
print(f"\n➕ Sum of positions: {total}")

# Product of specific numbers
print(f"\n🔢 Possible number combinations:")
print(f"   D=4, E=5, N=14, W=23, A=1, K=11, S=19, C=3, O=15, D=4, E=5")
print(f"   Den 13 + 47 (first day) = {13 + 47}")
print(f"   Den 13 + 92 (last day) = {13 + 92}")

# ============================================================================
# INTERPRETATION 5: Look at the FILES we have
# ============================================================================
print("\n" + "=" * 80)
print("💡 INTERPRETATION 5: CHECK EXISTING FILES FOR 'WAKE'")
print("=" * 80)

# Check extracted files
extracted_path = "Forest Road Incident – DO NOT OPEN_Extracted"
if os.path.exists(extracted_path):
    print(f"\n📂 Checking extracted files in: {extracted_path}")
    
    # Check incident_notes.txt
    notes_file = os.path.join(extracted_path, "incident_notes.txt")
    if os.path.exists(notes_file):
        with open(notes_file, 'r', encoding='utf-8', errors='ignore') as f:
            notes_content = f.read()
            if 'wake' in notes_content.lower():
                print(f"\n  ✓ Found 'wake' in incident_notes.txt!")
                wake_matches = re.finditer(r'.{50}wake.{50}', notes_content, re.IGNORECASE | re.DOTALL)
                for i, match in enumerate(wake_matches, 1):
                    context = match.group(0).replace('\n', ' ')
                    print(f"    Match #{i}: {context[:80]}...")
            else:
                print(f"\n  ✗ No 'wake' found in incident_notes.txt")
    
    # Check footage_index.csv
    csv_file = os.path.join(extracted_path, "footage_index.csv")
    if os.path.exists(csv_file):
        with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
            csv_content = f.read()
            if 'wake' in csv_content.lower():
                print(f"\n  ✓ Found 'wake' in footage_index.csv!")
                wake_matches = re.finditer(r'.{50}wake.{50}', csv_content, re.IGNORECASE | re.DOTALL)
                for i, match in enumerate(wake_matches, 1):
                    context = match.group(0).replace('\n', ' ')
                    print(f"    Match #{i}: {context[:80]}...")
            else:
                print(f"\n  ✗ No 'wake' found in footage_index.csv")
else:
    print(f"\n  ⚠ Extracted folder not found: {extracted_path}")

# ============================================================================
# INTERPRETATION 6: DENWAKESCODE → Next action
# ============================================================================
print("\n" + "=" * 80)
print("💡 INTERPRETATION 6: WHAT SHOULD WE DO?")
print("=" * 80)

print("""
Based on 'DEN WAKES CODE', the next steps might be:

1. ✅ Look for something that 'wakes' in the extracted files
   → Check image EXIF data for 'wake' timestamp
   → Check for files with 'wake' in the name
   
2. ✅ The riddle tells us WHERE to look for the password
   → 'DEN' = Den 13 from journal
   → 'WAKES' = Something activates/reveals
   → 'CODE' = The password we're looking for
   
3. ✅ Check the SPREADSHEET for Den 13 data
   → We found "Den 13 Sighting Report" sheet before
   → Maybe there's a 'wake' reference there
   
4. ✅ The password might be in:
   → Google Drive folder description (still most likely)
   → A file named with 'wake' or 'den13'
   → Hidden in the spreadsheet's Den 13 sheet

5. ✅ Try variations:
   → den13wakes
   → wakesden13
   → den13code
""")

# ============================================================================
# GENERATE NEW PASSWORD CANDIDATES
# ============================================================================
print("\n" + "=" * 80)
print("🔑 NEW PASSWORD CANDIDATES BASED ON RIDDLE")
print("=" * 80)

new_passwords = [
    # Based on DEN WAKES CODE
    "denwakescode",
    "DENWAKESCODE",
    "DenWakesCode",
    "den13wakes",
    "Den13Wakes",
    "DEN13WAKES",
    "wakesden13",
    "WakesDen13",
    "WAKESDEN13",
    "den13code",
    "Den13Code",
    "DEN13CODE",
    "codeden13",
    "CodeDen13",
    "CODEDEN13",
    # Based on journal
    "thedenisopen13",
    "den13isopen",
    "Den13IsOpen",
    "DEN13ISOPEN",
    # Based on "wakes"
    "denawakes",
    "DenAwakes",
    "DENAWAKES",
    "awakenden",
    "AwakeDen",
    "AWAKEDEN",
    # Combined with dates
    "den13wakes1987",
    "wakes091387",
    "den13091387",
]

print(f"\nGenerated {len(new_passwords)} new password candidates:")
for i, pwd in enumerate(new_passwords, 1):
    print(f"  {i:2d}. {pwd}")

print("\n" + "=" * 80)
print("🎯 RECOMMENDED NEXT STEPS")
print("=" * 80)
print("""
1. ✅ TRY these new passwords on F89E9HWEFLKJ32.zip
2. ✅ CHECK Google Drive folder description
3. ✅ CHECK spreadsheet's "Den 13 Sighting Report" sheet for clues
4. ✅ SEARCH extracted files for 'wake' references
5. ✅ CHECK image files for 'wake' in metadata
""")

print("\n" + "=" * 80)




