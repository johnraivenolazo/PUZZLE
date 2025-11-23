#!/usr/bin/env python3
"""
Puzzle Analysis Script
Analyzes the filename and image to find hidden clues
"""

filename = "u8x31u98x11xx12.png"
print(f"Filename: {filename}\n")

# Extract all numbers from filename
import re
numbers = re.findall(r'\d+', filename)
print(f"Extracted numbers: {numbers}")
print(f"As integers: {[int(n) for n in numbers]}\n")

# Try various decoding methods
print("=" * 50)
print("DECODING ATTEMPTS:")
print("=" * 50)

# Method 1: ASCII codes
print("\n1. ASCII codes:")
for num in numbers:
    try:
        char = chr(int(num))
        print(f"  {num} -> ASCII: '{char}' (code {int(num)})")
    except:
        print(f"  {num} -> Invalid ASCII")

# Method 2: Alphabet positions (1-26)
print("\n2. Alphabet positions:")
alphabet = 'abcdefghijklmnopqrstuvwxyz'
for num in numbers:
    try:
        pos = int(num)
        if 1 <= pos <= 26:
            char = alphabet[pos - 1]
            print(f"  {num} -> Letter: '{char.upper()}' (position {pos})")
        else:
            print(f"  {num} -> Out of range (not 1-26)")
    except:
        pass

# Method 3: Unicode/hex interpretation
print("\n3. Hex interpretation:")
for num in numbers:
    try:
        hex_val = hex(int(num))
        print(f"  {num} -> Hex: {hex_val}")
    except:
        pass

# Method 4: Pattern in filename
print("\n4. Filename pattern analysis:")
pattern = filename.replace('.png', '')
print(f"  Pattern: {pattern}")
print(f"  Length: {len(pattern)}")
print(f"  Split by 'x': {pattern.split('x')}")
print(f"  Split by 'u': {re.split(r'u+', pattern)}")

# Method 5: The riddle mentions 5 animals in order
print("\n5. Riddle animals (in order):")
animals = ["hawk", "fox", "wolf", "bear", "eagle"]
print(f"  Animals: {animals}")
print(f"  Number of animals: {len(animals)}")
print(f"  Numbers extracted: {len(numbers)}")

# Method 6: Try to map numbers to animal names
print("\n6. Mapping numbers to animals:")
if len(numbers) >= len(animals):
    for i, animal in enumerate(animals):
        if i < len(numbers):
            num = int(numbers[i])
            print(f"  {animal}: {num}")
            # Try as position in animal name
            if num <= len(animal):
                letter = animal[num - 1] if num > 0 else animal[0]
                print(f"    -> Letter at position {num}: '{letter}'")

# Method 7: URL encoding pattern
print("\n7. URL/Unicode encoding pattern:")
# u8x31 might mean %u0031 or \u0031
unicode_pattern = pattern.replace('u', '\\u').replace('x', '')
print(f"  As Unicode escape: {unicode_pattern}")
try:
    decoded = pattern.encode().decode('unicode_escape')
    print(f"  Decoded: {decoded}")
except:
    print("  Failed to decode")

# Method 8: Sum/difference pattern
print("\n8. Mathematical patterns:")
nums = [int(n) for n in numbers]
if len(nums) >= 2:
    print(f"  Sum: {sum(nums)}")
    print(f"  Product: {eval('*'.join(map(str, nums)))}")
    print(f"  Differences: {[nums[i+1]-nums[i] for i in range(len(nums)-1)]}")

print("\n" + "=" * 50)
print("ANALYSIS COMPLETE")
print("=" * 50)




