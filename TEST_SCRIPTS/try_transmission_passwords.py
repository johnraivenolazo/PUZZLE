#!/usr/bin/env python3
"""
Try passwords based on "[TRANSMISSION CONTINUES — UNAUTHORIZED SIGNAL DETECTED]"
and analyze the end of PDF more carefully
"""

import zipfile
import os
import re

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

# Passwords based on transmission section
transmission_passwords = [
    # Transmission keywords
    "TRANSMISSION",
    "transmission",
    "Transmission",
    "UNAUTHORIZED",
    "unauthorized",
    "Unauthorized",
    "SIGNAL",
    "signal",
    "Signal",
    "DETECTED",
    "detected",
    "Detected",
    
    # Combinations
    "TRANSMISSIONCONTINUES",
    "transmissioncontinues",
    "UNAUTHORIZEDSIGNAL",
    "unauthorizedsignal",
    "SIGNALDETECTED",
    "signaldetected",
    "TRANSMISSIONUNAUTHORIZED",
    "transmissionunauthorized",
    
    # Full phrases
    "TRANSMISSIONCONTINUESUNAUTHORIZEDSIGNALDETECTED",
    "transmissioncontinuesunauthorizedsignaldetected",
    "TRANSMISSIONCONTINUESUNAUTHORIZEDSIGNAL",
    "transmissioncontinuesunauthorizedsignal",
    
    # With PDF filename
    "BRN_OBS47_Journal_Kessler",
    "brn_obs47_journal_kessler",
    "BRNOBS47",
    "brnobs47",
    "OBS47",
    "obs47",
    
    # Transmission + filename
    "TRANSMISSIONBRNOBS47",
    "transmissionbrnobs47",
    "TRANSMISSIONOBS47",
    "transmissionobs47",
]

print("=" * 70)
print("TRYING TRANSMISSION SECTION PASSWORDS")
print("=" * 70)
print("\nBased on: '[TRANSMISSION CONTINUES — UNAUTHORIZED SIGNAL DETECTED]'")
print(f"Trying {len(transmission_passwords)} passwords...\n")

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(transmission_passwords, 1):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"\n✅✅✅ SUCCESS! Password found: '{password}' ✅✅✅")
            print(f"Attempt #{i}")
            success = True
            
            print("\n" + "=" * 70)
            print("EXTRACTED FILES:")
            print("=" * 70)
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = file_path.replace(extract_path + os.sep, '')
                    size = os.path.getsize(file_path)
                    print(f"  ✓ {rel_path} ({size:,} bytes)")
            break
    except RuntimeError:
        if i % 10 == 0:
            print(f"  Attempted {i}/{len(transmission_passwords)} passwords...")
        pass
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"  Error: {e}")

# Also check if the table at the end has readable text
print("\n" + "=" * 70)
print("ANALYZING END OF PDF FOR PATTERNS")
print("=" * 70)

try:
    import pdfplumber
    pdf_path = "BRN_OBS47_Journal_Kessler.pdf"
    
    with pdfplumber.open(pdf_path) as pdf:
        last_page = pdf.pages[-1]
        text = last_page.extract_text()
        
        print(f"\nLast page text (last 500 chars):")
        print(f"{text[-500:]}")
        
        # Look for any alphanumeric patterns that might be password
        patterns = re.findall(r'\b[A-Za-z0-9_]{6,20}\b', text)
        unique_patterns = list(set(patterns))
        
        if unique_patterns:
            print(f"\n⚠️  Found {len(unique_patterns)} potential password patterns:")
            for pattern in unique_patterns[:30]:  # First 30
                if pattern.upper() not in ['TRANSMISSION', 'UNAUTHORIZED', 'SIGNAL', 'DETECTED', 'CONTINUES']:
                    print(f"  {pattern}")
                    
                    # Try as password
                    try:
                        with zipfile.ZipFile(zip_path, 'r') as zf:
                            zf.extractall(extract_path, pwd=pattern.encode('utf-8'))
                            print(f"    ✅✅✅ PASSWORD FOUND: '{pattern}' ✅✅✅")
                            success = True
                            break
                    except:
                        pass

except Exception as e:
    print(f"Error: {e}")

if not success:
    print("\n" + "=" * 70)
    print("PASSWORD STILL NOT FOUND")
    print("=" * 70)
    print("""
The password is NOT:
- PDF filename variations
- Transmission section keywords
- Table patterns

MOST LIKELY LOCATIONS:
1. Google Docs comments (Ctrl+Alt+M)
2. Google Drive folder description
3. Another file in the folder
4. Very simple: watts, 1987, bearden
""")

print("\n" + "=" * 70)




