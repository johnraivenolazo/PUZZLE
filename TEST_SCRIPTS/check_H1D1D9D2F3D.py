#!/usr/bin/env python3
"""
Analyze H1D1D9D2F3D to see if it's correct
"""

print("=" * 70)
print("ANALYZING: H1D1D9D2F3D")
print("=" * 70)

ref_given = "H1D1D9D2F3D"
ref_original = "H1D-D17-D29-D38-D3N_"
ref_our_guess1 = "H1D-D17-D29-D38-D3NO"
ref_our_guess2 = "H1D-D17-D29-D38-D3NL"

print(f"\nGiven reference: {ref_given}")
print(f"Original from form: {ref_original}")
print(f"Our guess 1: {ref_our_guess1}")
print(f"Our guess 2: {ref_our_guess2}")

print("\n" + "=" * 70)
print("PATTERN COMPARISON")
print("=" * 70)

# Extract pattern from given
import re

print(f"\nGiven pattern: {ref_given}")
letters = re.findall(r'[A-Za-z]', ref_given)
numbers = re.findall(r'\d+', ref_given)

print(f"Letters: {letters}")
print(f"Numbers: {numbers}")

# Compare with original
print(f"\nOriginal pattern: {ref_original}")
letters_orig = re.findall(r'[A-Za-z]', ref_original.replace('_', ''))
numbers_orig = re.findall(r'\d+', ref_original)

print(f"Letters: {letters_orig}")
print(f"Numbers: {numbers_orig}")

print("\n" + "=" * 70)
print("PATTERN ANALYSIS")
print("=" * 70)

# Original: H1D-D17-D29-D38-D3N_
# Format: [Letter][Number][Letter]-[Letter][Number]-[Letter][Number]-[Letter][Number]-[Letter][Number][Letter]

# Given: H1D1D9D2F3D
# Format: [Letter][Number][Letter][Number][Letter][Number][Letter][Number][Letter][Number][Letter]

print("\nOriginal format (with dashes):")
print("  H1D - D17 - D29 - D38 - D3N_")
print("  [H][1][D] - [D][17] - [D][29] - [D][38] - [D][3][N]_")

print("\nGiven format (no dashes):")
print(f"  {ref_given}")
print("  [H][1][D][1][D][9][D][2][F][3][D]")

print("\n" + "=" * 70)
print("POSSIBLE INTERPRETATIONS")
print("=" * 70)

# Maybe the given is correct but in different format?
# Let's see if we can map it

# Original parts: H1D, D17, D29, D38, D3N_
# Given: H1D1D9D2F3D

# Could it be: H1D-1D-9D-2F-3D?
# Or: H1D-1D9-D2F-3D?
# Or different grouping?

possible_groupings = [
    "H1D-1D-9D-2F-3D",
    "H1D-1D9-D2F-3D",
    "H1D-1D9D-2F3D",
    "H1-D1-D9-D2-F3-D",
    "H1D1-D9D2-F3D",
]

print("\nPossible groupings of H1D1D9D2F3D:")
for i, grouping in enumerate(possible_groupings, 1):
    print(f"  {i}. {grouping}")

# Compare numbers
print("\n" + "=" * 70)
print("NUMBER COMPARISON")
print("=" * 70)

# From puzzle: [8, 31, 98, 11, 12]
# Original reference has: 1, 17, 29, 38, 3
# Given reference has: 1, 1, 9, 2, 3

puzzle_numbers = [8, 31, 98, 11, 12]
orig_ref_numbers = [1, 17, 29, 38, 3]
given_ref_numbers = [1, 1, 9, 2, 3]

print(f"\nPuzzle numbers: {puzzle_numbers}")
print(f"Original ref numbers: {orig_ref_numbers}")
print(f"Given ref numbers: {given_ref_numbers}")

# Check relationships
print("\nRelationships:")
print("  Original: 17-16=1, 29-12=17?, 38-9=29?, 3+35=38?")
print("  Given: 1, 1, 9, 2, 3")

# Maybe the given is just wrong numbers?
# Or maybe it's a different encoding?

print("\n" + "=" * 70)
print("CHECKING IF IT COULD BE CORRECT")
print("=" * 70)

# The given has: H1D1D9D2F3D
# Original should be: H1D-D17-D29-D38-D3NO or H1D-D17-D29-D38-D3NL

# Letters comparison:
# Original: H, D, D, D, D, D, N, O (or L)
# Given: H, D, D, D, D, F, D

print("\nLetter sequence comparison:")
print(f"  Original: {'-'.join([c for c in ref_original.replace('-', '').replace('_', '')])}")
print(f"  Our guess: {'-'.join([c for c in ref_our_guess1.replace('-', '')])}")
print(f"  Given: {'-'.join([c for c in ref_given])}")

print("\n" + "=" * 70)
print("VERDICT")
print("=" * 70)

print("\nAnalysis:")
print(f"1. Given has different numbers: {given_ref_numbers} vs expected {orig_ref_numbers}")
print(f"2. Given has 'F' instead of 'N' (or 'O'/'L')")
print(f"3. Given has different pattern: H1D1D9D2F3D vs H1D-D17-D29-D38-D3NO")
print(f"4. Length: {len(ref_given)} vs {len(ref_our_guess1.replace('-', ''))}")

print("\nConclusion:")
print("  The given 'H1D1D9D2F3D' appears to be DIFFERENT from:")
print(f"  - Original form: {ref_original}")
print(f"  - Our guess 1: {ref_our_guess1}")
print(f"  - Our guess 2: {ref_our_guess2}")

print("\nPossible explanations:")
print("  1. It might be a typo or misread")
print("  2. It might be a different reference number format")
print("  3. It might need correction")

print("\n" + "=" * 70)
print("RECOMMENDATION")
print("=" * 70)

print("\nTry these in order:")
print(f"1. Original format: {ref_our_guess1}")
print(f"2. Original format alt: {ref_our_guess2}")
print(f"3. If given is correct, try: {ref_given}")
print(f"4. Or with dashes: H1D-1D9-D2F-3D")

print("\n" + "=" * 70)




