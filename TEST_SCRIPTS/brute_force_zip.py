#!/usr/bin/env python3
"""
Brute force passwords from spreadsheet data
"""

import zipfile
import csv
import itertools

print("=" * 70)
print("SEARCHING PASSWORDS FROM SPREADSHEET DATA")
print("=" * 70)

zip_path = "Forest Road Incident – DO NOT OPEN.zip"
extract_path = "Forest_Road_Incident_Extracted"

# Load spreadsheet data
with open("spreadsheet_data.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    rows = list(reader)

# Collect potential passwords
candidates = []

# 1. Reference numbers (hex strings)
for row in rows[1:]:  # Skip header
    if len(row) >= 5:
        ref = row[4]
        candidates.append(ref)
        
        # Try decoded hex
        try:
            decoded = bytes.fromhex(ref).decode('utf-8')
            candidates.append(decoded)
        except:
            pass

# 2. Specific decoded hex strings we found earlier
specific_decoded = [
    "ojdfs83f83flfwqdfafs",  # Row 40
    "09f3jreoifjlsdfalq23f",  # Row 37
    "facebook.com.com.com",   # Row 15
    "https://youtube.com/",   # Row 19
    "Check",
    "Camera",
    "Recovery",
    "Left campsite early",
]
candidates.extend(specific_decoded)

# 3. Names of missing persons
names = [row[0] for row in rows[1:] if row]
for name in names:
    candidates.append(name)
    # Try first name
    candidates.append(name.split()[0])
    # Try last name
    candidates.append(name.split()[-1])

# 4. Try combinations of specific markers
special_people = ["Avery", "Alex", "Zoe"]
# Permutations
for p in itertools.permutations(special_people):
    candidates.append("".join(p))
    candidates.append(" ".join(p))

# 5. Try common puzzle passwords
candidates.append("Forest Road Incident")
candidates.append("DO NOT OPEN")
candidates.append("Northern Forest Disappearances")
candidates.append("H1D-D17-D29-D38-D3NO")
candidates.append("H1DD17D29D38D3NO")

print(f"Collected {len(candidates)} password candidates")

# Try to extract
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    for i, pwd in enumerate(candidates):
        try:
            # Print progress every 50
            if i % 50 == 0:
                print(f"Checking candidate {i+1}...")
                
            pwd_bytes = str(pwd).encode('utf-8')
            zip_ref.extractall(extract_path, pwd=pwd_bytes)
            print(f"\n✓✓✓ SUCCESS! Password found: {pwd}")
            break
        except (RuntimeError, zipfile.BadZipFile):
            continue
        except Exception as e:
            # Ignore other errors
            pass
    else:
        print("\n✗ No password found in candidates list")

print("\n" + "=" * 70)




