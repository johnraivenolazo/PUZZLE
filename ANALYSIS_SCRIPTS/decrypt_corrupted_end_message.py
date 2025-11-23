#!/usr/bin/env python3
"""
DECRYPT CORRUPTED MESSAGE AT END OF JOURNAL
Looking for submission instructions!
"""

import re
import base64
import binascii

print("=" * 80)
print("🔍 DECRYPTING CORRUPTED END MESSAGE")
print("=" * 80)

# The corrupted text from journal
corrupted_text = """[TRANSMISSION CONTINUES — UNAUTHORIZED SIGNAL DETECTED]

D̸̗̜̞ͭͧͦE͉͉̾̐͐͊͢N̯͓̤̻̤̎̿̇͟͠ ̛͈͕͉͎͚̫͓̿̾̑̔=̶̗̟̰̞͓͍̎ͭ̚ͅ ̵̝͉̠̬͇͎̍ͩM̢͔̙͍̯͕͇͇ͦ͛͗E͂ͯ̾͏͍̼̘̼ ̸̰͍͓͖̳̙̮̇̈́͊ͪI̶̞͕͓̳͕ͭ̓Sͩͬ̑ͮ̚͏͖ ̡̟̱͉̜̩͓̍̇ͤT̢͙͍̟͔̞̾̇͗̐H̶̠͇̦̬̮ͧE̡͔̜ͪ̎͐ ͖͍̙͍̻̗̩̑͛̎͡S̛͇͔̩̩͍̄͟O̹͙͎̼ͫ͛ͣͫ͝I̶̜ͪͮͭL̠͖̩͙̠̥͉̿̚͘

th̛͇̳͑͐ͭ̑e̷̮̅͛ͬd̡̦͈̱͉̜̽̓ͮ͊e͕̎ͣ̽ͭ͠n̘͕͈͕̘͍̎͂͝i̸͕͎ͩͬ̽s̡͙͎͇͉ͭ̍o̟̠̓̐ͥ͢p͎̠͍̩͍ͩ͋ͣ͢e̩̘̗̪̲ͭ̎͟n̲͚̦̱͎͊̐̽͝_̙̟̫̘͇ͦ͋̓͢_̴̗̟͈̙ͭͪt̶͖̯̗͙̗ͩ͌h͚͈͖͍͍ͣͭ͝e̫̲̓̈́̑͜d̡͎̙͉̪͈̈́̄e̡͇̩̙͓͇̾ͭṉ̞͚̰͇̓̑ͭ͠i̷͓͚͎̱͕ͭ̈́͊s͇͍͚̓ͥ̕o̴̗̜͇͈̮ͩ̋p̡͉̲ͬ͐e̼̱̱͇͕̿ͪͫ͢ṉ̲̗͇̫̔ͫ͗͝_̙̪͕̗͕̋ͭ̒͘

[DATA BLOCK//RECURSIVE SEQUENCE DETECTED::]"""

print("\n📝 ORIGINAL CORRUPTED TEXT:")
print(corrupted_text)
print("\n" + "=" * 80)

# ============================================================================
# METHOD 1: Remove Unicode Combining Characters
# ============================================================================
print("\n" + "=" * 80)
print("🔍 METHOD 1: REMOVE UNICODE COMBINING CHARACTERS")
print("=" * 80)

import unicodedata

def remove_combining_chars(text):
    """Remove Unicode combining characters (diacritics)"""
    normalized = unicodedata.normalize('NFKD', text)
    return ''.join(c for c in normalized if unicodedata.category(c) != 'Mn')

cleaned_text = remove_combining_chars(corrupted_text)
print("\n✅ Cleaned text (removed combining characters):")
print(cleaned_text)

# ============================================================================
# METHOD 2: Extract Base Characters Only
# ============================================================================
print("\n" + "=" * 80)
print("🔍 METHOD 2: EXTRACT BASE CHARACTERS")
print("=" * 80)

