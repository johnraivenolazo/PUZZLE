#!/usr/bin/env python3
"""
Comprehensive filename decoding for F89E9HWEFLKJ32
Try ALL possible decoding methods
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import binascii
import base64
import re
from urllib.parse import unquote

def decode_filename_comprehensive(filename):
    """Try all possible decoding methods"""
    print(f"Comprehensive Filename Decoding: {filename}")
    print("="*60)
    
    results = []
    
    # Remove extensions
    base = filename.replace('.zip', '').replace('.pdf', '').upper()
    print(f"Base filename: {base}\n")
    
    # Method 1: Direct hex decode (if even length)
    print("=== Method 1: Hex Decode ===")
    if len(base) % 2 == 0:
        try:
            decoded = binascii.unhexlify(base).decode('utf-8', errors='ignore')
            if any(c.isprintable() and c.isalnum() for c in decoded):
                print(f"✓ Decoded: {decoded}")
                results.append(('hex', decoded))
            else:
                print(f"✗ Not readable: {decoded[:50]}")
        except:
            print("✗ Invalid hex")
    else:
        # Try padding
        for pad in ['0', 'F', 'A']:
            try:
                padded = base + pad
                decoded = binascii.unhexlify(padded).decode('utf-8', errors='ignore')
                if any(c.isprintable() and c.isalnum() for c in decoded):
                    print(f"✓ With padding '{pad}': {decoded}")
                    results.append(('hex_padded', decoded))
            except:
                pass
    
    # Method 2: Base64 decode
    print("\n=== Method 2: Base64 Decode ===")
    for padding in range(4):
        try:
            padded = base + '=' * padding
            decoded = base64.b64decode(padded).decode('utf-8', errors='ignore')
            if any(c.isprintable() and c.isalnum() for c in decoded):
                print(f"✓ With {padding} padding: {decoded}")
                results.append(('base64', decoded))
        except:
            pass
    
    # Method 3: Base32 decode
    print("\n=== Method 3: Base32 Decode ===")
    try:
        import base64 as b64
        for padding in range(8):
            try:
                padded = base + '=' * padding
                decoded = b64.b32decode(padded).decode('utf-8', errors='ignore')
                if any(c.isprintable() and c.isalnum() for c in decoded):
                    print(f"✓ With {padding} padding: {decoded}")
                    results.append(('base32', decoded))
            except:
                pass
    except:
        print("✗ Base32 decode failed")
    
    # Method 4: URL decode
    print("\n=== Method 4: URL Decode ===")
    try:
        decoded = unquote(base)
        if decoded != base and any(c.isprintable() for c in decoded):
            print(f"✓ Decoded: {decoded}")
            results.append(('url', decoded))
        else:
            print("✗ No URL encoding")
    except:
        print("✗ URL decode failed")
    
    # Method 5: Split into parts and decode
    print("\n=== Method 5: Split & Decode Parts ===")
    # Try different splits
    splits = [
        (base[:5], base[5:]),  # F89E9 + HWEFLKJ32
        (base[:6], base[6:]),  # F89E9H + WEFLKJ32
        (base[:7], base[7:]),  # F89E9HW + EFLKJ32
        (base[:8], base[8:]),  # F89E9HWE + FLKJ32
        (base[:5], base[5:10], base[10:]),  # F89E9 + HWEFL + KJ32
    ]
    
    for i, parts in enumerate(splits):
        print(f"\nSplit {i+1}: {parts}")
        decoded_parts = []
        for part in parts:
            # Try hex
            if len(part) % 2 == 0:
                try:
                    d = binascii.unhexlify(part).decode('utf-8', errors='ignore')
                    if any(c.isprintable() for c in d):
                        decoded_parts.append(d)
                        continue
                except:
                    pass
            # Try base64
            try:
                for p in range(4):
                    d = base64.b64decode(part + '='*p).decode('utf-8', errors='ignore')
                    if any(c.isprintable() for c in d):
                        decoded_parts.append(d)
                        break
            except:
                pass
            decoded_parts.append(part)  # Keep original if can't decode
        
        if len(decoded_parts) > 0:
            combined = ' '.join(decoded_parts)
            if any(c.isalpha() for c in combined):
                print(f"  → {combined}")
                results.append(('split', combined))
    
    # Method 6: Caesar cipher / ROT
    print("\n=== Method 6: Caesar Cipher (ROT) ===")
    for rot in range(1, 26):
        decoded = ''.join(
            chr((ord(c) - ord('A') + rot) % 26 + ord('A')) if c.isalpha() else c
            for c in base
        )
        if any(c.isalpha() for c in decoded):
            # Check if it looks like a word
            if re.search(r'[A-Z]{3,}', decoded):
                print(f"✓ ROT{rot}: {decoded}")
                results.append(('rot', decoded))
    
    # Method 7: Reverse
    print("\n=== Method 7: Reverse ===")
    reversed_name = base[::-1]
    print(f"Reversed: {reversed_name}")
    # Try decoding reversed
    if len(reversed_name) % 2 == 0:
        try:
            decoded = binascii.unhexlify(reversed_name).decode('utf-8', errors='ignore')
            if any(c.isprintable() for c in decoded):
                print(f"✓ Reversed hex: {decoded}")
                results.append(('reversed_hex', decoded))
        except:
            pass
    
    # Method 8: Look for patterns
    print("\n=== Method 8: Pattern Analysis ===")
    print(f"Length: {len(base)}")
    print(f"Characters: {set(base)}")
    print(f"Has numbers: {any(c.isdigit() for c in base)}")
    print(f"Has letters: {any(c.isalpha() for c in base)}")
    
    # Check if it's a mix of hex
    hex_chars = set('0123456789ABCDEF')
    if all(c in hex_chars for c in base):
        print("✓ All characters are valid hex")
        # Try interpreting as hex pairs
        hex_pairs = [base[i:i+2] for i in range(0, len(base), 2)]
        print(f"Hex pairs: {hex_pairs}")
        try:
            decoded = ''.join(chr(int(pair, 16)) for pair in hex_pairs)
            if any(c.isprintable() for c in decoded):
                print(f"✓ As hex pairs: {decoded}")
                results.append(('hex_pairs', decoded))
        except:
            pass
    
    # Method 9: Try as password directly
    print("\n=== Method 9: Use as Password ===")
    print(f"✓ Original: {base}")
    print(f"✓ Lowercase: {base.lower()}")
    print(f"✓ Mixed case variations:")
    print(f"  - {base[:8].lower()}{base[8:]}")
    print(f"  - {base[:5]}{base[5:].lower()}")
    
    results.append(('original', base))
    results.append(('lowercase', base.lower()))
    
    return results

def main():
    filename = "F89E9HWEFLKJ32"
    results = decode_filename_comprehensive(filename)
    
    # Save results
    output_file = "FINDINGS/FILENAME_DECODE_COMPREHENSIVE.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("Comprehensive Filename Decoding Results\n")
        f.write("="*60 + "\n\n")
        f.write(f"Filename: {filename}\n\n")
        f.write("All decoded variations:\n")
        for method, decoded in results:
            f.write(f"  {method}: {decoded}\n")
    
    print(f"\n✓ Results saved to {output_file}")
    print(f"\nFound {len(results)} possible decodings")

if __name__ == "__main__":
    main()


