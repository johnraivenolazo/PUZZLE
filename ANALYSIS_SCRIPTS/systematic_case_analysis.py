#!/usr/bin/env python3
"""
SYSTEMATIC CASE ANALYSIS - Carefully planned approach
Let's analyze EVERY clue systematically and try passwords in logical order
"""

import zipfile
import os
import binascii

print("=" * 70)
print("SYSTEMATIC CASE ANALYSIS - CAREFULLY PLANNED")
print("=" * 70)

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted_Final"

# STEP 1: List ALL clues we have
print("\n" + "=" * 70)
print("STEP 1: LISTING ALL CLUES")
print("=" * 70)

clues = {
    "hidden_message": "SEND YOUR FULL REAL NAME",
    "reference_number": "H1D-D17-D29-D38-D3N_",
    "pattern_camera_recovery": "H1D1D9D2F3D",
    "poem_key_phrase": "speak the words they left behind",
    "poem_question": "what's incomprehensible?",
    "camera_recovery_text": "WHERE THE ROAD LEADS",
    "animals": "HawkFoxWolfBoarSerpentObserver",
    "filename": "u8x31u98x11xx12",
    "spreadsheet_title": "Northern Forest Disappearances - 2024",
    "location": "Bearden Ridge, Forest Rd",
    "zip_filename": "Forest Road Incident – DO NOT OPEN",
}

print("\nAll clues found:")
for key, value in clues.items():
    print(f"  {key}: {value}")

# STEP 2: Analyze the pattern H1D1D9D2F3D more carefully
print("\n" + "=" * 70)
print("STEP 2: ANALYZING PATTERN H1D1D9D2F3D")
print("=" * 70)

# This pattern appears in Camera Recovery sheet
# Maybe it's asking us to extract from cells H1, D1, D9, D2, F3, D3?
# Or maybe it's a cipher?

# Let's try interpreting it as:
# H1 = Header row 1, or Column H Row 1
# D1, D9, D2 = Column D, Rows 1, 9, 2
# F3 = Column F, Row 3
# D3 = Column D, Row 3

# From spreadsheet:
# D1 = "Notes"
# D9 = "Not responding to calls"
# D2 = "No trace after sunset"
# F3 = (doesn't exist in main sheet, but exists in Flora sheet)
# D3 = "Left campsite early"

# Maybe extract first letters?
extracted_letters = "N" + "N" + "N" + "L"  # D1, D9, D2, D3 first letters
print(f"Extracted letters from pattern: {extracted_letters}")

# Or maybe extract from Camera Recovery sheet itself?
# Row 6 has "H1D1D9D2F3D"
# Maybe it's asking us to look at Camera Recovery entries?

# STEP 3: Try systematic password attempts
print("\n" + "=" * 70)
print("STEP 3: SYSTEMATIC PASSWORD ATTEMPTS")
print("=" * 70)

candidates = []

# Group 1: Exact clues as-is
candidates.extend([
    clues["hidden_message"],
    clues["hidden_message"].replace(" ", ""),
    clues["reference_number"],
    clues["reference_number"].replace("-", ""),
    clues["pattern_camera_recovery"],
    clues["camera_recovery_text"],
    clues["camera_recovery_text"].replace(" ", ""),
])

# Group 2: Reference number variations (most likely)
ref_base = "H1D-D17-D29-D38-D3N"
candidates.extend([
    ref_base + "_",
    ref_base + "O",
    ref_base + "L",
    ref_base.replace("-", "") + "_",
    ref_base.replace("-", "") + "O",
    ref_base.replace("-", "") + "L",
])

# Group 3: Pattern H1D1D9D2F3D variations
pattern = "H1D1D9D2F3D"
candidates.extend([
    pattern,
    pattern.lower(),
    pattern.upper(),
    pattern.replace("1", "").replace("D", "").replace("F", ""),  # Extract letters/numbers
    "11923",  # Just numbers
    "HDDDFD",  # Just letters
])

# Group 4: Camera Recovery entries (Row 6 has the pattern, Row 8 has "WHERE THE ROAD LEADS")
candidates.extend([
    "WHERE THE ROAD LEADS",
    "WHERETHEROADLEADS",
    "wheretheroadleads",
    "Log recovery complete",
    "Logrecoverycomplete",
    "LOG RECOVERY COMPLETE",
])

# Group 5: Combination of reference + pattern
candidates.extend([
    clues["reference_number"] + clues["pattern_camera_recovery"],
    clues["reference_number"].replace("-", "") + clues["pattern_camera_recovery"],
    clues["pattern_camera_recovery"] + clues["reference_number"],
])

# Group 6: What's incomprehensible? - Maybe the answer is the password?
# From PDF: "what's incomprehensible?" 
# Maybe the password is something that seems incomprehensible?
candidates.extend([
    "incomprehensible",
    "INCOMPREHENSIBLE",
    "whatsincomprehensible",
    "WHAT'S INCOMPREHENSIBLE",
])

# Group 7: Spreadsheet cell values from pattern
# H1D1D9D2F3D might mean extract from those cells
candidates.extend([
    "NotesNotrespondingtocallsNotraceaftersunsetLeftcampsiteearly",
    "NotesNotrespondingNotraceLeftcampsite",
    "NNNL",  # First letters
    "NNNL".lower(),
])

# Group 8: File name decoding
candidates.extend([
    "HETKL",
    "hetkl",
    "HETKL" + clues["reference_number"].replace("-", ""),
])

# Group 9: Animals + Order
candidates.extend([
    "HawkFirstFoxNextWolfThirdBoarFourthSerpentLast",
    "HAWKFIRSTFOXNEXTWOLFTHIRDBOARFOURTHSERPENTLAST",
    "firstnextthirdfourthlast",
    "FIRSTNEXTTHIRDFOURTHLAST",
])

# Group 10: Location + Incident
candidates.extend([
    "BeardenRidgeForestRoadIncident",
    "BEARDENRIDGEFORESTROADINCIDENT",
    "BeardenRidge" + clues["reference_number"].replace("-", ""),
])

# Remove duplicates
candidates = list(set(candidates))
candidates = [c for c in candidates if c and len(c) > 0]

print(f"\nGenerated {len(candidates)} systematic password candidates")
print("\nTrying passwords in logical groups...")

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
            if (i + 1) % 20 == 0:
                print(f"  Tested {i+1}/{len(candidates)}...")
            pass
        except Exception as e:
            pass

if found:
    print(f"\n🎉🎉🎉 ZIP FILE EXTRACTED! 🎉🎉🎉")
    print(f"\nFiles extracted to: {extract_path}")
    print("\nListing extracted files:")
    for root, dirs, files in os.walk(extract_path):
        for file in files:
            file_path = os.path.join(root, file)
            print(f"  - {file}")
            # Try to read text files to see what's inside
            if file.endswith(('.txt', '.md', '.doc', '.docx')):
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()[:200]
                        print(f"    Content preview: {content}...")
                except:
                    pass
    print("\n" + "=" * 70)
    print("THIS IS THE END GAME! Check the files above!")
    print("=" * 70)
else:
    print(f"\n✗ None of the {len(candidates)} systematic passwords worked.")
    print("\nWe need to think of something we haven't tried yet...")

print("\n" + "=" * 70)




