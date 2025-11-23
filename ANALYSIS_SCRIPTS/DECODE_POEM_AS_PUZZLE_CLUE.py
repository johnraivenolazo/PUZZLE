#!/usr/bin/env python3
"""
Decode the poem as a PUZZLE CLUE - not just for password
What does "words they left behind" actually mean?
"""

print("=" * 70)
print("DECODING POEM AS PUZZLE CLUE")
print("=" * 70)

# The poem from the image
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

lines = [
    "The hawk saw first, perched high",
    "The fox deceived next, grinning wit",
    "The wolf hunted third, circling the wak",
    "The bear slept fourth, dreaming what wes",
    "The eagle fell last, wings broken, bleak",
]

animals = ["hawk", "fox", "wolf", "bear", "eagle"]

print("\n" + "=" * 70)
print("ANALYZING: 'speak the words they left behind'")
print("=" * 70)

# Method 1: LAST WORDS of each line (literally "left behind" at the end)
print("\n1. LAST WORDS (words 'left behind' at end of line):")
print("-" * 70)
last_words = [line.split()[-1] for line in lines]
print(f"Order: {animals}")
print(f"Last words: {last_words}")
print(f"\nResult: {' '.join(last_words)}")
print(f"Or as password: {''.join(last_words)}")
print(f"Or with separators: {'_'.join(last_words)}")

# Method 2: TRUNCATED WORDS (wak, wes - these were cut off/left behind!)
print("\n2. TRUNCATED WORDS (wak, wes - cut off, 'left behind' incomplete):")
print("-" * 70)
print("Line 3: 'wak' - might be 'wake', 'weak', 'walk'")
print("Line 4: 'wes' - might be 'was', 'west', 'we saw'")
print("\nMaybe complete them first? Or use truncated as-is?")

# Method 3: WORDS AFTER EACH ANIMAL (what they "left behind" as clues)
print("\n3. WORDS AFTER ANIMAL NAME (what they left as clues):")
print("-" * 70)
for i, (line, animal) in enumerate(zip(lines, animals), 1):
    words = line.split()
    # Find position of animal
    try:
        animal_idx = next(idx for idx, w in enumerate(words) if animal in w.lower())
        words_after = words[animal_idx+1:]
        print(f"{i}. {animal.upper()}: {' '.join(words_after)}")
    except:
        print(f"{i}. {animal.upper()}: {line}")

# Method 4: KEYWORDS (main action/noun from each line)
print("\n4. KEYWORDS (main words from each line):")
print("-" * 70)
keywords = []
for line in lines:
    words = line.lower().split()
    # Skip: the, a, an, in, on, at, to, for, of, with, by, what
    skip = {'the', 'a', 'an', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'what'}
    important = [w for w in words if w not in skip]
    # Take key words (skip animal, take action/object)
    if len(important) >= 2:
        keywords.append(important[1])  # First word after animal
    elif important:
        keywords.append(important[0])

print(f"Keywords: {keywords}")
print(f"Result: {' '.join(keywords)}")

# Method 5: FIRST LETTERS of last words
print("\n5. FIRST LETTERS OF LAST WORDS:")
print("-" * 70)
initials = ''.join([w[0] for w in last_words])
print(f"Initials: {initials}")
print(f"Spells: {initials}")

# Method 6: THE ACTUAL TRUNCATED WORDS (wak + wes)
print("\n6. THE TRUNCATED WORDS (wak + wes - these are incomplete!):")
print("-" * 70)
print("Maybe the password is these two words combined/completed?")
print(f"'wak' + 'wes' = 'wakwes'")
print("Or complete them: 'wake' + 'was' = 'wakewas'")
print("Or: 'wake' + 'we saw' = 'wakewesaw'")

# Method 7: EXTRACT FROM FRAMES (maybe frames contain the actual words!)
print("\n7. EXTRACT FROM FRAMES (maybe the 5 frames contain hidden text!):")
print("-" * 70)
print("The poem says 'the words they left behind'")
print("Maybe each frame (hawk, fox, wolf, bear, eagle) contains a hidden word!")
print("We need to extract text from each frame in order!")

# Method 8: COMBINE APPROACHES
print("\n8. COMBINING ALL CLUES:")
print("-" * 70)
print("Order: hawk -> fox -> wolf -> bear -> eagle")
print("Last words: high, wit, wak, wes, bleak")
print("\nPossible combinations:")
print(f"  - All last words: {' '.join(last_words)}")
print(f"  - Only truncated: wak + wes = wakwes")
print(f"  - Completed truncated: wake + was = wakewas")
print(f"  - First letters: {initials}")
print(f"  - Keywords: {' '.join(keywords)}")

print("\n" + "=" * 70)
print("NEXT STEP: Extract actual text from the 5 frames!")
print("=" * 70)
print("\nThe frames might contain the ACTUAL words they left behind!")
print("We need to extract text/data from:")
print("  1. frame_1_hawk_enhanced.png")
print("  2. frame_2_fox_enhanced.png")
print("  3. frame_3_wolf_enhanced.png")
print("  4. frame_4_bear_enhanced.png")
print("  5. frame_5_eagle_enhanced.png")
print("\nMaybe each frame has a hidden word when combined or analyzed!")


