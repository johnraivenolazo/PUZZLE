#!/usr/bin/env python3
"""
Try to find meaningful words from decoded letters
"""

from itertools import permutations

# All possible decoded results
results = {
    "HETKL": "Alphabet positions (mod 26)",
    "AEUSL": "Key words extraction", 
    "TOTHG": "Full phrases extraction",
    "KFOAA": "Animal names extraction"
}

print("=" * 60)
print("ANAGRAM & WORD FORMATION ATTEMPTS")
print("=" * 60)

# Common submission-related words to check against
submission_words = [
    "submit", "send", "pass", "upload", "email", "link", "url",
    "drive", "google", "folder", "file", "form", "entry"
]

for result, method in results.items():
    print(f"\n{method}: {result}")
    letters = result.lower()
    
    # Check if any submission word can be formed (checking substrings)
    print("  Checking for submission-related substrings...")
    found = []
    for word in submission_words:
        if all(letters.count(c) >= word.count(c) for c in set(word)):
            found.append(word)
    if found:
        print(f"    Can form: {', '.join(found)}")
    
    # Try all permutations (only for shorter strings to avoid timeout)
    if len(result) <= 5:
        print(f"  All {len(result)}-letter permutations (first 20):")
        perms = list(permutations(letters))
        # Show first 20
        for perm in perms[:20]:
            word = ''.join(perm)
            # Check if it's a real word (simple check)
            if word in submission_words:
                print(f"    FOUND: {word}")
    
    # Check if result could be part of a URL path
    print(f"  As URL component: /{result.lower()}")
    print(f"  As parameter: ?code={result}")

print("\n" + "=" * 60)
print("TRY THESE AS SOLUTIONS:")
print("=" * 60)
for result, method in results.items():
    print(f"\n{method}:")
    print(f"  1. Use '{result}' as code/password")
    print(f"  2. Append to URL: ...drive_link#{result}")
    print(f"  3. Try as path: .../{result.lower()}")
    print(f"  4. Check Google Drive for file named '{result}'")

print("\n" + "=" * 60)




