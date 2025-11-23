#!/usr/bin/env python3
"""
Decode hex-encoded reference numbers from the spreadsheet
"""

print("=" * 70)
print("DECODING HEX-ENCODED REFERENCE NUMBERS")
print("=" * 70)

# Hex-encoded reference numbers from key cells
hex_refs = {
    "D3 (Sarah)": "7C2D1F9E0B8A3C5D6E1F4B7C2A0D8E3F",
    "D17 (Avery - Check)": "68747470733A2F2F64726976652E676F6F676C652E636F6D2F66696C652F642F314F6561354B",
    "D29 (Alex - Camera)": "5162694175553963736B7147",
    "D38 (Zoe - Recovery)": "6F75373336584E4B5A644474656B342F766965773F7573703D73686172696E67",
    "Row 15 (Lucas - Shadows)": "66616365626F6F6B2E636F6D2E636F6D2E636F6D0A",
    "Row 19 (Daniel - Footage)": "68747470733A2F2F796F75747562652E636F6D2F",
}

print("\nDecoding hex-encoded reference numbers...\n")

for cell_name, hex_string in hex_refs.items():
    print(f"{'='*70}")
    print(f"{cell_name}:")
    print(f"Hex: {hex_string[:50]}..." if len(hex_string) > 50 else f"Hex: {hex_string}")
    
    try:
        # Convert hex to bytes
        hex_bytes = bytes.fromhex(hex_string)
        
        # Try to decode as UTF-8
        try:
            decoded = hex_bytes.decode('utf-8')
            print(f"✓ Decoded (UTF-8): {decoded}")
            
            # Check if it's a URL
            if decoded.startswith('http://') or decoded.startswith('https://'):
                print(f"✓✓✓ URL FOUND: {decoded}")
            
        except UnicodeDecodeError:
            print(f"✗ Not valid UTF-8")
            
            # Try ASCII
            try:
                decoded = hex_bytes.decode('ascii', errors='ignore')
                if decoded and len(decoded.strip()) > 0:
                    print(f"✓ Decoded (ASCII): {decoded}")
            except:
                print(f"✗ Not valid ASCII")
        
        # Show raw bytes (first 100)
        print(f"Bytes (hex): {hex_bytes[:50].hex() if len(hex_bytes) > 50 else hex_bytes.hex()}")
        
    except ValueError as e:
        print(f"✗ Invalid hex: {e}")

print("\n" + "=" * 70)
print("SPECIAL FOCUS: KEY CELLS FROM REFERENCE NUMBER")
print("=" * 70)

# Focus on the cells from reference number
key_cells = {
    "D17 - Check": "68747470733A2F2F64726976652E676F6F676C652E636F6D2F66696C652F642F314F6561354B",
    "D29 - Camera": "5162694175553963736B7147",
    "D38 - Recovery": "6F75373336584E4B5A644474656B342F766965773F7573703D73686172696E67",
}

print("\nKey cells from reference number H1D-D17-D29-D38-D3N_:\n")

for cell_name, hex_string in key_cells.items():
    print(f"{cell_name}:")
    try:
        hex_bytes = bytes.fromhex(hex_string)
        decoded = hex_bytes.decode('utf-8')
        print(f"  ✓ Decoded: {decoded}")
        
        if decoded.startswith('http://') or decoded.startswith('https://'):
            print(f"  ✓✓✓ LINK: {decoded}")
        else:
            # Try base64 or other encodings
            import base64
            try:
                base64_decoded = base64.b64decode(decoded + '==').decode('utf-8', errors='ignore')
                if base64_decoded and len(base64_decoded.strip()) > 0:
                    print(f"  Base64 decoded: {base64_decoded}")
            except:
                pass
    except Exception as e:
        print(f"  ✗ Error: {e}")
    print()

print("=" * 70)




