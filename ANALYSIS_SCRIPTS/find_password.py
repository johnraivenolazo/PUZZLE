#!/usr/bin/env python3
"""
Check for password clues in the spreadsheet data
"""

print("=" * 70)
print("SEARCHING FOR PASSWORD CLUES")
print("=" * 70)

import csv

try:
    with open("spreadsheet_data.csv", "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)
        
    print(f"Loaded {len(rows)} rows from spreadsheet")
    
    # Check for any unusual reference numbers (not standard hex)
    print("\nChecking Reference Numbers (Column E):")
    for i, row in enumerate(rows):
        if len(row) >= 5:
            ref = row[4]
            # Skip the ones we already used for the link
            if i+1 in [17, 29, 38]:
                print(f"Row {i+1}: {ref[:20]}... (USED FOR LINK)")
                continue
                
            # Check for decoded content
            try:
                # Try to decode hex
                hex_bytes = bytes.fromhex(ref)
                decoded = hex_bytes.decode('utf-8', errors='ignore')
                
                # Filter out random-looking characters
                if len(decoded) > 3 and any(c.isalnum() for c in decoded):
                    print(f"Row {i+1}: {decoded}")
            except:
                # Not hex or valid decode
                pass

    print("\n" + "=" * 70)
    print("PASSWORD POSSIBILITIES")
    print("=" * 70)
    
    print("\n1. From Puzzle Message:")
    print("   SEND YOUR FULL REAL NAME")
    print("   SENDYOURFULLREALNAME")
    
    print("\n2. From Cell Words (The clues):")
    print("   Check Camera Recovery")
    print("   CheckCameraRecovery")
    print("   Left campsite early Check Camera Recovery")
    
    print("\n3. From Reference Number:")
    print("   H1D-D17-D29-D38-D3NO")
    print("   H1DD17D29D38D3NO")
    
    print("\n4. From Spreadsheet Title:")
    print("   Northern Forest Disappearances")
    print("   NorthernForestDisappearances")
    
    print("\n5. From Missing Persons:")
    print("   Avery K. Price Alex P. Carter Zoe L. Ramirez")
    print("   Avery Alex Zoe")
    
    print("\n6. Special Row 15 & 19 Decodes:")
    # Row 15: 66616365626F6F6B2E636F6D2E636F6D2E636F6D0A -> facebook.com...
    # Row 19: 68747470733A2F2F796F75747562652E636F6D2F -> youtube.com/
    print("   facebook.com")
    print("   youtube.com")
    
except Exception as e:
    print(f"Error: {e}")




