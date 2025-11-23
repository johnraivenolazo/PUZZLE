#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Check if HWEFLKJ is an anagram of a word or phrase
"""

from collections import Counter
import itertools

filename = "F89E9HWEFLKJ32"
letters_only = "FEHWEFLKJ"
main_letters = "HWEFLKJ"

print("=" * 80)
print("ANAGRAM ANALYSIS: HWEFLKJ / FEHWEFLKJ")
print("=" * 80)

print(f"\n1. LETTERS TO CHECK:")
print(f"   Full: {letters_only}")
print(f"   Main: {main_letters}")

print(f"\n2. LETTER FREQUENCY:")
full_count = Counter(letters_only)
main_count = Counter(main_letters)
print(f"   Full {letters_only}: {dict(full_count)}")
print(f"   Main {main_letters}: {dict(main_count)}")

print(f"\n3. POSSIBLE WORDS FROM LETTERS:")
# Try to see if it's a scrambled word
# Let's check if reversing or rearranging makes sense

# Common words related to puzzle
keywords = [
    "thedenisopen", "den", "open", "journal", "kessler",
    "bearden", "bear", "forest", "road", "camera", "frame"
]

print(f"   Checking if letters can form words related to puzzle...")

# Check each keyword
for keyword in keywords:
    keyword_letters = Counter(keyword.upper())
    # Check if main letters are subset
    if all(main_count[char] >= keyword_letters[char] for char in keyword_letters):
        print(f"   ✅ {main_letters} could contain: {keyword}")

# Try reading backwards
print(f"\n4. BACKWARDS READING:")
backwards = main_letters[::-1]  # JKLFEWH
print(f"   {main_letters} backwards: {backwards}")

# Check if backwards forms a word
for keyword in keywords:
    if keyword.upper() in backwards or backwards in keyword.upper():
        print(f"   ✅ Backwards might relate to: {keyword}")

print(f"\n5. POSSIBLE PASSWORD COMBINATIONS:")
# Try combining with context
passwords_to_try = [
    backwards.lower(),  # jklfewh
    main_letters.lower(),  # hweflkj
    # Maybe it's actually the letters in order but different grouping?
    "HWEF" + "LKJ",  # Split in half
    "HWE" + "FLKJ",  # Split 3-4
]

print(f"   Candidates:")
for pwd in passwords_to_try:
    print(f"   - {pwd}")

print(f"\n6. CHECKING IF IT'S A CIPHER:")
# Maybe it's a substitution cipher?
# Or maybe each letter needs to be shifted?

# Try reading it as initials
print(f"   Could HWEFLKJ be initials?")
print(f"   H-W-E-F-L-K-J")
print(f"   Each letter could represent something")

# Check journal context
print(f"\n7. JOURNAL CONTEXT CHECK:")
journal_words = [
    "Kessler", "Bearden", "Den13", "SectorB12",
    "camera", "frame", "transmission", "signal"
]

# Check if letters match journal words
for word in journal_words:
    word_upper = word.upper()
    matching = [c for c in main_letters if c in word_upper]
    if len(matching) >= 3:
        print(f"   {main_letters} has {len(matching)} letters in common with: {word}")

print(f"\n8. ALTERNATIVE READING:")
# What if we read it differently?
# H-W-E-F-L-K-J
# Could it be: How We Follow? (HWF = How We Follow?)
# Or maybe it's: H + W + E + F + L + K + J
# Where each letter is a code?

print(f"   Trying alternative groupings:")
print(f"   - HW + EF + LKJ")
print(f"   - H + W + E + F + LKJ")
print(f"   - HWEF + LKJ")

print("\n" + "=" * 80)

