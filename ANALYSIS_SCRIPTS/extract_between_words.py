#!/usr/bin/env python3
"""
EXTRACT TEXT "BETWEEN WORDS" - The journal says "there's something hidden in the split between words: [REDACTED]"
Maybe we need to extract letters/words BETWEEN certain words to find the instructions!
"""

import re

print("=" * 70)
print("EXTRACTING TEXT BETWEEN WORDS - FINDING HIDDEN INSTRUCTIONS")
print("=" * 70)

journal_path = "BRN_OBS47_Journal_Kessler_EXTRACTED.txt"
with open(journal_path, 'r', encoding='utf-8') as f:
    journal = f.read()

# Method 1: Extract letters BETWEEN words
print("\n" + "=" * 70)
print("METHOD 1: Extract letters BETWEEN words")
print("=" * 70)

# Find the sentence with "split between words"
split_sentence = re.search(r'split between words.{0,200}', journal, re.IGNORECASE | re.DOTALL)
if split_sentence:
    print("\nFound sentence: 'split between words'")
    sentence = split_sentence.group()
    print(f"  {sentence[:200]}...")
    
    # Maybe extract letters BETWEEN the words in this sentence?
    words = re.findall(r'\b\w+\b', sentence)
    print(f"\n  Words in sentence: {words}")
    
    # Extract letters between words (spaces, punctuation)
    between_chars = re.findall(r'\b\w+\b\s*([^\w\s]+)\s*\b\w+\b', sentence)
    if between_chars:
        print(f"\n  Characters BETWEEN words: {between_chars}")

# Method 2: Extract text between specific key words
print("\n" + "=" * 70)
print("METHOD 2: Extract text BETWEEN key words")
print("=" * 70)

# Try extracting between "hidden" and "REDACTED"
between_hidden_redacted = re.search(r'hidden.{0,50}(.+?).{0,50}\[REDACTED\]', journal, re.IGNORECASE | re.DOTALL)
if between_hidden_redacted:
    print("\n⚠️  Text between 'hidden' and '[REDACTED]':")
    text_between = between_hidden_redacted.group(1)
    # Clean it
    cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)]', ' ', text_between)
    cleaned = ' '.join(cleaned.split())
    print(f"  {cleaned}")

# Method 3: Extract first letters of words BETWEEN certain words
print("\n" + "=" * 70)
print("METHOD 3: Extract pattern from words around [REDACTED]")
print("=" * 70)

# Get words before and after [REDACTED]
redacted_context = re.search(r'(.{0,100})\[REDACTED\](.{0,100})', journal, re.DOTALL | re.IGNORECASE)
if redacted_context:
    before = redacted_context.group(1)
    after = redacted_context.group(2)
    
    print("\nWords BEFORE [REDACTED]:")
    words_before = re.findall(r'\b\w+\b', before)
    print(f"  {words_before[-10:]}")  # Last 10 words
    
    print("\nWords AFTER [REDACTED]:")
    words_after = re.findall(r'\b\w+\b', after)
    print(f"  {words_after[:10]}")  # First 10 words
    
    # Maybe extract first letters?
    first_letters_before = ''.join([w[0] for w in words_before[-5:] if len(w) > 0])
    first_letters_after = ''.join([w[0] for w in words_after[:5] if len(w) > 0])
    
    print(f"\n  First letters of last 5 words before: {first_letters_before}")
    print(f"  First letters of first 5 words after: {first_letters_after}")
    
    combined = first_letters_before + first_letters_after
    print(f"  Combined: {combined}")

# Method 4: Check if [REDACTED] itself is a clue - maybe it's not actually redacted?
print("\n" + "=" * 70)
print("METHOD 4: Check if [REDACTED] contains hidden text")
print("=" * 70)

# Maybe [REDACTED] is actually readable if we look at the raw file?
# Or maybe it's encoded?

# Method 5: Extract text between "thedenisopen" occurrences
print("\n" + "=" * 70)
print("METHOD 5: Extract text BETWEEN 'thedenisopen' occurrences")
print("=" * 70)

theden_positions = [m.start() for m in re.finditer(r'thedenisopen', journal, re.IGNORECASE)]
if len(theden_positions) >= 2:
    print(f"\nFound 'thedenisopen' at positions: {theden_positions}")
    # Extract text between first and second occurrence
    between = journal[theden_positions[0]:theden_positions[1]]
    # Clean it
    cleaned = re.sub(r'[^\w\s\.\,\!\?\-\:\;\(\)]', ' ', between)
    cleaned = ' '.join(cleaned.split())
    print(f"\n  Text between occurrences: {cleaned[:300]}...")

# Method 6: Check the actual [REDACTED] text in raw file - maybe it's not really redacted?
print("\n" + "=" * 70)
print("METHOD 6: Check raw file for actual [REDACTED] content")
print("=" * 70)

# Read raw bytes to see if [REDACTED] is actually hiding text
with open(journal_path, 'rb') as f:
    raw_content = f.read()

# Search for [REDACTED] in raw bytes
redacted_bytes = re.search(rb'\[REDACTED\]', raw_content)
if redacted_bytes:
    # Get context around it
    start = max(0, redacted_bytes.start() - 200)
    end = min(len(raw_content), redacted_bytes.end() + 200)
    context_bytes = raw_content[start:end]
    
    print("\n⚠️  Raw bytes around [REDACTED]:")
    # Try to decode
    try:
        decoded = context_bytes.decode('utf-8', errors='ignore')
        print(f"  {decoded[:400]}...")
    except:
        print("  Could not decode")

print("\n" + "=" * 70)
print("TRYING TO FIND INSTRUCTIONS IN OTHER WAYS")
print("=" * 70)

# Maybe the instruction is to submit "thedenisopen" to a specific place?
# Check if there's a form link we missed, or if we need to go back to the original form

print("""
Possible interpretations:
1. "Split between words" might mean extract letters BETWEEN words
2. [REDACTED] might actually contain readable text if we decode it differently
3. The instruction might be in the original QR code form confirmation
4. The instruction might be to submit "thedenisopen" back to the original form
5. There might be another link/file we haven't found yet

Let's check the original form confirmation page - maybe the instructions are there!
""")

print("=" * 70)




