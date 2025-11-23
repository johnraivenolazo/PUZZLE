#!/usr/bin/env python3
"""
Combine all hex reference numbers to see if they form a file
And check for hidden patterns that might appear in PDF
"""

import csv
import binascii

print("=" * 70)
print("COMBINING HEX REFERENCE NUMBERS")
print("=" * 70)

with open("spreadsheet_data.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    rows = list(reader)

# Skip header
data_rows = rows[1:]

# Collect all hex strings from Column E (index 4)
hex_data = []
for i, row in enumerate(data_rows):
    if len(row) >= 5:
        ref = row[4]
        # Clean up hex string
        clean_hex = ref.strip()
        if clean_hex:
            hex_data.append(clean_hex)
            # print(f"Row {i+2}: {clean_hex[:20]}...")

print(f"\nFound {len(hex_data)} hex strings")

# Combine them all
combined_hex = "".join(hex_data)
print(f"Total hex length: {len(combined_hex)}")

# Try to save as binary file
try:
    binary_data = binascii.unhexlify(combined_hex)
    
    # Check file signature (magic numbers)
    header = binary_data[:8].hex()
    print(f"\nFile header (first 8 bytes): {header}")
    
    # Common signatures
    signatures = {
        "89504e47": "PNG Image",
        "ffd8ffe0": "JPEG Image",
        "25504446": "PDF Document",
        "504b0304": "ZIP Archive",
        "52617221": "RAR Archive",
        "494433": "MP3 Audio",
        "7f454c46": "ELF Executable",
    }
    
    found_sig = False
    for sig, type_name in signatures.items():
        if header.startswith(sig):
            print(f"✓✓✓ MATCH FOUND: {type_name}")
            found_sig = True
            
    if not found_sig:
        print("Unknown file type based on header")
        
    # Save to file
    with open("extracted_from_sheet.bin", "wb") as f:
        f.write(binary_data)
    print(f"\n✓ Saved combined data to: extracted_from_sheet.bin")
    
except binascii.Error as e:
    print(f"\n✗ Error converting hex to binary: {e}")
    print("Some reference numbers might not be valid hex.")
    
    # Try to find non-hex rows
    print("\nChecking for non-hex rows:")
    for i, h in enumerate(hex_data):
        try:
            binascii.unhexlify(h)
        except:
            print(f"Row {i+2} is NOT valid hex: {h}")

print("\n" + "=" * 70)
print("CHECKING FOR 'HIDDEN' DATA IN TEXT")
print("=" * 70)

# Combine all notes
notes = [row[3] for row in data_rows if len(row) >= 4]
all_notes = " ".join(notes)
print(f"\nCombined Notes length: {len(all_notes)}")

# Check for acrostic (first letter of each note)
first_letters = "".join([n[0] for n in notes if n])
print(f"\nAcrostic (First letters): {first_letters}")

# Check for capital letters in notes
capitals = "".join([c for c in all_notes if c.isupper()])
print(f"Capitals only: {capitals}")

print("\n" + "=" * 70)




