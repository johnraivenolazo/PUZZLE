#!/usr/bin/env python3
"""
Final Analysis: How to use the poem clue
"high wit wak wes bleak" - what does this unlock or reveal?
"""

import os
import zipfile

zip_file = "DOWNLOADED_FILES/F89E9HWEFLKJ32.zip"

def try_password(password, zip_file):
    """Try to extract ZIP with password"""
    try:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            zf.extractall("DOWNLOADED_FILES/F89E9HWEFLKJ32_Extracted", pwd=password.encode('utf-8'))
            print(f"\n{'='*70}")
            print(f"*** SUCCESS! PASSWORD FOUND: {password} ***")
            print(f"{'='*70}\n")
            return True
    except:
        return False

print("=" * 70)
print("FINAL POEM CLUE ANALYSIS")
print("=" * 70)

# From the poem, the words "left behind" are:
# high, wit, wak, wes, bleak

# In order: hawk → fox → wolf → bear → eagle

words_from_poem = ["high", "wit", "wak", "wes", "bleak"]

print("\nPoem decoded:")
print("  hawk → high")
print("  fox → wit")
print("  wolf → wak")
print("  bear → wes")
print("  eagle → bleak")

print(f"\nWords left behind: {words_from_poem}")

# Generate all variations
passwords_to_try = []

# Method 1: Direct combination
passwords_to_try.extend([
    ''.join(words_from_poem),  # highwitwakwesbleak
    '_'.join(words_from_poem),  # high_wit_wak_wes_bleak
    '-'.join(words_from_poem),  # high-wit-wak-wes-bleak
    ' '.join(words_from_poem),  # high wit wak wes bleak
])

# Method 2: Completed truncated words
completed_words = ["high", "wit", "wake", "was", "bleak"]
passwords_to_try.extend([
    ''.join(completed_words),  # highwitwakewasbleak
    '_'.join(completed_words),  # high_wit_wake_was_bleak
    '-'.join(completed_words),  # high-wit-wake-was-bleak
    ' '.join(completed_words),  # high wit wake was bleak
])

# Method 3: First letters
initials = ''.join([w[0] for w in words_from_poem])  # hwwwb
passwords_to_try.extend([initials, initials.upper()])

# Method 4: Only truncated words (wak + wes)
passwords_to_try.extend([
    'wakwes',
    'wak_wes',
    'wakewas',  # completed
    'wake_was',
])

# Method 5: Capitalize first letters
cap_words = [w.capitalize() for w in words_from_poem]
passwords_to_try.extend([
    ''.join(cap_words),  # HighWitWakWesBleak
    '_'.join(cap_words),  # High_Wit_Wak_Wes_Bleak
])

# Method 6: All uppercase
upper_words = [w.upper() for w in words_from_poem]
passwords_to_try.extend([
    ''.join(upper_words),  # HIGHWITWAKWESBLEAK
    '_'.join(upper_words),  # HIGH_WIT_WAK_WES_BLEAK
])

print(f"\n{'='*70}")
print(f"TESTING {len(set(passwords_to_try))} PASSWORD VARIATIONS")
print("=" * 70)

tested = 0
for password in sorted(set(passwords_to_try)):
    if password and 3 <= len(password) <= 50:
        if tested % 20 == 0 and tested > 0:
            print(f"  Progress: {tested}/{len(set(passwords_to_try))}")
        
        if try_password(password, zip_file):
            exit(0)
        
        tested += 1

print(f"\n  Tested {tested} passwords")
print("\n" + "=" * 70)
print("PASSWORD NOT FOUND")
print("=" * 70)

print("\nBut wait! The poem might not be for the ZIP password.")
print("It might be:")
print("  1. A code to use in the Google Form")
print("  2. Part of the submission")
print("  3. A clue for how to combine/read the frames")
print("  4. A way to unlock something in the spreadsheet")
print("  5. Instructions for combining frames")

print("\n" + "=" * 70)
print("RECOMMENDATION:")
print("=" * 70)
print("\nTry using: 'highwitwakwesbleak' or 'high wit wake was bleak'")
print("  - In Google Form submission")
print("  - As additional code with 'thedenisopen'")
print("  - In spreadsheet as search/reference")
print("  - When combining frames in poem order")


