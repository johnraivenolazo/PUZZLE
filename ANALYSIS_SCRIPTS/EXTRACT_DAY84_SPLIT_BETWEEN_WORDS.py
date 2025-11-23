#!/usr/bin/env python3
"""
Extract password clues from Day 84 "split between words" clue
"""

import re
import zipfile
import os

zip_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32.zip"

def try_password(password, zip_file):
    """Try to extract ZIP with password"""
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("DOWNLOADED_FILES/F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
            print(f"✓ SUCCESS! Password: {password}")
            return True
    except:
        return False

print("=" * 70)
print("ANALYZING DAY 84 'SPLIT BETWEEN WORDS' CLUE")
print("=" * 70)

# Day 84 text
day84_text = """Oh, the things we've remembered. The old names, the first hunger, the way the dirt hums when you whisper into it. There are patterns in the decay—fractals repeating in fur, in bark, in flesh. If I listen closely enough, I can hear the spaces between atoms—tiny, screaming echoes. (there's something hidden in the split between words: [REDACTED] )"""

print("\nDay 84 Text:")
print(day84_text)
print("\n" + "=" * 70)

# Method 1: Extract letters between "split" and "between" and "words"
print("\n1. EXTRACTING TEXT BETWEEN KEY WORDS:")
print("-" * 70)

# Find positions of "split", "between", "words"
split_pos = day84_text.lower().find("split")
between_pos = day84_text.lower().find("between")
words_pos = day84_text.lower().find("words")

if split_pos != -1 and between_pos != -1 and words_pos != -1:
    # Text between "split" and "between"
    text_between_split_and_between = day84_text[split_pos+5:between_pos].strip()
    # Text between "between" and "words"
    text_between_between_and_words = day84_text[between_pos+7:words_pos].strip()
    # Text after "words" until [REDACTED]
    text_after_words = day84_text[words_pos+5:day84_text.find("[REDACTED]")].strip()
    
    print(f"Between 'split' and 'between': '{text_between_split_and_between}'")
    print(f"Between 'between' and 'words': '{text_between_between_and_words}'")
    print(f"After 'words' until [REDACTED]: '{text_after_words}'")
    
    # Extract only letters
    letters_between = re.sub(r'[^a-zA-Z]', '', text_between_split_and_between + text_between_between_and_words + text_after_words)
    print(f"Letters only: '{letters_between}'")
    
    # Try as password
    if letters_between:
        print(f"\nTrying password: '{letters_between}'")
        if try_password(letters_between, zip_file):
            exit(0)

# Method 2: First letters of words before [REDACTED]
print("\n2. FIRST LETTERS OF WORDS BEFORE [REDACTED]:")
print("-" * 70)

words_before_redacted = day84_text[:day84_text.find("[REDACTED]")].split()
first_letters = ''.join([w[0] for w in words_before_redacted if w and w[0].isalpha()])
print(f"First letters: '{first_letters}'")

# Try variations
for password in [first_letters, first_letters.lower(), first_letters.upper()]:
    if password:
        print(f"Trying: '{password}'")
        if try_password(password, zip_file):
            exit(0)

# Method 3: Last letters of words
print("\n3. LAST LETTERS OF WORDS:")
print("-" * 70)

last_letters = ''.join([w[-1] for w in words_before_redacted if w and w[-1].isalpha()])
print(f"Last letters: '{last_letters}'")

for password in [last_letters, last_letters.lower(), last_letters.upper()]:
    if password:
        print(f"Trying: '{password}'")
        if try_password(password, zip_file):
            exit(0)

# Method 4: Extract letters from "split between words" phrase itself
print("\n4. EXTRACTING FROM 'SPLIT BETWEEN WORDS' PHRASE:")
print("-" * 70)

phrase = "split between words"
# Remove spaces
no_spaces = phrase.replace(" ", "")
# Remove "between" (middle word)
split_and_words = "split words".replace(" ", "")
# Reverse
reversed_phrase = phrase[::-1].replace(" ", "")

for password in [phrase, no_spaces, split_and_words, reversed_phrase, phrase.upper(), no_spaces.upper()]:
    print(f"Trying: '{password}'")
    if try_password(password, zip_file):
        exit(0)

# Method 5: Pattern in spacing - count spaces between words
print("\n5. ANALYZING SPACING PATTERNS:")
print("-" * 70)

# Find section around "split between words"
section = day84_text[max(0, split_pos-100):words_pos+100]
# Extract spaces and punctuation as pattern
spacing_pattern = ''.join([c if not c.isalnum() and c != ' ' else '' for c in section])
print(f"Spacing/punctuation pattern: '{spacing_pattern[:50]}...'")

# Method 6: Characters between spaces (taking from actual spaces)
print("\n6. EXTRACTING CHARACTERS FROM SPACES:")
print("-" * 70)

# This is tricky - maybe the spaces themselves contain hidden characters?
# Try looking for invisible characters
invisible_chars = ''.join([c for c in day84_text if ord(c) > 127 or c in '\t\n\r'])
if invisible_chars:
    print(f"Found invisible/special characters: {repr(invisible_chars)}")

print("\n" + "=" * 70)
print("NO PASSWORD FOUND FROM DAY 84 CLUE")
print("=" * 70)


