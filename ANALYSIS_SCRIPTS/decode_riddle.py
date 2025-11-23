#!/usr/bin/env python3
"""
Decode the riddle puzzle
"""

# From the riddle in the image
animals = ["hawk", "fox", "wolf", "bear", "eagle"]
numbers = [8, 31, 98, 11, 12]

# Key words/phrases from the riddle
riddle_words = {
    "hawk": "saw first perched high above",
    "fox": "deceived next grinning with false love",
    "wolf": "hunted third circling the weak",
    "bear": "slept fourth dreaming what we seek",
    "eagle": "fell last wings broken bleak"
}

print("=" * 60)
print("RIDDLE ANALYSIS")
print("=" * 60)

# Method 1: Extract letters from animal names using numbers
print("\n1. Extracting letters from animal names (positions):")
result1 = []
for animal, num in zip(animals, numbers):
    name = animal.upper()
    if num <= len(name):
        letter = name[num - 1] if num > 0 else name[0]
        result1.append(letter)
        print(f"  {animal:8s}: position {num:2d} -> '{letter}'")
    else:
        # Try modulo
        pos = (num - 1) % len(name)
        letter = name[pos]
        result1.append(letter)
        print(f"  {animal:8s}: position {num:2d} (mod {len(name)}) -> '{letter}'")
print(f"\n  Result: {''.join(result1)}")

# Method 2: Extract letters from riddle words using numbers
print("\n2. Extracting letters from riddle words (positions):")
result2 = []
for animal, num in zip(animals, numbers):
    words = riddle_words[animal].replace(" ", "")
    words_upper = words.upper()
    if num <= len(words_upper):
        letter = words_upper[num - 1] if num > 0 else words_upper[0]
        result2.append(letter)
        print(f"  {animal:8s}: position {num:2d} in '{words[:30]}...' -> '{letter}'")
    else:
        pos = (num - 1) % len(words_upper)
        letter = words_upper[pos]
        result2.append(letter)
        print(f"  {animal:8s}: position {num:2d} (mod {len(words_upper)}) -> '{letter}'")
print(f"\n  Result: {''.join(result2)}")

# Method 3: Alphabet position interpretation
print("\n3. Alphabet position interpretation:")
result3 = []
alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
for animal, num in zip(animals, numbers):
    if 1 <= num <= 26:
        letter = alphabet[num - 1]
        result3.append(letter)
        print(f"  {animal:8s}: {num:2d} -> '{letter}' (alphabet position)")
    else:
        # Try modulo 26
        pos = (num - 1) % 26
        letter = alphabet[pos]
        result3.append(letter)
        print(f"  {animal:8s}: {num:2d} -> '{letter}' (mod 26, position {pos+1})")
print(f"\n  Result: {''.join(result3)}")

# Method 4: Numbers as ASCII codes
print("\n4. ASCII code interpretation:")
result4 = []
for animal, num in zip(animals, numbers):
    if 32 <= num <= 126:  # Printable ASCII
        char = chr(num)
        result4.append(char)
        print(f"  {animal:8s}: {num:3d} -> '{char}' (ASCII)")
    else:
        result4.append('?')
        print(f"  {animal:8s}: {num:3d} -> Non-printable")
print(f"\n  Result: {''.join(result4)}")

# Method 5: Try word-based extraction (first letter of key words)
print("\n5. Key word first letters:")
key_words = ["saw", "deceived", "hunted", "slept", "fell"]
result5 = [word[0].upper() for word in key_words]
print(f"  {result5}")
print(f"  Result: {''.join(result5)}")

# Method 6: Numbers might be positions in a combined string
print("\n6. Combined riddle text extraction:")
combined_text = " ".join(riddle_words.values()).replace(" ", "").upper()
print(f"  Combined text length: {len(combined_text)}")
print(f"  Combined text (first 50 chars): {combined_text[:50]}...")
result6 = []
for animal, num in zip(animals, numbers):
    if num <= len(combined_text):
        letter = combined_text[num - 1] if num > 0 else combined_text[0]
        result6.append(letter)
        print(f"  {animal:8s}: position {num:2d} -> '{letter}'")
    else:
        pos = (num - 1) % len(combined_text)
        letter = combined_text[pos]
        result6.append(letter)
        print(f"  {animal:8s}: position {num:2d} (mod) -> '{letter}'")
print(f"\n  Result: {''.join(result6)}")

print("\n" + "=" * 60)
print("MOST LIKELY SOLUTION (alphabet positions with mod 26):")
print("=" * 60)
print(f"Result: {''.join(result3)}")
print("=" * 60)




