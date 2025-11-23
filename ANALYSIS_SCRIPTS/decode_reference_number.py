#!/usr/bin/env python3
"""
Decode the reference number pattern and find the missing symbol
Reference No: H1D-D17-D29-D38-D3N_
"""

print("=" * 70)
print("DECODING REFERENCE NUMBER")
print("=" * 70)

reference = "H1D-D17-D29-D38-D3N_"
print(f"\nCurrent Reference: {reference}")

# From puzzle solution:
# Filename: u8x31u98x11xx12.png
# Numbers extracted: [8, 31, 98, 11, 12]
# Animals: Hawk, Fox, Wolf, Bear, Eagle

print("\n" + "=" * 70)
print("ANALYZING PATTERN")
print("=" * 70)

# The pattern seems to be: [Letter][Number][Letter] - [Letter][Number] - [Letter][Number] - [Letter][Number] - [Letter][Number][Letter]
# Breaking down: H1D - D17 - D29 - D38 - D3N_

parts = reference.split('-')
print(f"\nParts: {parts}")

# Part 1: H1D
# Part 2: D17
# Part 3: D29
# Part 4: D38
# Part 5: D3N_

print("\nAnalyzing each part:")

# The numbers from filename: [8, 31, 98, 11, 12]
# These correspond to: Hawk, Fox, Wolf, Bear, Eagle

# Maybe the pattern should be based on alphabet positions?
alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

# H = 8th letter (position 8) - matches Hawk!
# Let's see if there's a pattern

numbers = [8, 31, 98, 11, 12]
animals = ["Hawk", "Fox", "Wolf", "Bear", "Eagle"]

print("\nFrom puzzle:")
for i, (animal, num) in enumerate(zip(animals, numbers)):
    print(f"  {animal}: {num}")

# Pattern analysis:
# H1D - H is 8, 1 is first position, D is 4
# D17 - D is 4, 17 is position
# D29 - D is 4, 29 is position  
# D38 - D is 4, 38 is position
# D3N_ - D is 4, 3 is position, N is 14

print("\n" + "=" * 70)
print("POSSIBLE MISSING SYMBOL")
print("=" * 70)

# The pattern might need to complete the last part
# D3N_ - maybe should be D3N[letter] or D[number]N[letter]

# Let's check if the numbers relate:
# [8, 31, 98, 11, 12]
# Position 1: 8 -> H
# Position 2: 31 -> but reference has D17 (maybe 31 mod something?)
# Position 3: 98 -> but reference has D29
# Position 4: 38 -> matches! D38 (D=4, but wait 38 is close to our numbers?)
# Position 5: 12 -> D3N (D=4, 3?, N=14, but 12?)

# Maybe it should be based on the alphabet positions we found earlier?
# HETKL from [8, 31, 98, 11, 12] mod 26 = [8, 5, 20, 11, 12]
# = H, E, T, K, L

print("\nFrom alphabet positions (mod 26):")
alphabet_positions = [8, 31, 98, 11, 12]
mod26 = [(n-1) % 26 for n in alphabet_positions]
letters = [alphabet[p] for p in mod26]
print(f"  Positions (mod 26): {mod26}")
print(f"  Letters: {letters}")
print(f"  Result: {''.join(letters)} = HETKL")

# The reference pattern might be encoding something different
# Let's try to understand: H1D - D17 - D29 - D38 - D3N_

# Maybe the missing symbol should complete a pattern
# Looking at D3N_ - the underscore might indicate a missing character

print("\n" + "=" * 70)
print("CHECKING MISSING SYMBOL PATTERNS")
print("=" * 70)

# Pattern 1: Maybe it should be D3N followed by a letter
# If we use the numbers [8, 31, 98, 11, 12], the last is 12
# 12th letter is L

# Pattern 2: Maybe it's D12N or D3N12
# Or D3NL (D + 3 + N + L where L is 12th letter)

# Pattern 3: The format might need to match a specific pattern
# If the pattern is consistent, maybe D3N should have a number or letter after it

possible_completions = [
    "H1D-D17-D29-D38-D3NL",  # Add L (12th letter)
    "H1D-D17-D29-D38-D12N",  # D + 12 + N
    "H1D-D17-D29-D38-D3N12", # D + 3 + N + 12
    "H1D-D17-D29-D38-D3N",   # Remove underscore
    "H1D-D17-D29-D38-D3NK",  # Add K (11th letter, second to last)
]

print("\nPossible completions:")
for i, comp in enumerate(possible_completions, 1):
    print(f"  {i}. {comp}")

# Let's check if the pattern relates to the numbers differently
print("\n" + "=" * 70)
print("PATTERN ANALYSIS BASED ON NUMBERS")
print("=" * 70)

# Numbers: [8, 31, 98, 11, 12]
# Reference parts show: H1D, D17, D29, D38, D3N

# Maybe the pattern is:
# Position 1: H (8) + 1 + D (4)
# Position 2: D (4) + 17
# Position 3: D (4) + 29  
# Position 4: D (4) + 38
# Position 5: D (4) + 3 + N (14)

# Let's see if 17, 29, 38 relate to our numbers
print("\nNumber relationships:")
print(f"  31 - 14 = 17? (Close)")
print(f"  98 - 69 = 29? (Not clear)")
print(f"  38 is between 31 and 98")
print(f"  12 relates to last number")

# Check if maybe it should be based on the letter positions from solution
# HETKL: H(8), E(5), T(20), K(11), L(12)

print("\nFrom solution HETKL:")
for i, (letter, pos) in enumerate(zip(['H','E','T','K','L'], [8,5,20,11,12])):
    print(f"  Position {i+1}: {letter} = {pos}")

# Maybe the reference should incorporate all 5 letters?
# Current: H1D-D17-D29-D38-D3N_
# Maybe should be: H1D-D17-D29-D38-D3NL or H1D-E17-T29-K38-L3N

possible_patterns = [
    "H1D-E17-T29-K38-L3N",  # Using HETKL letters
    "H1D-D17-D29-D38-D3NL",  # Adding L at end
    "H1D-D17-D29-D38-D3NK",  # Adding K at end
    "H1D-D17-D29-D38-L3N",   # Using L instead of D in last
]

print("\nPossible corrected patterns:")
for i, pattern in enumerate(possible_patterns, 1):
    print(f"  {i}. {pattern}")

print("\n" + "=" * 70)
print("RECOMMENDATION")
print("=" * 70)

print("\nMost likely missing symbol:")
print("  The underscore at the end should probably be removed, OR")
print("  A letter should be added: D3NL or D3NK")
print("\nTry these:")
print("  1. Remove underscore: H1D-D17-D29-D38-D3N")
print("  2. Add L: H1D-D17-D29-D38-D3NL")
print("  3. Use full pattern: H1D-E17-T29-K38-L3N")

print("\n" + "=" * 70)




