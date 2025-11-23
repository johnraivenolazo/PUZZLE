#!/usr/bin/env python3
"""
Try acrostics and letter extraction from the poem
Maybe the password is hidden in the first/last letters of each line?
"""

import zipfile
import os

print("=" * 70)
print("TRYING ACROSTICS AND LETTER EXTRACTION FROM POEM")
print("=" * 70)

# Poem lines
poem = [
    "The hawk saw first perched high above",
    "The fox deceived next grinning with false love",
    "The wolf hunted third circling the weak",
    "The bear slept fourth dreaming what we seek",
    "The eagle fell last wings broken bleak",
    "In this order speak the words they left behind",
    "Or remain lost forever in their design",
]

# Extract first letters of each line
first_letters = "".join([line[0] for line in poem if line])
print(f"First letters of each line: {first_letters}")

# Extract last letters of each line
last_letters = "".join([line[-1] for line in poem if line])
print(f"Last letters of each line: {last_letters}")

# Extract first letter of each word
first_word_letters = []
for line in poem:
    words = line.split()
    first_word_letters.extend([w[0] for w in words])
first_word_letters_str = "".join(first_word_letters)
print(f"First letters of all words: {first_word_letters_str[:50]}...")

# Extract capital letters only
capitals = "".join([c for c in " ".join(poem) if c.isupper()])
print(f"Capital letters: {capitals}")

# Extract from specific positions (like the filename numbers: 8, 31, 98, 11, 12)
# But applied to the poem text
poem_text = " ".join(poem)
positions = [8, 31, 98, 11, 12]  # From filename
extracted_chars = []
for pos in positions:
    if pos < len(poem_text):
        extracted_chars.append(poem_text[pos])
extracted_from_positions = "".join(extracted_chars)
print(f"Characters at positions [8,31,98,11,12]: {extracted_from_positions}")

candidates = [
    # Acrostics
    first_letters,
    first_letters.lower(),
    first_letters.upper(),
    last_letters,
    last_letters.lower(),
    last_letters.upper(),
    
    # First letters of words
    first_word_letters_str,
    first_word_letters_str.lower(),
    first_word_letters_str.upper(),
    
    # Capitals
    capitals,
    capitals.lower(),
    
    # Position-based extraction
    extracted_from_positions,
    extracted_from_positions.lower(),
    extracted_from_positions.upper(),
    
    # Maybe combine with reference number?
    first_letters + "H1D-D17-D29-D38-D3N_",
    capitals + "H1D-D17-D29-D38-D3N_",
    
    # Or with animals?
    first_letters + "HawkFoxWolfBoarSerpentObserver",
    capitals + "HAWKFOXWOLFBOARSERPENTOBSERVER",
]

print(f"\nTesting {len(candidates)} acrostic/letter extraction passwords...")

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

found = False
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    for i, pwd in enumerate(candidates):
        try:
            pwd_bytes = str(pwd).encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            print(f"\n✓✓✓ SUCCESS! PASSWORD FOUND: '{pwd}'")
            found = True
            break
        except (RuntimeError, zipfile.BadZipFile):
            print(f"  ✗ {pwd}")
            pass
        except Exception as e:
            pass

if found:
    print(f"\nFiles extracted to: {extract_path}")
    print("Listing extracted files:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            print(f"  - {file}")
else:
    print("\n✗ Acrostics didn't work.")
    print("\nWe've tried over 850 passwords now!")
    print("The password must be something very specific.")

print("\n" + "=" * 70)




