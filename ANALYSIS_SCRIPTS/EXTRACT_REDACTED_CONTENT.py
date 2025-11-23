#!/usr/bin/env python3
"""
EXTRACT [REDACTED] CONTENT - "there's something hidden in the split between words"
Check if [REDACTED] can be decoded or extracted
"""

import os
import re

print("=" * 80)
print("EXTRACTING [REDACTED] CONTENT")
print("=" * 80)

journal_file = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"

if not os.path.exists(journal_file):
    print(f"ERROR: Journal file not found: {journal_file}")
    exit()

with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

print("\n" + "=" * 80)
print("FINDING [REDACTED] SECTION")
print("=" * 80)

# Find the exact text
split_pattern = r"there's something hidden in the split between words:\s*\[REDACTED\]"
match = re.search(split_pattern, content, re.IGNORECASE)

if match:
    start = match.start()
    end = match.end()
    
    print(f"\n*** FOUND 'split between words: [REDACTED]' ***")
    print(f"Position: {start} to {end}")
    
    # Get context
    context_start = max(0, start - 500)
    context_end = min(len(content), end + 500)
    context = content[context_start:context_end]
    
    print(f"\nFull context:")
    print(context[:1000])
    
    # Extract words before and after [REDACTED]
    before_text = content[max(0, start - 200):start]
    after_text = content[end:min(len(content), end + 200)]
    
    print(f"\n" + "=" * 80)
    print("WORDS BEFORE [REDACTED]")
    print("=" * 80)
    print(before_text[-300:])
    
    print(f"\n" + "=" * 80)
    print("WORDS AFTER [REDACTED]")
    print("=" * 80)
    print(after_text[:300])
    
    # Check if "split between words" means something literal
    print(f"\n" + "=" * 80)
    print("ANALYZING 'SPLIT BETWEEN WORDS'")
    print("=" * 80)
    
    # Extract last word before [REDACTED] and first word after
    words_before = re.findall(r'\b\w+\b', before_text)
    words_after = re.findall(r'\b\w+\b', after_text)
    
    if words_before and words_after:
        last_word_before = words_before[-1]
        first_word_after = words_after[0]
        
        print(f"\nLast word before [REDACTED]: '{last_word_before}'")
        print(f"First word after [REDACTED]: '{first_word_after}'")
        
        # "Split between words" might mean extract letters between these words
        # Or combine these words somehow
        combined = last_word_before + first_word_after
        print(f"\nCombined: '{combined}'")
        
        # Check if this forms a URL/email
        if '@' in combined or 'http' in combined.lower():
            print(f"*** MIGHT BE EMAIL/URL! ***")

# Check if [REDACTED] is actually visible text styled to look hidden
print(f"\n" + "=" * 80)
print("CHECKING IF [REDACTED] IS ACTUAL TEXT")
print("=" * 80)

# Look for text that might be hidden where [REDACTED] is
# Maybe it's whitespace or special characters
redacted_positions = list(re.finditer(r'\[REDACTED\]', content, re.IGNORECASE))

for i, match in enumerate(redacted_positions):
    pos = match.start()
    # Check characters around [REDACTED]
    before_char = content[max(0, pos - 1):pos]
    after_char = content[match.end():min(len(content), match.end() + 1)]
    
    print(f"\n[REDACTED] #{i+1}:")
    print(f"   Character before: '{before_char}'")
    print(f"   Character after: '{after_char}'")

# Check if there's hidden text in the raw file
print(f"\n" + "=" * 80)
print("CHECKING RAW FILE FOR HIDDEN CONTENT")
print("=" * 80)

with open(journal_file, 'rb') as f:
    raw_content = f.read()

# Look for hidden URLs/emails in binary
urls_binary = re.findall(rb'https?://[^\x00-\x1f\x7f-\xff]{15,}', raw_content)
if urls_binary:
    print(f"\n*** URLS IN RAW BINARY: ***")
    for url_bytes in urls_binary:
        try:
            url = url_bytes.decode('utf-8', errors='ignore')
            print(f"   -> {url}")
        except:
            pass

emails_binary = re.findall(rb'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', raw_content)
if emails_binary:
    print(f"\n*** EMAILS IN RAW BINARY: ***")
    for email_bytes in emails_binary:
        try:
            email = email_bytes.decode('utf-8', errors='ignore')
            print(f"   -> {email}")
        except:
            pass

print("\n" + "=" * 80)

