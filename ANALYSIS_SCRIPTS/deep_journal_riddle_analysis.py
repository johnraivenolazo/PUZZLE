#!/usr/bin/env python3
"""
DEEP RIDDLE & HIDDEN MEANING ANALYSIS
Analyze the journal for ALL possible clues for ZIP password
"""

import re
import zipfile
import os

journal_text = open("BRN_OBS47_Journal_Kessler_EXTRACTED.txt", "r", encoding="utf-8").read()

print("=" * 80)
print("🔍 DEEP JOURNAL RIDDLE & HIDDEN MEANING ANALYSIS")
print("=" * 80)

# ============================================================================
# ANALYSIS 1: NUMBERS IN JOURNAL
# ============================================================================
print("\n" + "=" * 80)
print("📊 ANALYSIS 1: ALL NUMBERS IN JOURNAL")
print("=" * 80)

numbers = re.findall(r'\b\d+\b', journal_text)
unique_numbers = sorted(set(numbers), key=lambda x: int(x))
print(f"\nUnique numbers found: {len(unique_numbers)}")
print(f"Numbers: {', '.join(unique_numbers)}")

# Special number patterns
print("\n🔢 Special Number Patterns:")
print(f"  - Day numbers: {[n for n in unique_numbers if 'Day ' + n in journal_text]}")
print(f"  - Other numbers: {[n for n in unique_numbers if 'Day ' + n not in journal_text]}")

# ============================================================================
# ANALYSIS 2: CAPITALIZED WORDS (Unusual Emphasis)
# ============================================================================
print("\n" + "=" * 80)
print("🔠 ANALYSIS 2: CAPITALIZED/EMPHASIZED WORDS")
print("=" * 80)

# Find words in ALL CAPS (excluding common words)
all_caps = re.findall(r'\b[A-Z]{2,}\b', journal_text)
common_caps = {'TRANSMISSION', 'UNAUTHORIZED', 'SIGNAL', 'DETECTED', 'DEN', 'DATA', 'BLOCK', 'RECURSIVE', 'SEQUENCE', 'BEGIN', 'TRANSCRIPT', 'REDACTED', 'ME', 'IS', 'THE', 'SOIL'}
unusual_caps = [w for w in set(all_caps) if w not in common_caps]

print(f"\nUnusual ALL CAPS words: {unusual_caps}")

# ============================================================================
# ANALYSIS 3: FIRST LETTERS OF EACH DAY
# ============================================================================
print("\n" + "=" * 80)
print("🔤 ANALYSIS 3: FIRST LETTERS OF EACH DAY ENTRY")
print("=" * 80)

days = re.findall(r'Day \d+\s+(.)', journal_text)
first_letters = ''.join(days)
print(f"\nFirst letters of each day: {first_letters}")
print(f"Lowercase: {first_letters.lower()}")

# ============================================================================
# ANALYSIS 4: QUOTED/BRACKETED TEXT
# ============================================================================
print("\n" + "=" * 80)
print("📝 ANALYSIS 4: QUOTED & BRACKETED TEXT")
print("=" * 80)

# Text in quotes
quotes = re.findall(r'"([^"]+)"', journal_text)
print(f"\nQuoted text ({len(quotes)} found):")
for i, q in enumerate(quotes, 1):
    print(f"  {i}. \"{q}\"")

# Text in brackets/parentheses
brackets = re.findall(r'\[([^\]]+)\]', journal_text)
print(f"\nBracketed text [{len(brackets)} found]:")
for i, b in enumerate(brackets, 1):
    print(f"  {i}. [{b}]")

parens = re.findall(r'\(([^)]+)\)', journal_text)
print(f"\nParenthesized text ({len(parens)} found):")
for i, p in enumerate(parens, 1):
    print(f"  {i}. ({p})")

# ============================================================================
# ANALYSIS 5: REPEATED WORDS/PHRASES
# ============================================================================
print("\n" + "=" * 80)
print("🔁 ANALYSIS 5: REPEATED WORDS & PHRASES")
print("=" * 80)

# Find words repeated 3+ times in a row
repeated = re.findall(r'\b(\w+)\s+\1\s+\1', journal_text.lower())
print(f"\nWords repeated 3+ times: {set(repeated)}")

# thedenisopen variations
thedenisopen_count = journal_text.lower().count('thedenisopen')
print(f"\n'thedenisopen' appears: {thedenisopen_count} times")

# ============================================================================
# ANALYSIS 6: SPECIAL SYMBOLS & PATTERNS
# ============================================================================
print("\n" + "=" * 80)
print("🔣 ANALYSIS 6: SPECIAL SYMBOLS & PATTERNS")
print("=" * 80)

# Underscores
underscores = re.findall(r'_+', journal_text)
print(f"\nUnderscore patterns: {set(underscores)}")
print(f"  Count: {len(underscores)}")

# Double underscores
double_under = journal_text.count('__')
print(f"\nDouble underscores '__': {double_under} times")

# ============================================================================
# ANALYSIS 7: HIDDEN MESSAGES IN [REDACTED] SECTION
# ============================================================================
print("\n" + "=" * 80)
print("🕵️ ANALYSIS 7: [REDACTED] SECTION CONTEXT")
print("=" * 80)

