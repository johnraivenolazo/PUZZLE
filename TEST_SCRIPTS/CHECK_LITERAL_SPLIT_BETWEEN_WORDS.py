#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CHECK LITERAL "SPLIT BETWEEN WORDS"
The journal says "there's something hidden in the split between words"
Maybe it means literally BETWEEN "words" and "Day"?
"""

import re

journal_file = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"

with open(journal_file, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

print("=" * 80)
print("CHECKING LITERAL 'SPLIT BETWEEN WORDS'")
print("=" * 80)

# Find the pattern: "...words: [REDACTED] Day 88"
pattern = r"words:\s*\[REDACTED\]\s*Day"
match = re.search(pattern, content, re.IGNORECASE | re.DOTALL)

if match:
    start = match.start()
    end = match.end()
    
    print(f"\nFound pattern: 'words: [REDACTED] Day'")
    print(f"Position: {start} to {end}\n")
    
    # Get the exact text
    exact_text = content[start:end]
    print(f"Exact text: '{exact_text}'\n")
    
    # Extract what's between "words:" and "Day"
    between_pattern = r"words:\s*(.*?)\s*Day"
    between_match = re.search(between_pattern, content, re.IGNORECASE | re.DOTALL)
    
    if between_match:
        between_text = between_match.group(1)
        print(f"What's between 'words:' and 'Day':")
        print(f"'{between_text}'\n")
        
        # Check if [REDACTED] is actually empty or has spaces
        redacted_only = between_text.strip()
        if redacted_only == "[REDACTED]":
            print(f"[REDACTED] is just the literal text '[REDACTED]'")
        else:
            print(f"Between contains: {repr(between_text)}")
            print(f"Length: {len(between_text)} characters")
            print(f"Characters: {[c for c in between_text]}")
    
    # Check characters right before and after
    before_context = content[max(0, start-50):start]
    after_context = content[end:min(len(content), end+50)]
    
    print(f"\nCharacters before 'words:':")
    print(f"'{before_context[-30:]}'\n")
    
    print(f"Characters after 'Day':")
    print(f"'{after_context[:30]}'\n")
    
    # Try to find if there's hidden whitespace or special characters
    raw_between = content[start:end]
    print(f"\nRaw bytes between 'words:' and 'Day':")
    raw_bytes = content[start:end].encode('utf-8')
    print(f"Bytes: {raw_bytes}")
    print(f"Hex: {raw_bytes.hex()}")
    
    # Check if "split between words" means extract letters BETWEEN individual words
    # Get the full sentence
    sentence_pattern = r"([^.]{0,200}there's something hidden in the split between words[^.]{0,200})"
    sentence_match = re.search(sentence_pattern, content, re.IGNORECASE | re.DOTALL)
    
    if sentence_match:
        sentence = sentence_match.group(1)
        print(f"\nFull sentence context:")
        print(f"{sentence[:300]}\n")
        
        # Extract individual words
        words = re.findall(r'\b\w+\b', sentence)
        print(f"Words in sentence: {words}")
        
        # Check if "split between words" means spaces between words
        # Maybe extract something from those spaces?

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE")
print("=" * 80)

