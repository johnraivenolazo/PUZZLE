#!/usr/bin/env python3
"""
Decode the poem - extract "words they left behind"
Poem mentions: hawk, fox, wolf, bear, eagle in order
Instruction: "In this order, speak the words they left behind"
"""

import zipfile
import os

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
print("DECODING POEM - WORDS THEY LEFT BEHIND")
print("=" * 70)

# The poem:
poem = """
The hawk saw first, perched high
The fox deceived next, grinning wit
The wolf hunted third, circling the wak
The bear slept fourth, dreaming what wes
The eagle fell last, wings broken, bleak

In this order, speak the words they left behind
Or remain lost forever, in their design.
"""

print("\nPoem:")
print(poem)

# Extract lines
lines = [
    "The hawk saw first, perched high",
    "The fox deceived next, grinning wit",
    "The wolf hunted third, circling the wak",
    "The bear slept fourth, dreaming what wes",
    "The eagle fell last, wings broken, bleak",
]

print("\n" + "=" * 70)
print("METHOD 1: LAST WORDS OF EACH LINE (Words 'left behind')")
print("=" * 70)

# Last words of each line
last_words = []
for line in lines:
    words = line.split()
    if words:
        last_words.append(words[-1])

print(f"Last words: {last_words}")
password1 = ''.join(last_words)  # highwitwakwesbleak
password2 = '_'.join(last_words)  # high_wit_wak_wes_bleak
password3 = '-'.join(last_words)  # high-wit-wak-wes-bleak
password4 = ' '.join(last_words)  # high wit wak wes bleak

passwords_to_try = [password1, password2, password3, password4]
print(f"\nGenerated passwords:")
for pwd in passwords_to_try:
    print(f"  '{pwd}'")

# Try them
for pwd in passwords_to_try:
    if try_password(pwd, zip_file):
        exit(0)

print("\n" + "=" * 70)
print("METHOD 2: KEY WORDS (Main action words)")
print("=" * 70)

# Key words from each line
key_words = []
for line in lines:
    words = line.split()
    # Skip "The" and animal name, get main action words
    if len(words) >= 2:
        # After "The [animal]", get action words
        animal = words[1]  # hawk, fox, wolf, bear, eagle
        action_words = words[2:]  # Everything after animal
        key_words.append(' '.join(action_words))

print(f"Key words (actions): {key_words}")
password5 = ''.join([w.replace(' ', '') for w in key_words])
password6 = '_'.join([w.replace(' ', '_') for w in key_words])
password7 = ''.join([w.split()[0] for w in key_words if w.split()])  # First word of each

passwords_to_try.extend([password5, password6, password7])
for pwd in [password5, password6, password7]:
    print(f"  '{pwd}'")

# Try them
for pwd in [password5, password6, password7]:
    if try_password(pwd, zip_file):
        exit(0)

print("\n" + "=" * 70)
print("METHOD 3: TRUNCATED WORDS (wak, wes - these were cut off!)")
print("=" * 70)

# The truncated words might be keys: "wak" and "wes"
# Maybe complete them or use as-is
truncated_words = ['wak', 'wes']
print(f"Truncated words: {truncated_words}")

# Try to complete them
wak_completions = ['wake', 'weak', 'walk', 'wake']
wes_completions = ['was', 'west', 'wes', 'we saw']

# Use truncated + completion
for wak in wak_completions:
    for wes in wes_completions:
        # Reconstruct with completed words
        passwords_to_try.extend([
            wak + wes,
            wak + '_' + wes,
            'highwit' + wak + wes + 'bleak',
        ])

print("\n" + "=" * 70)
print("METHOD 4: FIRST LETTERS OF LAST WORDS")
print("=" * 70)

first_letters = ''.join([w[0] for w in last_words if w])
print(f"First letters: '{first_letters}'")
passwords_to_try.extend([first_letters, first_letters.upper()])

# Try them
for pwd in [first_letters, first_letters.upper()]:
    if try_password(pwd, zip_file):
        exit(0)

print("\n" + "=" * 70)
print("METHOD 5: WORDS FROM TRUNCATED PARTS")
print("=" * 70)

# "wak" and "wes" are truncated - maybe the password is formed from completing them?
# Line 3: "circling the wak" - maybe "wake"?
# Line 4: "dreaming what wes" - maybe "was"?

# Try variations with completed words
completed_lines = [
    "The hawk saw first, perched high",  # high
    "The fox deceived next, grinning wit",  # wit
    "The wolf hunted third, circling the wake",  # wake
    "The bear slept fourth, dreaming what was",  # was
    "The eagle fell last, wings broken, bleak",  # bleak
]

completed_last_words = ['high', 'wit', 'wake', 'was', 'bleak']
password8 = ''.join(completed_last_words)  # highwitwakewasbleak
password9 = '_'.join(completed_last_words)  # high_wit_wake_was_bleak

passwords_to_try.extend([password8, password9])
print(f"Completed words: {completed_last_words}")
print(f"  '{password8}'")
print(f"  '{password9}'")

# Try them
for pwd in [password8, password9]:
    if try_password(pwd, zip_file):
        exit(0)

print("\n" + "=" * 70)
print("METHOD 6: MAIN WORDS (Nouns/Verbs from each line)")
print("=" * 70)

# Extract main words (not articles, prepositions)
main_words = []
for line in lines:
    words = line.lower().split()
    # Skip: the, a, an, in, on, at, to, for, of, with, by
    skip_words = {'the', 'a', 'an', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'what'}
    important = [w for w in words if w not in skip_words]
    # Take key words (maybe 2nd, 3rd, last)
    if important:
        main_words.append(important[1] if len(important) > 1 else important[0])  # Skip animal name

print(f"Main words: {main_words}")
password10 = ''.join(main_words)
passwords_to_try.append(password10)
print(f"  '{password10}'")

if try_password(password10, zip_file):
    exit(0)

# Try all unique passwords
unique_passwords = list(set(passwords_to_try))
print(f"\n{'='*70}")
print(f"TESTING {len(unique_passwords)} PASSWORD VARIATIONS")
print("=" * 70)

tested = 0
for password in sorted(unique_passwords):
    if password and 3 <= len(password) <= 50:
        if tested % 20 == 0 and tested > 0:
            print(f"  Progress: {tested}/{len(unique_passwords)}")
        
        if try_password(password, zip_file):
            exit(0)
        
        tested += 1

print(f"\n  Tested {tested} passwords")
print("\n" + "=" * 70)
print("NO PASSWORD FOUND FROM POEM DECODING")
print("=" * 70)
print("\nTop candidates tried:")
print(f"  highwitwakwesbleak (last words, truncated)")
print(f"  high_wit_wak_wes_bleak")
print(f"  highwitwakewasbleak (completed)")
print(f"  high_wit_wake_was_bleak")
print("\nNext: Try extracting actual text from the frames themselves!")


