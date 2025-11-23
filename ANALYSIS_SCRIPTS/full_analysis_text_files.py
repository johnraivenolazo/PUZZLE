#!/usr/bin/env python3
"""
FULL DEEP ANALYSIS of incident_notes.txt and footage_index.csv
Check for hidden messages, patterns, codes, and passwords
"""

import os
import re
import zipfile

print("=" * 80)
print("🔍 FULL DEEP ANALYSIS: TEXT FILES")
print("=" * 80)

folder_path = "C:/Users/aven/Downloads/Compressed/Forest Road Incident – DO NOT OPEN"

# ============================================================================
# PART 1: incident_notes.txt - FULL ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("📄 PART 1: incident_notes.txt - COMPLETE ANALYSIS")
print("=" * 80)

notes_file = os.path.join(folder_path, "incident_notes.txt")

with open(notes_file, 'r', encoding='utf-8', errors='ignore') as f:
    notes_raw = f.read()

print("\n📝 RAW CONTENT (with RTF):")
print(notes_raw)
print("\n" + "-" * 80)

# Clean RTF
notes_clean = re.sub(r'\\[a-z]+\d*\s?', '', notes_raw)
notes_clean = re.sub(r'[{}]', '', notes_clean)
notes_clean = notes_clean.strip()

print("\n📝 CLEANED CONTENT:")
print(notes_clean)
print("\n" + "-" * 80)

# Split into lines
lines = [line.strip() for line in notes_clean.split('\n') if line.strip()]

print(f"\n📊 STATISTICS:")
print(f"   Total lines: {len(lines)}")
print(f"   Total characters: {len(notes_clean)}")
print(f"   Total words: {len(notes_clean.split())}")

# Line by line analysis
print(f"\n📋 LINE BY LINE:")
for i, line in enumerate(lines, 1):
    print(f"   Line {i}: {line}")

# ============================================================================
# ANALYSIS 1: First/Last Letters
# ============================================================================
print("\n" + "=" * 80)
print("🔤 ANALYSIS 1: FIRST/LAST LETTERS")
print("=" * 80)

first_letters = ''.join([line[0] for line in lines if line])
last_letters = ''.join([line[-1] for line in lines if line])

print(f"\n📝 First letters: {first_letters}")
print(f"📝 Last letters: {last_letters}")

# Check if they form words
print(f"\n💡 Possible interpretations:")
print(f"   First letters: {first_letters}")
print(f"   First letters (lowercase): {first_letters.lower()}")
print(f"   Last letters: {last_letters}")
print(f"   Last letters (lowercase): {last_letters.lower()}")

# ============================================================================
# ANALYSIS 2: Word Patterns
# ============================================================================
print("\n" + "=" * 80)
print("🔍 ANALYSIS 2: WORD ANALYSIS")
print("=" * 80)

words = notes_clean.split()
print(f"\n📝 All words ({len(words)} total):")
for i, word in enumerate(words, 1):
    print(f"   {i:2d}. {word}")

# First letter of each word
word_first_letters = ''.join([w[0] for w in words])
print(f"\n🔤 First letter of each word: {word_first_letters}")
print(f"   Length: {len(word_first_letters)}")

# Last letter of each word
word_last_letters = ''.join([w[-1] for w in words])
print(f"🔤 Last letter of each word: {word_last_letters}")

# ============================================================================
# ANALYSIS 3: Capitalized Words
# ============================================================================
print("\n" + "=" * 80)
print("🔠 ANALYSIS 3: CAPITALIZED WORDS")
print("=" * 80)

capitalized = [w for w in words if w[0].isupper()]
print(f"\n📝 Capitalized words ({len(capitalized)}):")
for word in capitalized:
    print(f"   - {word}")

# First letters of capitalized words
if capitalized:
    cap_first = ''.join([w[0] for w in capitalized])
    print(f"\n🔤 First letters of capitalized words: {cap_first}")

# ============================================================================
# ANALYSIS 4: Number Patterns
# ============================================================================
print("\n" + "=" * 80)
print("🔢 ANALYSIS 4: HIDDEN NUMBERS")
print("=" * 80)

# Look for numbers in text
numbers = re.findall(r'\d+', notes_clean)
if numbers:
    print(f"\n📊 Numbers found: {numbers}")
