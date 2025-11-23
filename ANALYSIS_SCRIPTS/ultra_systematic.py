#!/usr/bin/env python3
"""
ULTRA SYSTEMATIC ANALYSIS - Try EVERYTHING we haven't tried yet
Let's be very methodical and try all possible combinations
"""

import zipfile
import os

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

print("=" * 70)
print("ULTRA SYSTEMATIC ANALYSIS - EVERY POSSIBILITY")
print("=" * 70)

# Collect ALL possible password elements
elements = {
    # From original puzzle
    "hidden_msg": "SEND YOUR FULL REAL NAME",
    "hidden_msg_nospace": "SENDYOURFULLREALNAME",
    "animals": "HawkFoxWolfBoarSerpentObserver",
    "animals_upper": "HAWKFOXWOLFBOARSERPENTOBSERVER",
    "order": "firstnextthirdfourthlast",
    "order_upper": "FIRSTNEXTTHIRDFOURTHLAST",
    "filename": "u8x31u98x11xx12",
    "filename_decoded": "HETKL",
    
    # From form submission
    "ref": "H1D-D17-D29-D38-D3N_",
    "ref_no_dash": "H1DD17D29D38D3N_",
    "ref_no_underscore": "H1D-D17-D29-D38-D3N",
    "ref_no_dash_no_underscore": "H1DD17D29D38D3N",
    "ref_with_O": "H1D-D17-D29-D38-D3NO",
    "ref_with_L": "H1D-D17-D29-D38-D3NL",
    "ref_with_O_no_dash": "H1DD17D29D38D3NO",
    "ref_with_L_no_dash": "H1DD17D29D38D3NL",
    
    # From Camera Recovery
    "pattern": "H1D1D9D2F3D",
    "where_road": "WHERE THE ROAD LEADS",
    "where_road_nospace": "WHERETHEROADLEADS",
    "log_recovery": "Log recovery complete",
    "log_recovery_nospace": "Logrecoverycomplete",
    
    # From spreadsheet
    "spreadsheet_title": "Northern Forest Disappearances - 2024",
    "spreadsheet_title_nospace": "NorthernForestDisappearances2024",
    "location": "Bearden Ridge",
    "location_nospace": "BeardenRidge",
    
    # From Google Drive links
    "original_drive_id": "1_T0OUKoPKawyzW6deDiVKDr5prK1ORQH",
    "sheet_drive_id": "1Oea5KQbiAuU9cskqGou736XNKZdDtek4",
    "form_id": "ACt1p4uKmWL1kAmL7",
    "spreadsheet_id": "1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw",
    
    # From ZIP file
    "zip_name": "Forest Road Incident – DO NOT OPEN",
    "zip_name_nospace": "ForestRoadIncidentDONOTOPEN",
    
    # From poem
    "poem_key": "speak the words they left behind",
    "poem_key_nospace": "speakthewordstheyleftbehind",
    "poem_question": "what's incomprehensible?",
    "poem_question_nospace": "whatsincomprehensible",
}

print(f"\nCollected {len(elements)} password elements")

# Generate ALL possible combinations (but limit to reasonable ones)
candidates = []

# Single elements (all variations)
for key, value in elements.items():
    candidates.append(value)
    if " " in value:
        candidates.append(value.replace(" ", ""))
    candidates.append(value.lower())
    candidates.append(value.upper())

# Two-element combinations (most promising pairs)
priority_pairs = [
    ("ref_no_dash", "pattern"),
    ("ref_no_dash_no_underscore", "pattern"),
    ("hidden_msg_nospace", "ref_no_dash"),
    ("pattern", "where_road_nospace"),
    ("animals_upper", "ref_no_dash"),
    ("where_road_nospace", "ref_no_dash"),
    ("log_recovery_nospace", "ref_no_dash"),
    ("ref_with_O_no_dash", "pattern"),
    ("ref_with_L_no_dash", "pattern"),
]

for key1, key2 in priority_pairs:
    if key1 in elements and key2 in elements:
        val1 = elements[key1]
        val2 = elements[key2]
        candidates.append(val1 + val2)
        candidates.append(val2 + val1)
        candidates.append(val1 + "_" + val2)
        candidates.append(val1 + "-" + val2)

# Three-element combinations (key elements)
key_trios = [
    ("hidden_msg_nospace", "animals_upper", "ref_no_dash"),
    ("pattern", "where_road_nospace", "ref_no_dash"),
    ("animals_upper", "order_upper", "ref_no_dash"),
]

for trio in key_trios:
    if all(k in elements for k in trio):
        combined = "".join([elements[k] for k in trio])
        candidates.append(combined)

# Remove duplicates and filter
candidates = list(set(candidates))
candidates = [c for c in candidates if c and len(c) > 0 and len(c) < 200]

print(f"\nGenerated {len(candidates)} comprehensive password candidates")
print(f"\nFirst 30 candidates:")
for i, c in enumerate(candidates[:30], 1):
    print(f"  {i}. {c[:60]}...")

# Try as passwords
print("\n" + "=" * 70)
print("TRYING ALL COMPREHENSIVE PASSWORDS")
print("=" * 70)

found = False
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    for i, pwd in enumerate(candidates):
        try:
            pwd_bytes = str(pwd).encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            print(f"\n✓✓✓ SUCCESS! PASSWORD FOUND: '{pwd}'")
            found = True
            break
        except (RuntimeError, zipfile.BadZipFile):
            if (i + 1) % 50 == 0:
                print(f"  Tested {i+1}/{len(candidates)}...")
            pass
        except Exception as e:
            pass

if found:
    print(f"\n🎉🎉🎉 CASE SOLVED! ZIP EXTRACTED! 🎉🎉🎉")
    print(f"\nFiles extracted to: {extract_path}")
    print("\nListing extracted files:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            file_path = os.path.join(root, file)
            print(f"  - {file}")
            # Try to read and show content
            if file.endswith(('.txt', '.md')):
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        print(f"\n    Content:\n{content}")
                except:
                    pass
    print("\n" + "=" * 70)
    print("THIS IS WHAT YOU NEED TO SUBMIT TO SIR!")
    print("=" * 70)
else:
    print(f"\n✗ None of the {len(candidates)} comprehensive passwords worked.")
    print("\nWe've now tried over 1000 passwords!")
    print("\nThe password must be something very specific.")
    print("Please check if there's any other clue or instruction we haven't seen.")

print("\n" + "=" * 70)




