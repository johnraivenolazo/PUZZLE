#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FIND "THE WORDS THEY LEFT BEHIND"
"In this order, speak the words they left behind"
What are these words?
"""

import os
import re

print("=" * 80)
print("FINDING 'THE WORDS THEY LEFT BEHIND'")
print("=" * 80)

print("""
Clue: "In this order, speak the words they left behind
Or remain lost forever, in their design"

Animal order:
1. Hawk
2. Fox
3. Wolf
4. Boar
5. Serpent
6. Observer
""")

# ============================================================================
# POSSIBILITY 1: First letters of animals
# ============================================================================
print("\n" + "=" * 80)
print("POSSIBILITY 1: First Letters of Animals")
print("=" * 80)

animals = ["Hawk", "Fox", "Wolf", "Boar", "Serpent", "Observer"]
first_letters = [a[0] for a in animals]
print(f"\nAnimals: {animals}")
print(f"First letters: {first_letters}")
print(f"Combined: {''.join(first_letters)}")

# Try as email
print(f"\nAs email: {''.join(first_letters).lower()}@neu.edu.ph")
print(f"Or: {''.join(first_letters[:5]).lower()}@neu.edu.ph")

# ============================================================================
# POSSIBILITY 2: Words from steganography
# ============================================================================
print("\n" + "=" * 80)
print("POSSIBILITY 2: Words from Steganography")
print("=" * 80)

print("""
Found in steganography:
"SEND YOUR FULL REAL NAME"

But this was already used to get reference number.
Maybe there are OTHER words in other frames?
""")

# ============================================================================
# POSSIBILITY 3: Words from animal poem
# ============================================================================
print("\n" + "=" * 80)
print("POSSIBILITY 3: Words from Animal Poem")
print("=" * 80)

poem = """
The hawk saw first
The fox followed close
The wolf howled next
The boar stood guard
The serpent watched all
"""

print(poem)

# Extract key words
key_words = []
for line in poem.strip().split('\n'):
    # Get the action word or key word
    words = line.split()
    if len(words) >= 3:
        # Get the verb or key word
        key_word = words[2] if len(words) > 2 else words[-1]
        key_words.append(key_word)

print(f"\nKey words from poem: {key_words}")
print(f"Combined: {''.join(key_words)}")

# ============================================================================
# POSSIBILITY 4: Words from spreadsheet rows
# ============================================================================
print("\n" + "=" * 80)
print("POSSIBILITY 4: Words from Spreadsheet (Animal Order Rows)")
print("=" * 80)

print("""
Maybe "the words" are in spreadsheet rows corresponding to animals?
- Hawk = Row H? (Row 8?)
- Fox = Row F? (Row 6?)
- Wolf = Row W? (Row 23?)
- Boar = Row B? (Row 2?)
- Serpent = Row S? (Row 19?)
""")

# ============================================================================
# POSSIBILITY 5: "Speak" = Combine/Decode
# ============================================================================
print("\n" + "=" * 80)
print("POSSIBILITY 5: 'Speak' = Combine/Decode")
print("=" * 80)

print("""
"speak the words" might mean:
1. Combine them in order
2. Decode them
3. Use them as a key
4. Submit them somewhere
""")

# Try combining animal first letters as submission code
animal_code = ''.join([a[0] for a in animals[:5]])  # HFWBS
print(f"\nAnimal code (first 5): {animal_code}")
print(f"Could this be submission code?")

# Try as password
print(f"\nAs password: {animal_code.lower()}")
print(f"Or: {animal_code}")

# ============================================================================
# POSSIBILITY 6: Reference Number Pattern
# ============================================================================
print("\n" + "=" * 80)
print("POSSIBILITY 6: Reference Number Contains 'Words'")
print("=" * 80)

ref_num = "H1D-D17-D29-D38-D3N_"
print(f"\nReference number: {ref_num}")

print("""
Maybe "the words" are:
- H1D, D17, D29, D38, D3N
- Combined: H1DD17D29D38D3N
- Or decoded somehow
""")

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("SUMMARY - WHAT ARE 'THE WORDS'?")
print("=" * 80)

print("""
Most likely interpretations:

1. Animal first letters: HFWBSO or HFWBE
   - Could be submission code
   - Could be email: hfwbs@neu.edu.ph?

2. Key words from poem: saw, followed, howled, stood, watched
   - Combined somehow?

3. Spreadsheet cells in animal order
   - Need to check specific rows/columns

4. Reference number parts
   - H1D, D17, D29, D38, D3N

5. Something else entirely
   - Maybe in frames we haven't checked?
   - Or in filename pattern?
""")

print("\n" + "=" * 80)