else:
    print(f"\n❌ No explicit numbers found")

# Count letters in each word
print(f"\n📏 Word lengths:")
for i, word in enumerate(words, 1):
    print(f"   {i:2d}. {word}: {len(word)} letters")

word_lengths = [len(w) for w in words]
print(f"\n🔢 Word length sequence: {word_lengths}")
print(f"   As string: {''.join([str(l) for l in word_lengths])}")

# ============================================================================
# ANALYSIS 5: Punctuation Patterns
# ============================================================================
print("\n" + "=" * 80)
print("📌 ANALYSIS 5: PUNCTUATION")
print("=" * 80)

punctuation = re.findall(r'[.,!?;:]', notes_clean)
print(f"\n📝 Punctuation marks: {punctuation}")
print(f"   Count: {len(punctuation)}")

# ============================================================================
# PART 2: footage_index.csv - FULL ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("📄 PART 2: footage_index.csv - COMPLETE ANALYSIS")
print("=" * 80)

csv_file = os.path.join(folder_path, "footage_index.csv")

with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
    csv_raw = f.read()

print("\n📝 RAW CONTENT (first 500 chars):")
print(csv_raw[:500])
print("\n" + "-" * 80)

# Clean RTF
csv_clean = re.sub(r'\\[a-z]+\d*\s?', '', csv_raw)
csv_clean = re.sub(r'[{}]', '', csv_clean)
csv_clean = csv_clean.strip()

print("\n📝 CLEANED CONTENT:")
print(csv_clean)
print("\n" + "-" * 80)

# Parse CSV
lines_csv = [line.strip() for line in csv_clean.split('\n') if line.strip()]

print(f"\n📊 STATISTICS:")
print(f"   Total lines: {len(lines_csv)}")
print(f"   Header: {lines_csv[0] if lines_csv else 'N/A'}")
print(f"   Data rows: {len(lines_csv) - 1}")

# ============================================================================
# CSV ANALYSIS 1: Notes Column
# ============================================================================
print("\n" + "=" * 80)
print("📋 CSV ANALYSIS 1: NOTES COLUMN")
print("=" * 80)

# Extract notes
notes_list = []
for i, line in enumerate(lines_csv[1:], 1):  # Skip header
    parts = line.split(',')
    if len(parts) >= 4:
        note = parts[3].strip().strip('"')
        notes_list.append(note)
        print(f"   Frame {i:2d}: {note}")

# First letters of notes
notes_first = ''.join([n[0] for n in notes_list if n])
print(f"\n🔤 First letters of all notes: {notes_first}")
print(f"   Length: {len(notes_first)}")

# Last letters of notes
notes_last = ''.join([n[-1] for n in notes_list if n])
print(f"🔤 Last letters of all notes: {notes_last}")

# ============================================================================
# CSV ANALYSIS 2: Frame Numbers
# ============================================================================
print("\n" + "=" * 80)
print("🔢 CSV ANALYSIS 2: FRAME NUMBERS")
print("=" * 80)

frame_numbers = list(range(1, 24))  # Frames 1-23
print(f"\n📊 Frame numbers: {frame_numbers}")
print(f"   Total frames: {len(frame_numbers)}")
print(f"   Sum: {sum(frame_numbers)}")

# Available frames (8, 12, 15)
available = [8, 12, 15]
print(f"\n📸 Available frames: {available}")
print(f"   Sum: {sum(available)}")

# Missing frames
missing = [i for i in frame_numbers if i not in available]
print(f"\n❌ Missing frames: {missing}")
print(f"   Count: {len(missing)}")

# ============================================================================
# CSV ANALYSIS 3: Special Frames
# ============================================================================
print("\n" + "=" * 80)
print("⭐ CSV ANALYSIS 3: SPECIAL FRAMES")
print("=" * 80)

# Frame 15 is special
print(f"\n📸 Frame 15 note: '{notes_list[14] if len(notes_list) > 14 else 'N/A'}'")
print(f"   → This is the only frame with 'Warning'")
print(f"   → Contains hidden Google Docs link in XMP metadata")