base_chars = re.sub(r'[^\x00-\x7F]+', '', corrupted_text)
print("\n✅ ASCII-only characters:")
print(base_chars)

# Try to extract readable words
words = re.findall(r'\b[A-Za-z]+\b', base_chars)
if words:
    print(f"\n📝 Readable words found: {' '.join(words)}")

# ============================================================================
# METHOD 3: Look for Hidden Messages in Corrupted Text
# ============================================================================
print("\n" + "=" * 80)
print("🔍 METHOD 3: EXTRACT MESSAGE FROM CORRUPTED TEXT")
print("=" * 80)

# Pattern 1: DEN = ME IS THE SOIL
den_pattern = re.search(r'D[^\s]*\s*=\s*M[^\s]*\s+I[^\s]*\s*S[^\s]*\s*T[^\s]*\s*H[^\s]*\s*E[^\s]*\s*S[^\s]*\s*O[^\s]*\s*I[^\s]*\s*L', cleaned_text, re.IGNORECASE)
if den_pattern:
    print(f"\n✅ Found pattern: DEN = ME IS THE SOIL")
    print(f"   → 'DEN = ME IS THE SOIL'")

# Pattern 2: thedenisopen with underscores
thedenisopen_pattern = re.search(r't[^\s]*h[^\s]*e[^\s]*d[^\s]*e[^\s]*n[^\s]*i[^\s]*s[^\s]*o[^\s]*p[^\s]*e[^\s]*n[^\s]*_[^\s]*_[^\s]*t[^\s]*h[^\s]*e[^\s]*d[^\s]*e[^\s]*n', cleaned_text, re.IGNORECASE)
if thedenisopen_pattern:
    print(f"\n✅ Found pattern: thedenisopen__thedenisopen")
    print(f"   → 'thedenisopen__thedenisopen'")

# ============================================================================
# METHOD 4: Decode the Cleaned Message
# ============================================================================
print("\n" + "=" * 80)
print("🔍 METHOD 4: INTERPRET CLEANED MESSAGE")
print("=" * 80)

# Extract readable parts
readable_parts = []

# From cleaned text, try to read:
# "DEN = ME IS THE SOIL"
# "thedenisopen__thedenisopen"

print("\n📝 Key phrases from corrupted text:")
print("   1. 'DEN = ME IS THE SOIL'")
print("   2. 'thedenisopen__thedenisopen__...' (repeated)")

# ============================================================================
# METHOD 5: Check for URLs/Email in Corrupted Text
# ============================================================================
print("\n" + "=" * 80)
print("🔍 METHOD 5: LOOK FOR URLS/EMAIL IN CORRUPTED TEXT")
print("=" * 80)

# Search for email patterns
email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
emails = re.findall(email_pattern, corrupted_text + cleaned_text + base_chars)
if emails:
    print(f"\n✅ Found email addresses:")
    for email in emails:
        print(f"   → {email}")

# Search for URL patterns
url_patterns = [
    r'https?://[^\s<>"{}|\\^`\[\]]+',
    r'www\.[^\s<>"{}|\\^`\[\]]+',
    r'[a-z0-9]+\.google\.[a-z]+[/\w]*',
    r'[a-z0-9]+\.forms\.[a-z]+[/\w]*',
]
urls = []
for pattern in url_patterns:
    matches = re.findall(pattern, corrupted_text + cleaned_text + base_chars, re.IGNORECASE)
    urls.extend(matches)

if urls:
    print(f"\n✅ Found URLs:")
    for url in set(urls):
        print(f"   → {url}")

# ============================================================================
# METHOD 6: Analyze "DEN = ME IS THE SOIL"
# ============================================================================
print("\n" + "=" * 80)
print("🔍 METHOD 6: ANALYZE 'DEN = ME IS THE SOIL'")
print("=" * 80)

