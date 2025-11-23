#!/usr/bin/env python3
"""
Try to decode the color code #334DC3 found in zsteg
"""

import binascii

def decode_color_code():
    """Try various ways to decode #334DC3"""
    
    color_code = "334DC3"
    
    print("="*60)
    print("DECODING COLOR CODE #334DC3")
    print("="*60)
    print()
    
    # Method 1: Hex to text
    print("Method 1: Hex to text")
    try:
        decoded = bytes.fromhex(color_code).decode('utf-8', errors='ignore')
        print(f"  {color_code} → {decoded}")
    except Exception as e:
        print(f"  Error: {e}")
    print()
    
    # Method 2: Each byte as ASCII
    print("Method 2: Each byte as ASCII")
    try:
        for i in range(0, len(color_code), 2):
            byte_hex = color_code[i:i+2]
            byte_val = int(byte_hex, 16)
            char = chr(byte_val) if 32 <= byte_val <= 126 else f"\\x{byte_hex}"
            print(f"  {byte_hex} (0x{byte_hex}) → {char}")
    except Exception as e:
        print(f"  Error: {e}")
    print()
    
    # Method 3: RGB values
    print("Method 3: RGB color values")
    try:
        r = int(color_code[0:2], 16)
        g = int(color_code[2:4], 16)
        b = int(color_code[4:6], 16)
        print(f"  RGB: ({r}, {g}, {b})")
        print(f"  As chars: {chr(r) if 32 <= r <= 126 else '?'}, {chr(g) if 32 <= g <= 126 else '?'}, {chr(b) if 32 <= b <= 126 else '?'}")
    except Exception as e:
        print(f"  Error: {e}")
    print()
    
    # Method 4: Try as base64 or other encoding
    print("Method 4: Try as different formats")
    try:
        # Try reversed
        reversed_hex = color_code[::-1]
        decoded_rev = bytes.fromhex(reversed_hex).decode('utf-8', errors='ignore')
        print(f"  Reversed {reversed_hex} → {decoded_rev}")
    except Exception as e:
        print(f"  Error: {e}")
    print()
    
    # Method 5: Try with # prefix
    print("Method 5: With # prefix")
    try:
        full_hex = "334DC3"
        # Try removing first byte
        decoded_no_first = bytes.fromhex(full_hex[2:]).decode('utf-8', errors='ignore')
        print(f"  Without first 2 chars → {decoded_no_first}")
    except Exception as e:
        print(f"  Error: {e}")
    print()
    
    # Method 6: Try as URL or path
    print("Method 6: As URL/path component")
    print(f"  Maybe a file ID? {color_code}")
    print(f"  Or hex string: 0x{color_code}")
    print()
    
    # Method 7: Check if it matches puzzle clues
    print("Method 7: Check against puzzle clues")
    puzzle_clues = ["thedenisopen", "ROAD6120", "den", "bear", "Bearden", "B-12", "B12"]
    print(f"  Does {color_code} match any clue? Checking...")
    for clue in puzzle_clues:
        clue_hex = clue.encode('utf-8').hex()
        if color_code.upper() in clue_hex.upper() or clue_hex.upper() in color_code.upper():
            print(f"    ✓ Possible match with: {clue} (hex: {clue_hex})")
    print()

if __name__ == "__main__":
    decode_color_code()

