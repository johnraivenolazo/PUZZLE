#!/usr/bin/env python3
"""
Analyze H1D-D17-D29-D38-D3NO as stegseek password/pattern or URL
"""

ref_number = "H1D-D17-D29-D38-D3NO"

print("=" * 70)
print("STEGSEEK / LINK PATTERN ANALYSIS")
print("=" * 70)

print(f"\nReference Number: {ref_number}")

print("\n" + "=" * 70)
print("POSSIBILITY 1: STEGSEEK PASSWORD")
print("=" * 70)

# Check if it could be used as stegseek password
print("\nAs Stegseek Password:")
print(f"  Password: {ref_number}")
print(f"  Length: {len(ref_number)} characters")

# Try variations for stegseek
variations = [
    ref_number,                           # Original
    ref_number.replace('-', ''),          # Remove dashes
    ref_number.replace('-', '_'),         # Replace dashes with underscores
    ref_number.lower(),                   # Lowercase
    ref_number.replace('-', '').lower(),  # Remove dashes + lowercase
]

print("\nVariations to try with stegseek:")
for i, var in enumerate(variations, 1):
    print(f"  {i}. {var}")

print("\n" + "=" * 70)
print("POSSIBILITY 2: URL PATTERN / LINK")
print("=" * 70)

# Check if it forms a URL pattern
print("\nAs URL Pattern:")

# Try different URL constructions
base_urls = [
    f"https://{ref_number}.com",
    f"https://{ref_number}.net",
    f"https://{ref_number.replace('-', '')}.com",
    f"https://drive.google.com/file/d/{ref_number}",
    f"https://drive.google.com/file/d/{ref_number.replace('-', '')}",
    f"https://forms.gle/{ref_number.replace('-', '')}",
    f"https://bit.ly/{ref_number.replace('-', '')}",
    f"https://tinyurl.com/{ref_number.replace('-', '')}",
]

print("\nPossible URL constructions:")
for i, url in enumerate(base_urls, 1):
    print(f"  {i}. {url}")

# Try decoding if it's encoded
print("\n" + "=" * 70)
print("POSSIBILITY 3: ENCODED DATA")
print("=" * 70)

# Check if it could be decoded
print("\nPattern analysis:")
print(f"  Format: [Letter][Number][Letter]-[Letter][Number]-[Letter][Number]-[Letter][Number]-[Letter][Number][Letter]")

# Extract letters and numbers
import re
letters = re.findall(r'[A-Za-z]', ref_number)
numbers = re.findall(r'\d+', ref_number)

print(f"\nLetters extracted: {letters}")
print(f"Numbers extracted: {numbers}")

# Try to form words or patterns
print(f"\nLetter pattern: {''.join(letters)}")
print(f"Number pattern: {''.join(numbers)}")

# Check if letters form a word
letter_string = ''.join(letters)
print(f"\nLetter string: {letter_string}")

print("\n" + "=" * 70)
print("POSSIBILITY 4: BASE64 OR OTHER ENCODING")
print("=" * 70)

import base64

# Try base64 encoding/decoding
try:
    # Remove dashes for encoding
    clean = ref_number.replace('-', '')
    encoded = base64.b64encode(clean.encode()).decode()
    print(f"\nAs Base64 encoded: {encoded}")
    
    # Try decoding as if it's base64
    try:
        decoded = base64.b64decode(clean + '==').decode('utf-8', errors='ignore')
        print(f"Decoded (if base64): {decoded}")
    except:
        print("Not valid base64")
except:
    pass

print("\n" + "=" * 70)
print("HOW TO USE WITH STEGSEEK")
print("=" * 70)

print("\nCommand format:")
print(f"  stegseek [image_file] [wordlist]")
print(f"  stegseek [image_file] -p \"{ref_number}\"")
print(f"  stegseek [image_file] -p \"{ref_number.replace('-', '')}\"")

print("\nSpecific commands:")
print(f"\n1. Try as password:")
print(f"   stegseek u8x31u98x11xx12.png -p \"{ref_number}\"")

print(f"\n2. Try without dashes:")
print(f"   stegseek u8x31u98x11xx12.png -p \"{ref_number.replace('-', '')}\"")

print(f"\n3. Try lowercase:")
print(f"   stegseek u8x31u98x11xx12.png -p \"{ref_number.lower()}\"")

print(f"\n4. Try with wordlist (create temp wordlist):")
print(f"   echo \"{ref_number}\" > temp_wordlist.txt")
print(f"   stegseek u8x31u98x11xx12.png temp_wordlist.txt")

print("\n" + "=" * 70)
print("RECOMMENDATION")
print("=" * 70)

print("\n1. Try as stegseek password on the image:")
print(f"   stegseek u8x31u98x11xx12.png -p \"{ref_number}\"")

print("\n2. Try as URL pattern:")
print(f"   Check: https://forms.gle/{ref_number.replace('-', '')}")
print(f"   Or: https://drive.google.com/file/d/{ref_number.replace('-', '')}")

print("\n3. Try variations:")
print(f"   - {ref_number.replace('-', '')}")
print(f"   - {ref_number.lower()}")
print(f"   - {ref_number.replace('-', '_')}")

print("\n" + "=" * 70)