redacted_match = re.search(r'(.{200})\[REDACTED\](.{200})', journal_text, re.DOTALL)
if redacted_match:
    before = redacted_match.group(1).strip()
    after = redacted_match.group(2).strip()
    
    print("\n📖 Text BEFORE [REDACTED]:")
    print(f"  ...{before[-100:]}")
    
    print("\n📖 Text AFTER [REDACTED]:")
    print(f"  {after[:100]}...")
    
    # Extract words around [REDACTED]
    words_before = re.findall(r'\b\w+\b', before)[-10:]
    words_after = re.findall(r'\b\w+\b', after)[:10]
    
    print("\n🔤 Last 10 words before: " + ' '.join(words_before))
    print("🔤 First 10 words after: " + ' '.join(words_after))
    
    # "split between words" clue
    print("\n💡 'Split between words' analysis:")
    print(f"  Last word before: '{words_before[-1]}'")
    print(f"  First word after: '{words_after[0]}'")
    print(f"  Combined: '{words_before[-1]}{words_after[0]}'")
    print(f"  With space: '{words_before[-1]} {words_after[0]}'")

# ============================================================================
# ANALYSIS 8: AUTHOR & LOCATION CODES
# ============================================================================
print("\n" + "=" * 80)
print("👤 ANALYSIS 8: AUTHOR & LOCATION CODES")
print("=" * 80)

# Extract metadata
author_match = re.search(r'Compiled by:\s+(.+)', journal_text)
location_match = re.search(r'Location:\s+(.+)', journal_text)

if author_match:
    author = author_match.group(1).strip()
    print(f"\nAuthor: {author}")
    
    # Extract initials
    initials = ''.join([w[0] for w in author.split() if w])
    print(f"  Initials: {initials}")
    
    # Extract last name
    last_name = author.split()[-1] if author.split() else ""
    print(f"  Last name: {last_name}")

if location_match:
    location = location_match.group(1).strip()
    print(f"\nLocation: {location}")
    
    # Extract codes
    sector = re.search(r'Sector ([A-Z0-9-]+)', location)
    if sector:
        print(f"  Sector code: {sector.group(1)}")

# ============================================================================
# ANALYSIS 9: SPECIAL DAY ENTRIES
# ============================================================================
print("\n" + "=" * 80)
print("📅 ANALYSIS 9: SPECIAL DAY ENTRIES")
print("=" * 80)

# Day 84 - mentions [REDACTED]
day_84 = re.search(r'Day 84(.+?)(?=Day \d+|$)', journal_text, re.DOTALL)
if day_84:
    print("\n📌 Day 84 (mentions [REDACTED]):")
    print(day_84.group(1).strip()[:200] + "...")

# Day 67 - mentions thedenisopen
day_67 = re.search(r'Day 67(.+?)(?=Day \d+|$)', journal_text, re.DOTALL)
if day_67:
    print("\n📌 Day 67 (first mention of thedenisopen):")
    print(day_67.group(1).strip()[:200] + "...")

# ============================================================================
# ANALYSIS 10: GENERATE PASSWORD CANDIDATES
# ============================================================================
print("\n" + "=" * 80)
print("🔑 ANALYSIS 10: PASSWORD CANDIDATES FROM RIDDLES")
print("=" * 80)

password_candidates = []

# From numbers
password_candidates.extend([
    "39",  # thirty-nine days
    "47",  # Day 47
    "13",  # Den 13
    "3913",  # 39 + 13
    "4713",  # 47 + 13
    "Den13",
    "den13",
    "DEN13",
])

# From author
password_candidates.extend([
    "Kessler",
    "kessler",
    "KESSLER",
    "HKessler",
    "hkessler",
    "DrKessler",
    "drkessler",
])

# From location
password_candidates.extend([
    "B12",
    "b12",
    "B-12",
    "SectorB12",
    "sectorb12",
    "BeardenRidge",
    "beardenridge",
])

# From special phrases
password_candidates.extend([
    "splitbetweenwords",
    "thingshidden",
    "thedenisopen__",
    "__thedenisopen",
    "thedenisopen__the",
])

# From corrupted text patterns
password_candidates.extend([
    "DENISMEISTHESOIL",
    "denismeisthesoil",
    "DenIsMeIsTheSoil",
])

# From folder context (Watts J)
password_candidates.extend([
    "WattsJ",
    "wattsj",
    "WATTSJ",
    "JWatts",
    "jwatts",
])

# Remove duplicates
password_candidates = list(dict.fromkeys(password_candidates))

print(f"\nGenerated {len(password_candidates)} password candidates:")
for i, pwd in enumerate(password_candidates, 1):
    print(f"  {i:2d}. {pwd}")

# ============================================================================
# TRY ALL PASSWORD CANDIDATES
# ============================================================================
print("\n" + "=" * 80)
print("🔓 TRYING ALL PASSWORD CANDIDATES")
print("=" * 80)

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(password_candidates, 1):
    print(f"  Trying #{i:2d}: '{password}'...", end=' ')
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"✅✅✅ SUCCESS! ✅✅✅")
            print(f"\n" + "=" * 80)
            print("✅✅✅ PASSWORD FOUND! ✅✅✅")
            print("=" * 80)
            print(f"\nPassword: '{password}'")
            print(f"Source: Journal riddle analysis")
            success = True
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
    print(f"\n❌ Tried all {len(password_candidates)} riddle-based passwords - none worked")
    
    print("\n" + "=" * 80)
    print("💡 NEXT STEPS")
    print("=" * 80)
    print("""
The password is NOT in the journal content itself.

It MUST be in:
1. ✅ Google Drive folder description (CHECK THIS!)
2. ✅ Another file in the Google Drive folder
3. ✅ Given separately by professor

Please check the Google Drive folder for:
- Folder description
- Other files (README.txt, password.txt, etc.)
""")

print("\n" + "=" * 80)




