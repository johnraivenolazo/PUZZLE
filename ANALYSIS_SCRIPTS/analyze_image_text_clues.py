#!/usr/bin/env python3
"""
ANALYZE IMAGE TEXT FOR SUBMISSION CLUES
The text in the bottom right of the image
"""

print("=" * 80)
print("ANALYZE IMAGE TEXT FOR SUBMISSION CLUES")
print("=" * 80)

image_text = """
The hawk saw first, perched high above
The fox deceived next, grinning with false love
The wolf hunted third, circling the weak
The bear slept fourth, dreaming what we seek
The eagle fell last, wings broken, bleak

In this order, speak the words they left behind
Or remain lost forever, in their design
"""

print("\nImage Text:")
print(image_text)

print("\n" + "=" * 80)
print("ANALYSIS")
print("=" * 80)

print("""
KEY LINE: "In this order, speak the words they left behind"

POSSIBLE INTERPRETATIONS:

1. Animal Order = Submission Method
   -> Hawk, Fox, Wolf, Bear, Eagle
   -> Maybe need to submit in this order?
   -> Or use these as passwords/codes?

2. "Speak the words they left behind"
   -> "words they left behind" = hidden messages in puzzle?
   -> Need to combine in order?
   -> Maybe: steganography messages + journal text + other clues?

3. "Or remain lost forever, in their design"
   -> If don't follow order = stuck
   -> Need to find submission location first

4. First Letters
   -> H, F, W, B, E
   -> HFWBE or other combination?
   
5. Order Numbers
   -> 1 (hawk), 2 (fox), 3 (wolf), 4 (bear), 5 (eagle)
   -> 1,2,3,4,5 pattern?
   
6. Reference to Spreadsheet
   -> Animals = reference to spreadsheet rows?
   -> Hawk = Row H? Fox = Row F?
""")

# Extract first letters
animals = ['hawk', 'fox', 'wolf', 'bear', 'eagle']
first_letters = [animal[0].upper() for animal in animals]
print(f"\nFirst letters of animals: {''.join(first_letters)}")

# Check if these match anything
print("\n" + "=" * 80)
print("CHECKING POSSIBLE MEANINGS")
print("=" * 80)

print("""
ANIMALS IN ORDER:
1. Hawk - "saw first"
2. Fox - "deceived next"
3. Wolf - "hunted third"
4. Bear - "slept fourth"
5. Eagle - "fell last"

POSSIBLE CODES:
- HFWBE (first letters)
- 12345 (order numbers)
- First letters of actions: S, D, H, S, F = SDHSF
- Combination of order + animal: 1H, 2F, 3W, 4B, 5E

WHAT TO CHECK:
1. Use these as password for F89E9HWEFLKJ32.zip?
2. Use these as part of submission URL?
3. These refer to spreadsheet rows/columns?
4. These are submission instructions?
""")

print("\n" + "=" * 80)

