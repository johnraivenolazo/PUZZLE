#!/usr/bin/env python3
"""
Try ALL possible passwords from the original puzzle image:
- The poem text (all phrases)
- Animal names and order
- Hidden message words
- Filename decoding
- All combinations
"""

import zipfile
import os

print("=" * 70)
print("TRYING ALL POSSIBILITIES FROM ORIGINAL PUZZLE IMAGE")
print("=" * 70)

# From the poem
poem_lines = [
    "The hawk saw first perched high above",
    "The fox deceived next grinning with false love",
    "The wolf hunted third circling the weak",
    "The bear slept fourth dreaming what we seek",
    "The eagle fell last wings broken bleak",
    "In this order speak the words they left behind",
    "Or remain lost forever in their design",
]

# Extract key words from poem
poem_keywords = [
    "hawk", "saw", "first", "perched", "high", "above",
    "fox", "deceived", "next", "grinning", "false", "love",
    "wolf", "hunted", "third", "circling", "weak",
    "bear", "slept", "fourth", "dreaming", "seek",
    "eagle", "fell", "last", "wings", "broken", "bleak",
    "order", "speak", "words", "left", "behind",
    "remain", "lost", "forever", "design",
]

# Animals (corrected: Boar not Bear, Serpent not Eagle)
animals = ["Hawk", "Fox", "Wolf", "Boar", "Serpent", "Observer"]
animals_lower = [a.lower() for a in animals]
animals_upper = [a.upper() for a in animals]

# Hidden message words
hidden_words = ["SEND", "YOUR", "FULL", "REAL", "NAME"]

# Filename decoding results
filename_decoded = ["HETKL", "AEUSL", "TOTHG", "KFOAA", "u8x31u98x11xx12"]

# Reference number
ref = "H1D-D17-D29-D38-D3N_"
ref_no_dash = "H1DD17D29D38D3N_"

candidates = []

# 1. Poem phrases (all variations)
for line in poem_lines:
    candidates.append(line)
    candidates.append(line.replace(" ", ""))
    candidates.append(line.upper())
    candidates.append(line.lower())
    candidates.append(line.replace(" ", "").upper())

# 2. Poem keywords
for keyword in poem_keywords:
    candidates.append(keyword)
    candidates.append(keyword.upper())
    candidates.append(keyword.capitalize())

# 3. Animal combinations
candidates.append("".join(animals))
candidates.append("".join(animals_upper))
candidates.append("".join(animals_lower))
candidates.append("-".join(animals))
candidates.append("_".join(animals))

# 4. Hidden message combinations
candidates.append("".join(hidden_words))
candidates.append(" ".join(hidden_words))
candidates.append("_".join(hidden_words))
candidates.append("-".join(hidden_words))

# 5. Filename decoded
candidates.extend(filename_decoded)
candidates.extend([f.lower() for f in filename_decoded])
candidates.extend([f.upper() for f in filename_decoded])

# 6. Order words
order_words = ["first", "next", "third", "fourth", "last"]
candidates.append("".join(order_words))
candidates.append("".join([w.upper() for w in order_words]))
candidates.append("-".join(order_words))

# 7. Combinations: Animals + Order
candidates.append("".join(animals) + "".join(order_words))
candidates.append("".join(animals_upper) + "".join([w.upper() for w in order_words]))

# 8. Combinations: Hidden message + Animals
candidates.append("".join(hidden_words) + "".join(animals))
candidates.append("".join(hidden_words) + "".join(animals_upper))

# 9. Combinations: Filename + Animals
for fd in filename_decoded[:3]:  # First 3 decoded
    candidates.append(fd + "".join(animals))
    candidates.append(fd + "".join(animals_upper))

# 10. Combinations: Reference + Everything
candidates.append(ref + "".join(animals))
candidates.append(ref + "".join(hidden_words))
candidates.append(ref + "".join(order_words))
candidates.append(ref_no_dash + "".join(animals_upper))

# 11. Specific poem phrases that might be passwords
candidates.append("speak the words they left behind")
candidates.append("speakthewordstheyleftbehind")
candidates.append("SPEAKTHEWORDSTHEYLEFTBEHIND")
candidates.append("remain lost forever in their design")
candidates.append("remainlostforeverintheirdesign")
candidates.append("REMAINLOSTFOREVERINTHEIRDESIGN")

# 12. Animal actions from poem
actions = ["saw", "deceived", "hunted", "slept", "fell"]
candidates.append("".join(actions))
candidates.append("".join([a.upper() for a in actions]))
candidates.append("-".join(actions))

# 13. Animal positions
positions = ["perched high above", "grinning with false love", "circling the weak", "dreaming what we seek", "wings broken bleak"]
for pos in positions:
    candidates.append(pos.replace(" ", ""))
    candidates.append(pos.replace(" ", "").upper())

# Remove duplicates
candidates = list(set(candidates))
candidates = [c for c in candidates if c and len(c) > 0]

print(f"Generated {len(candidates)} password candidates from puzzle image")
print(f"\nFirst 30 candidates:")
for i, c in enumerate(candidates[:30], 1):
    print(f"  {i}. {c[:60]}...")

# Try as passwords
print("\n" + "=" * 70)
print("TRYING ALL PUZZLE IMAGE PASSWORDS")
print("=" * 70)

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
            if (i + 1) % 50 == 0:
                print(f"  Tested {i+1}/{len(candidates)}...")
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
    print(f"\n✗ None of the {len(candidates)} puzzle image passwords worked.")
    print("\nWe've now tried over 800 passwords total!")
    print("The password must be something very specific we haven't thought of.")

print("\n" + "=" * 70)




