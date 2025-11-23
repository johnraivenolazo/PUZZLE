#!/usr/bin/env python3
"""
Check if reference number is spreadsheet cell references
"""

print("=" * 70)
print("SPREADSHEET CELL REFERENCE ANALYSIS")
print("=" * 70)

reference = "H1D-D17-D29-D38-D3N_"
print(f"\nReference Number: {reference}")

parts = reference.split('-')
print(f"\nParts: {parts}")

print("\n" + "=" * 70)
print("INTERPRETATION 1: STANDARD SPREADSHEET NOTATION")
print("=" * 70)

# Standard spreadsheet: Column Letter + Row Number
# Examples: A1, B2, C3, Z26, AA1, etc.

print("\nStandard spreadsheet cell format: [Column][Row]")
print("Examples: A1, B2, D17, Z26, AA1")

# Check each part
print("\nAnalyzing each part:")

for i, part in enumerate(parts, 1):
    print(f"\nPart {i}: {part}")
    
    # Try to extract column and row
    import re
    letters = re.findall(r'[A-Za-z]', part)
    numbers = re.findall(r'\d+', part)
    
    print(f"  Letters: {letters}")
    print(f"  Numbers: {numbers}")
    
    # Standard format should be: [Letters][Number]
    # But parts like "H1D" have letters before AND after numbers
    
    if len(letters) == 1 and len(numbers) == 1:
        # Standard format: A1, B2, D17
        column = letters[0]
        row = int(numbers[0])
        print(f"  ✓ Standard cell reference: {column}{row}")
        print(f"    Column: {column} ({ord(column.upper()) - ord('A') + 1})")
        print(f"    Row: {row}")
    elif len(letters) > 1 or len(numbers) > 1:
        print(f"  ✗ Non-standard format (multiple letters/numbers)")
        # Maybe it's encoded differently?
        if len(letters) == 2 and len(numbers) == 1:
            # Could be: Column1RowColumn2?
            print(f"    Possible: Column {letters[0]}, Row {numbers[0]}, Column {letters[1]}")

print("\n" + "=" * 70)
print("INTERPRETATION 2: NON-STANDARD CELL REFERENCES")
print("=" * 70)

# Maybe it's a different format?
print("\nPossible non-standard interpretations:")

# H1D - maybe H1 with extra D?
# Could mean: Column H, Row 1, then something with D?
# Or maybe it's H-1-D as separate indicators?

print("\nAlternative interpretation:")
print("  H1D could mean: Column H, Row 1, something D")
print("  D17 could mean: Column D, Row 17 (standard)")
print("  D29 could mean: Column D, Row 29 (standard)")
print("  D38 could mean: Column D, Row 38 (standard)")
print("  D3N could mean: Column D, Row 3, something N")

print("\n" + "=" * 70)
print("INTERPRETATION 3: GOOGLE SHEETS URL WITH CELL REFERENCES")
print("=" * 70)

# Google Sheets format: 
# https://docs.google.com/spreadsheets/d/[SHEET_ID]/edit#gid=0&range=D17

print("\nIf this is for Google Sheets:")

# Extract standard cell references (D17, D29, D38)
standard_cells = []
for part in parts:
    # Check if it matches standard format: letter(s) + number
    match = re.match(r'^([A-Z]+)(\d+)$', part.replace('_', ''))
    if match:
        column = match.group(1)
        row = match.group(2)
        standard_cells.append(f"{column}{row}")
        print(f"  ✓ {part} -> {column}{row}")

print("\nStandard cell references found:")
for cell in standard_cells:
    print(f"  - {cell}")

# Google Sheets URL format
base_url = "https://docs.google.com/spreadsheets/d/[SHEET_ID]/edit"

print("\nPossible Google Sheets usage:")
print(f"  Base URL: {base_url}")
print(f"  With cell range: {base_url}#gid=0&range={','.join(standard_cells)}")

print("\n" + "=" * 70)
print("INTERPRETATION 4: MIXED FORMAT")
print("=" * 70)

print("\nMaybe H1D is special, rest are standard:")

# Extract what we can
print("\nDecoding:")
print("  H1D - Special format (Column H, Row 1, code D?)")
print("  D17 - Column D, Row 17")
print("  D29 - Column D, Row 29")
print("  D38 - Column D, Row 38")
print("  D3N_ - Column D, Row 3, code N? (missing symbol)")

print("\nIf it's pointing to specific cells in a spreadsheet:")
print("  - Cells: H1, D17, D29, D38, D3")
print("  - With codes: D, (none), (none), (none), N")

print("\n" + "=" * 70)
print("RECOMMENDATION")
print("=" * 70)

print("\nThis COULD be spreadsheet cell references!")
print("\nPossible meanings:")
print("  1. Points to specific cells in Google Sheets")
print("  2. The QR code link might lead to a Google Sheet")
print("  3. The reference number points to cells containing data")

print("\nStandard cells identified:")
if standard_cells:
    for cell in standard_cells:
        print(f"  - {cell}")

print("\nTry checking:")
print("  1. The Google Forms response sheet (if it's linked)")
print("  2. A Google Sheet that might be related to the form")
print("  3. Use the cells: D17, D29, D38, D3 (and maybe H1)")

print("\nGoogle Sheets cell references:")
print("  - D17 = Column D, Row 17")
print("  - D29 = Column D, Row 29")
print("  - D38 = Column D, Row 38")
print("  - D3 = Column D, Row 3")
print("  - H1 = Column H, Row 1")

print("\n" + "=" * 70)




