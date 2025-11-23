#!/usr/bin/env python3
"""
EXTRACT SUBMISSION INSTRUCTIONS FROM JOURNAL
Check [REDACTED] section, corrupted text, and all patterns
"""

import re

print("=" * 70)
print("EXTRACTING SUBMISSION INSTRUCTIONS FROM JOURNAL")
print("=" * 70)

with open("BRN_OBS47_Journal_Kessler_EXTRACTED.txt", 'r', encoding='utf-8') as f:
    journal = f.read()

# Method 1: Extract text between specific words
print("\n" + "=" * 70)
print("METHOD 1: Extract text BETWEEN key words")
print("=" * 70)

# The journal says "there's something hidden in the split between words"
# Maybe extract letters BETWEEN words?

# Extract between "hidden" and "REDACTED"
between_patterns = [
    (r'hidden.{0,50}(.+?).{0,50}\[REDACTED\]', 'hidden and REDACTED'),
    (r'split.{0,50}(.+?).{0,50}words', 'split and words'),
    (r'thedenisopen.{0,100}(.+?).{0,100}thedenisopen', 'between thedenisopen occurrences'),
    (r'instruction.{0,200}', 'instruction context'),
    (r'submit.{0,200}', 'submit context'),
    (r'how.{0,200}', 'how context'),
    (r'where.{0,200}', 'where context'),
]

for pattern, desc in between_patterns:
    matches = re.findall(pattern, journal, re.IGNORECASE | re.DOTALL)
    if matches:
        print(f"\n⚠️  Text between '{desc}':")
        for match in matches[:3]:
            cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', match)
            cleaned = ' '.join(cleaned.split())
            if len(cleaned.strip()) > 10:
                print(f"  {cleaned[:300]}...")

# Method 2: Extract first letters of words around [REDACTED]
print("\n" + "=" * 70)
print("METHOD 2: Extract first letters around [REDACTED]")
print("=" * 70)

redacted_context = re.search(r'(.{0,200})\[REDACTED\](.{0,200})', journal, re.DOTALL | re.IGNORECASE)
if redacted_context:
    before = redacted_context.group(1)
    after = redacted_context.group(2)
    
    words_before = re.findall(r'\b\w+\b', before)
    words_after = re.findall(r'\b\w+\b', after)
    
    # Try different combinations
    print("\nFirst letters of words:")
    print(f"  Last 10 words before: {words_before[-10:]}")
    print(f"  First 10 words after: {words_after[:10]}")
    
    # Extract first letters
    first_letters_before = ''.join([w[0].upper() for w in words_before[-10:] if len(w) > 0])
    first_letters_after = ''.join([w[0].upper() for w in words_after[:10] if len(w) > 0])
    
    print(f"\n  First letters (last 10 before): {first_letters_before}")
    print(f"  First letters (first 10 after): {first_letters_after}")
    print(f"  Combined: {first_letters_before + first_letters_after}")
    
    # Maybe it forms a URL or code?
    combined = first_letters_before + first_letters_after
    if len(combined) > 10:
        print(f"\n  Could this be a code? {combined}")

# Method 3: Check corrupted text sections for readable instructions
print("\n" + "=" * 70)
print("METHOD 3: Extract from corrupted text sections")
print("=" * 70)

# The corrupted sections have special characters
corrupted_sections = re.findall(r'\[TRANSMISSION.*?\]', journal, re.DOTALL | re.IGNORECASE)
if corrupted_sections:
    print("\n⚠️  Corrupted [TRANSMISSION] sections:")
    for section in corrupted_sections:
        # Try to extract readable parts
        readable = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', section)
        readable = ' '.join(readable.split())
        print(f"  {readable[:400]}...")
        
        # Check if it contains submission keywords
        if any(word in readable.lower() for word in ['submit', 'send', 'form', 'email', 'link']):
            print(f"    ⚠️  CONTAINS SUBMISSION KEYWORDS!")

# Method 4: Check if "thedenisopen" itself contains instructions
print("\n" + "=" * 70)
print("METHOD 4: Analyze 'thedenisopen' phrase")
print("=" * 70)

print("""
"thedenisopen" = "the den is open"

Possible interpretations:
1. "The den is open" = The submission form/den is now open
2. Submit through the "den" = Maybe Den 13 sheet?
3. "Open" = Submit to an open form
4. Maybe it's telling you WHERE to submit (through the den/form)?

The instruction might be: Submit "thedenisopen" to show the den is open!
""")

# Method 5: Check journal ending for instructions
print("\n" + "=" * 70)
print("METHOD 5: Check journal ending")
print("=" * 70)

# Last 500 characters might have instructions
last_part = journal[-500:]
print("\nLast 500 characters of journal:")
readable_last = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)\[\]]', ' ', last_part)
readable_last = ' '.join(readable_last.split())
print(f"  {readable_last}")

# Check for submission keywords in last part
if any(word in readable_last.lower() for word in ['submit', 'send', 'form', 'email', 'instruction']):
    print("\n⚠️  SUBMISSION KEYWORDS IN JOURNAL ENDING!")

print("\n" + "=" * 70)
print("FINAL ANALYSIS")
print("=" * 70)

print("""
Based on comprehensive search:

FOUND:
1. ✓ Google Docs link in XMP: https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit?usp=sharing
2. ✓ Final code: "thedenisopen"
3. ✓ Password: ROAD6120

MISSING:
- Explicit submission instructions

MOST LIKELY:
- Submit "thedenisopen" to the form (Campus Experience Feedback Survey)
- Put it in "Which campus facility" field or "If you could improve ONE aspect" field
- They'll see it in form responses and know it's solved!

ALTERNATIVE:
- Check the Google Docs document again - maybe it has submission instructions we missed
- Or submit via email to sir
""")

print("=" * 70)




