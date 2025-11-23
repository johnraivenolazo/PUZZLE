#!/usr/bin/env python3
"""
Final decoding attempt - extracting letters from key words
"""

animals = ["hawk", "fox", "wolf", "bear", "eagle"]
numbers = [8, 31, 98, 11, 12]

# Based on the riddle, what did each animal "leave behind"?
# Let's identify key words for each:

# "The hawk saw first" - key word: "saw"
# "The fox deceived next" - key word: "deceived"  
# "The wolf hunted third" - key word: "hunted"
# "The bear slept fourth" - key word: "slept"
# "The eagle fell last" - key word: "fell"

key_words = ["saw", "deceived", "hunted", "slept", "fell"]

print("=" * 60)
print("FINAL DECODING - EXTRACTING FROM KEY WORDS")
print("=" * 60)

result = []
for i, (animal, num, word) in enumerate(zip(animals, numbers, key_words)):
    word_upper = word.upper()
    print(f"\n{animal.upper()}:")
    print(f"  Key word: '{word}'")
    print(f"  Number: {num}")
    print(f"  Word length: {len(word)}")
    
    # Try extracting letter at position num
    if num <= len(word):
        letter = word_upper[num - 1]
        print(f"  Letter at position {num}: '{letter}'")
        result.append(letter)
    else:
        # Use modulo
        pos = (num - 1) % len(word)
        letter = word_upper[pos]
        print(f"  Letter at position {num} (mod {len(word)} = {pos+1}): '{letter}'")
        result.append(letter)

print(f"\n{'='*60}")
print(f"RESULT: {''.join(result)}")
print(f"{'='*60}")

# Try alternative: maybe the numbers refer to something else
print("\n\nAlternative interpretations:")

# What if we extract from the full phrases?
phrases = [
    "saw first perched high above",
    "deceived next grinning with false love", 
    "hunted third circling the weak",
    "slept fourth dreaming what we seek",
    "fell last wings broken bleak"
]

print("\n1. From full phrases (spaces removed):")
result2 = []
for animal, num, phrase in zip(animals, numbers, phrases):
    text = phrase.replace(" ", "").upper()
    pos = (num - 1) % len(text)
    letter = text[pos]
    print(f"  {animal}: position {num} -> '{letter}'")
    result2.append(letter)
print(f"  Result: {''.join(result2)}")

# What if we count from the animal name itself?
print("\n2. From animal names:")
result3 = []
for animal, num in zip(animals, numbers):
    name_upper = animal.upper()
    pos = (num - 1) % len(name_upper)
    letter = name_upper[pos]
    print(f"  {animal}: position {num} -> '{letter}'")
    result3.append(letter)
print(f"  Result: {''.join(result3)}")

# What if numbers represent alphabet positions (mod 26)?
print("\n3. As alphabet positions (mod 26):")
result4 = []
alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
for animal, num in zip(animals, numbers):
    pos = (num - 1) % 26
    letter = alphabet[pos]
    print(f"  {animal}: {num} -> {pos+1} -> '{letter}'")
    result4.append(letter)
print(f"  Result: {''.join(result4)}")

# Check if any result forms a word or meaningful phrase
print("\n\nChecking if results form words/phrases:")
results = {
    "Key words": ''.join(result),
    "Full phrases": ''.join(result2), 
    "Animal names": ''.join(result3),
    "Alphabet positions": ''.join(result4)
}

for method, res in results.items():
    print(f"\n{method}: {res}")
    # Try to see if it's an anagram or can be rearranged
    # For now, just check if it looks like it could be instructions-related
    res_lower = res.lower()
    if 'submit' in res_lower or 'send' in res_lower or 'pass' in res_lower or 'url' in res_lower:
        print(f"  -> Contains instruction-related word!")

print("\n" + "=" * 60)




