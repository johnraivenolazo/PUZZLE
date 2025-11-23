#!/usr/bin/env python3
"""
Analyze BRN_OBS47_Journal_Kessler for clues and submission instructions
"""

import re

with open("BRN_OBS47_Journal_Kessler_EXTRACTED.txt", 'r', encoding='utf-8') as f:
    content = f.read()

print("=" * 70)
print("ANALYZING JOURNAL FOR CLUES AND INSTRUCTIONS")
print("=" * 70)

# Key phrases found
print("\n" + "=" * 70)
print("KEY PHRASES FOUND:")
print("=" * 70)

# Find "thedenisopen" variations
theden_patterns = re.findall(r'thedenisopen[_\s]*', content, re.IGNORECASE)
if theden_patterns:
    print("\n⚠️  'thedenisopen' found:")
    for pattern in set(theden_patterns[:10]):
        print(f"  {pattern}")

# Find [REDACTED] section
redacted_match = re.search(r'\[REDACTED\].*?\)', content, re.DOTALL)
if redacted_match:
    print("\n⚠️  [REDACTED] section found:")
    print(f"  {redacted_match.group()[:200]}...")

# Find "Den 13" references
den13_matches = re.findall(r'Den\s*13', content, re.IGNORECASE)
if den13_matches:
    print("\n⚠️  'Den 13' references:")
    print(f"  Found {len(den13_matches)} times")
    print("  This connects to the spreadsheet!")

# Find coordinates/patterns
coordinate_patterns = re.findall(r'[A-Z]-\d+', content)
if coordinate_patterns:
    print("\n⚠️  Coordinate patterns:")
    for coord in set(coordinate_patterns[:10]):
        print(f"  {coord}")

# Find "Sector B-12" or similar
sector_patterns = re.findall(r'Sector\s+[A-Z]-\d+', content, re.IGNORECASE)
if sector_patterns:
    print("\n⚠️  Sector references:")
    for sector in set(sector_patterns):
        print(f"  {sector}")

# Check for submission instructions
print("\n" + "=" * 70)
print("SEARCHING FOR SUBMISSION INSTRUCTIONS:")
print("=" * 70)

instruction_keywords = ['submit', 'send', 'email', 'form', 'link', 'url', 'http', 'instruction', 'complete', 'finish']
for keyword in instruction_keywords:
    matches = re.findall(rf'.{{0,100}}{keyword}.{{0,100}}', content, re.IGNORECASE)
    if matches:
        print(f"\n⚠️  Found '{keyword}':")
        for match in matches[:2]:
            print(f"  {match.strip()}")

# Extract clean "thedenisopen" phrase
print("\n" + "=" * 70)
print("CLEAN PHRASE EXTRACTION:")
print("=" * 70)

# The phrase appears as: "thedenisopen" or "thedenisopen__" or "the den is open"
clean_phrase = "thedenisopen"
print(f"\nKey phrase: {clean_phrase}")
print(f"With spaces: the den is open")
print(f"With underscores: thedenisopen__")

# Check if this might be a password or code
print("\n" + "=" * 70)
print("POSSIBLE CODES/PASSWORDS:")
print("=" * 70)
print(f"1. thedenisopen")
print(f"2. thedenisopen__")
print(f"3. the den is open")
print(f"4. Den 13")
print(f"5. Sector B-12")

# Check for hidden text in corrupted sections
print("\n" + "=" * 70)
print("CHECKING CORRUPTED SECTIONS FOR HIDDEN TEXT:")
print("=" * 70)

# The corrupted text has special characters, but we can see patterns
corrupted_sections = re.findall(r'[Dd][Ee][Nn].{0,50}[Ii][Ss].{0,50}[Oo][Pp][Ee][Nn]', content)
if corrupted_sections:
    print("\n⚠️  Found 'DEN IS OPEN' in corrupted text:")
    for section in corrupted_sections[:3]:
        # Clean it
        cleaned = re.sub(r'[^\w\s]', '', section)
        print(f"  {cleaned}")

print("\n" + "=" * 70)
print("SUMMARY:")
print("=" * 70)
print("""
Key Findings:
1. Phrase: "thedenisopen" (the den is open) - appears multiple times
2. Den 13 mentioned - connects to spreadsheet
3. Sector B-12, Bearden Ridge - location clues
4. [REDACTED] section - might contain hidden clue
5. Corrupted text sections - might hide additional clues

Possible next steps:
- "thedenisopen" might be a password or code
- Check if there's a form or link related to "Den 13"
- The [REDACTED] section might contain submission instructions
""")

print("=" * 70)




