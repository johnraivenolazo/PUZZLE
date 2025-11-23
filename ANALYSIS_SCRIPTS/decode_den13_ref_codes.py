#!/usr/bin/env python3
"""
DECODE REF CODES FROM DEN 13 SHEET - These might contain links or clues!
"""

import openpyxl
import binascii
import re

print("=" * 70)
print("DECODING REF CODES FROM DEN 13 SIGHTING REPORT")
print("=" * 70)

xlsx_path = "Northern Forest Disappearances - 2024.xlsx"
wb = openpyxl.load_workbook(xlsx_path, data_only=True)

if 'Den 13 Sighting Report' in wb.sheetnames:
    den13_sheet = wb['Den 13 Sighting Report']
    
    print("\nDecoding REF codes from Den 13 sheet:\n")
    
    ref_codes = []
    for row_idx in range(2, den13_sheet.max_row + 1):  # Skip header
        ref_cell = den13_sheet.cell(row=row_idx, column=7)  # Column G (REF Code)
        notes_cell = den13_sheet.cell(row=row_idx, column=6)  # Column F (Notes)
        
        if ref_cell.value:
            ref_code = str(ref_cell.value).strip()
            notes = str(notes_cell.value).strip() if notes_cell.value else ""
            
            print(f"Row {row_idx}:")
            print(f"  Notes: {notes}")
            print(f"  REF Code: {ref_code[:60]}...")
            
            # Try to decode hex
            hex_clean = ''.join(c for c in ref_code if c in '0123456789ABCDEFabcdef')
            if len(hex_clean) >= 20:  # Minimum length for meaningful data
                try:
                    # Ensure even length
                    if len(hex_clean) % 2 != 0:
                        hex_clean = '0' + hex_clean
                    
                    decoded = binascii.unhexlify(hex_clean).decode('utf-8', errors='ignore')
                    if decoded.isprintable() and len(decoded) > 3:
                        print(f"  ✓ Decoded: {decoded[:100]}...")
                        ref_codes.append((row_idx, ref_code, decoded, notes))
                        
                        # Check if it's a URL
                        if 'http' in decoded.lower():
                            print(f"  ⚠️  URL FOUND!")
                            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded)
                            for url in urls:
                                print(f"    {url}")
                except Exception as e:
                    print(f"  ✗ Could not decode: {e}")
            
            print()
    
    # Try combining all REF codes
    print("\n" + "=" * 70)
    print("TRYING TO COMBINE ALL REF CODES")
    print("=" * 70)
    
    all_hex = []
    for row_idx, ref_code, decoded, notes in ref_codes:
        hex_clean = ''.join(c for c in ref_code if c in '0123456789ABCDEFabcdef')
        if len(hex_clean) >= 20:
            all_hex.append(hex_clean)
    
    if all_hex:
        combined_hex = ''.join(all_hex)
        print(f"\nCombined hex length: {len(combined_hex)}")
        
        # Try decoding combined
        if len(combined_hex) % 2 == 0:
            try:
                combined_decoded = binascii.unhexlify(combined_hex).decode('utf-8', errors='ignore')
                if combined_decoded.isprintable() and len(combined_decoded) > 10:
                    print(f"\n✓ Combined decoded (first 200 chars):")
                    print(f"  {combined_decoded[:200]}...")
                    
                    # Check for URLs
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', combined_decoded)
                    if urls:
                        print(f"\n⚠️  URLs IN COMBINED DECODED:")
                        for url in urls:
                            print(f"  {url}")
            except Exception as e:
                print(f"\n✗ Could not decode combined: {e}")

wb.close()

print("\n" + "=" * 70)
print("CHECKING IF ANY REF CODE DECODES TO FORM/LINK")
print("=" * 70)

# Check each decoded REF code for form links
for row_idx, ref_code, decoded, notes in ref_codes:
    if 'form' in decoded.lower() or 'http' in decoded.lower():
        print(f"\n⚠️  Row {row_idx} decoded contains link:")
        print(f"  Notes: {notes}")
        print(f"  Decoded: {decoded[:200]}...")
        urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', decoded)
        if urls:
            print(f"  URLs: {urls}")

print("\n" + "=" * 70)