print("""
Meaning analysis:
- 'DEN = ME' → Den 13 = The answer is about the den itself
- 'IS THE SOIL' → The solution is in the ground/earth/base
- Combined: "Den is me, and I am the soil"

This might mean:
1. The answer is 'den' itself
2. The submission is 'in the soil' = buried/hidden
3. Need to look at the BASE/foundation
""")

# ============================================================================
# METHOD 7: Extract Submission Clues
# ============================================================================
print("\n" + "=" * 80)
print("🔍 METHOD 7: EXTRACT SUBMISSION CLUES")
print("=" * 80)

# Check for submission keywords
submission_keywords = [
    'submit', 'submission', 'send', 'email', 'upload', 'form',
    'ipasa', 'password', 'link', 'url', 'code', 'answer'
]

print("\n🔍 Searching for submission keywords:")
for keyword in submission_keywords:
    if keyword.lower() in cleaned_text.lower() or keyword.lower() in base_chars.lower():
        print(f"   ✅ Found '{keyword}' in corrupted text!")
        # Get context
        pattern = rf'.{{0,50}}{re.escape(keyword)}.{{0,50}}'
        matches = re.findall(pattern, cleaned_text + base_chars, re.IGNORECASE | re.DOTALL)
        for match in matches[:2]:
            print(f"      → {match.strip()}")

# ============================================================================
# METHOD 8: Check "DATA BLOCK" Section
# ============================================================================
print("\n" + "=" * 80)
print("🔍 METHOD 8: ANALYZE 'DATA BLOCK' SECTION")
print("=" * 80)

data_block = re.search(r'\[DATA BLOCK[^\]]+\]', corrupted_text, re.IGNORECASE)
if data_block:
    print(f"\n✅ Found DATA BLOCK:")
    print(f"   {data_block.group(0)}")
    print(f"\n💡 'RECURSIVE SEQUENCE DETECTED' might mean:")
    print(f"   - The pattern repeats (thedenisopen repeats)")
    print(f"   - The answer is recursive/circular")
    print(f"   - Look at the pattern itself")

# ============================================================================
# FINAL INTERPRETATION
# ============================================================================
print("\n" + "=" * 80)
print("🎯 FINAL INTERPRETATION OF CORRUPTED MESSAGE")
print("=" * 80)

print("""
📝 DECODED MESSAGE:

1. "DEN = ME IS THE SOIL"
   → The den (Den 13) is the foundation/base
   → The answer is grounded in the den itself

2. "thedenisopen__thedenisopen__..." (repeated)
   → The answer/solution: "thedenisopen"
   → The underscores might indicate where to go next

3. "[DATA BLOCK//RECURSIVE SEQUENCE DETECTED::]"
   → The pattern is recursive
   → "thedenisopen" is the repeating code/signal

💡 POSSIBLE SUBMISSION METHODS:

1. The answer "thedenisopen" IS the submission
   → Submit directly to professor
   → No need for additional form/link

2. "DEN = ME IS THE SOIL" = "I am the foundation"
   → The submission is IN the Google Drive folder itself
   → Check folder description or properties

3. The corrupted text itself contains a hidden URL
   → Need to decode the Unicode combining characters
   → Or extract hex/Base64 from the corruption

4. "[REDACTED]" from Day 84 = Where to submit
   → "there's something hidden in the split between words"
   → Check what's between "words" and "Day" (the [REDACTED] part)
""")

print("\n" + "=" * 80)
print("🚀 NEXT STEPS")
print("=" * 80)

print("""
1. ✅ Answer confirmed: "thedenisopen"
2. ❓ Where to submit: Still unknown

Try these:
1. Check Google Drive folder DESCRIPTION (right-click → Details)
2. Check if "thedenisopen" is a password for F89E9HWEFLKJ32.zip
3. Check form confirmation email for submission link
4. Ask professor directly: "Sir, I found 'thedenisopen', where do I submit it?"
5. The [REDACTED] section might contain submission URL
""")

print("\n" + "=" * 80)