# Check for other special words
special_keywords = ['warning', 'creature', 'appears', 'static', 'shadows']
print(f"\n🔍 Keyword frequency in notes:")
for keyword in special_keywords:
    count = sum(1 for note in notes_list if keyword.lower() in note.lower())
    print(f"   '{keyword}': {count} times")

# ============================================================================
# COMBINED ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("🔗 COMBINED ANALYSIS")
print("=" * 80)

# Combine first letters
combined_first = first_letters + notes_first
print(f"\n🔤 Combined first letters (notes + CSV):")
print(f"   incident_notes: {first_letters}")
print(f"   footage_index:  {notes_first}")
print(f"   Combined:       {combined_first}")
print(f"   Length:         {len(combined_first)}")

# ============================================================================
# PASSWORD GENERATION
# ============================================================================
print("\n" + "=" * 80)
print("🔑 PASSWORD CANDIDATES FROM TEXT ANALYSIS")
print("=" * 80)

password_candidates = []

# From incident_notes.txt
password_candidates.extend([
    first_letters,
    first_letters.lower(),
    last_letters,
    last_letters.lower(),
    word_first_letters,
    word_first_letters.lower(),
    ''.join([str(l) for l in word_lengths]),  # Word lengths as number
])

# From footage_index.csv
password_candidates.extend([
    notes_first,
    notes_first.lower(),
    notes_last,
    notes_last.lower(),
    notes_first[:12],  # First 12 chars (DENWAKESCODE length)
    notes_first.lower()[:12],
])

# Combined
password_candidates.extend([
    combined_first,
    combined_first.lower(),
])

# Specific words from notes
password_candidates.extend([
    "waiting",
    "Waiting",
    "WAITING",
    "lightstoobright",
    "LightsTooB right",
    "LIGHTSTOOBRIGHT",
    "shadowsmoved",
    "ShadowsMoved",
    "SHADOWSMOVED",
    "beforethesound",
    "BeforeTheSound",
    "BEFORETHESOUND",
    "donotfollow",
    "DoNotFollow",
    "DONOTFOLLOW",
    "roadafterdark",
    "RoadAfterDark",
    "ROADAFTERDARK",
])

# Remove duplicates and empty
password_candidates = [p for p in password_candidates if p and len(p) > 2]
password_candidates = list(dict.fromkeys(password_candidates))

print(f"\nGenerated {len(password_candidates)} password candidates:")
for i, pwd in enumerate(password_candidates, 1):
    if len(pwd) <= 30:  # Only show reasonable length passwords
        print(f"  {i:2d}. {pwd}")

# ============================================================================
# TRY PASSWORDS
# ============================================================================
print("\n" + "=" * 80)
print("🔓 TRYING ALL PASSWORDS ON F89E9HWEFLKJ32.zip")
print("=" * 80)

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(password_candidates, 1):
    if len(password) > 30:  # Skip very long passwords
        continue
    print(f"  #{i:2d}. Trying '{password}'...", end=' ')
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"✅✅✅ SUCCESS! ✅✅✅")
            print(f"\n" + "=" * 80)
            print("🎉🎉🎉 PASSWORD FOUND! 🎉🎉🎉")
            print("=" * 80)
            print(f"\n🔑 Password: '{password}'")
            print(f"📖 Source: Text file analysis")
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
    print(f"\n\n❌ Tried {len([p for p in password_candidates if len(p) <= 30])} passwords - none worked")

print("\n" + "=" * 80)
print("💡 SUMMARY")
print("=" * 80)
print(f"""
incident_notes.txt analysis:
- Lines: {len(lines)}
- First letters: {first_letters}
- Word first letters: {word_first_letters}
- Word lengths: {''.join([str(l) for l in word_lengths])}

footage_index.csv analysis:
- Total frames: 23
- Notes first letters: {notes_first}
- Special frame: 15 (contains hidden Google Docs link)

Password attempts: {len([p for p in password_candidates if len(p) <= 30])}
Result: {'✅ FOUND!' if success else '❌ Not found'}

{'''
Conclusion:
The text files don't contain the ZIP password.
The password must be in:
1. Google Drive folder description
2. Another file in the folder
3. Given by professor
''' if not success else ''}
""")

print("\n" + "=" * 80)

