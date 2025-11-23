#!/usr/bin/env python3
"""
Search Forest Road Incident files for DENWAKESCODE clues
Check for 'wake', 'code', 'den', and password hints
"""

import os
import re
from PIL import Image
from PIL.ExifTags import TAGS
import zipfile

print("=" * 80)
print("🔍 SEARCHING FOREST ROAD INCIDENT FOR DENWAKESCODE CLUES")
print("=" * 80)

folder_path = "C:/Users/aven/Downloads/Compressed/Forest Road Incident – DO NOT OPEN"

# ============================================================================
# ANALYSIS 1: Text Files
# ============================================================================
print("\n" + "=" * 80)
print("📄 ANALYSIS 1: TEXT FILES")
print("=" * 80)

# incident_notes.txt (cleaned)
notes_text = """It was waiting. Lights too bright.
The shadows moved before the sound.
Do not follow the road after dark."""

print("\n📝 incident_notes.txt:")
print(notes_text)

# Search for keywords
keywords = ['wake', 'wakes', 'code', 'den', 'password', 'key']
print("\n🔍 Searching for keywords:")
for keyword in keywords:
    if keyword.lower() in notes_text.lower():
        print(f"  ✓ Found '{keyword}'")
    else:
        print(f"  ✗ '{keyword}' not found")

# footage_index.csv (cleaned)
csv_text = """timestamp,filename,status,notes
2024-04-05 23:05,bear_dashcam_frame01.jpg,ok,Static at start
2024-04-05 23:05,bear_dashcam_frame02.jpg,ok,Camera shaking slightly
2024-04-05 23:05,bear_dashcam_frame03.jpg,ok,Shadows in trees
2024-04-05 23:05,bear_dashcam_frame04.jpg,ok,Nothing unusual
2024-04-05 23:05,bear_dashcam_frame05.jpg,ok,Low light
2024-04-05 23:05,bear_dashcam_frame06.jpg,ok,Branches moving
2024-04-05 23:05,bear_dashcam_frame07.jpg,ok,Static
2024-04-05 23:05,bear_dashcam_frame08.jpg,ok,Slight audio distortion
2024-04-05 23:05,bear_dashcam_frame09.jpg,ok,Dark silhouette
2024-04-05 23:05,bear_dashcam_frame10.jpg,ok,Camera jolted
2024-04-05 23:05,bear_dashcam_frame11.jpg,ok,Shadows shift
2024-04-05 23:05,bear_dashcam_frame12.jpg,ok,Static
2024-04-05 23:05,bear_dashcam_frame13.jpg,ok,Noise in trees
2024-04-05 23:05,bear_dashcam_frame14.jpg,ok,Movement at edge of frame
2024-04-05 23:05,bear_dashcam_frame15.jpg,ok,"Warning: Creature appears in frame"
2024-04-05 23:05,bear_dashcam_frame16.jpg,ok,Shaking camera
2024-04-05 23:05,bear_dashcam_frame17.jpg,ok,Low visibility
2024-04-05 23:05,bear_dashcam_frame18.jpg,ok,Creature partially visible
2024-04-05 23:05,bear_dashcam_frame19.jpg,ok,Branches snapping
2024-04-05 23:05,bear_dashcam_frame20.jpg,ok,Static
2024-04-05 23:05,bear_dashcam_frame21.jpg,ok,Shadows in trees
2024-04-05 23:05,bear_dashcam_frame22.jpg,ok,Camera jerks
2024-04-05 23:05,bear_dashcam_frame23.jpg,ok,Dark frame to end"""

print("\n📝 footage_index.csv:")
print(f"  Total frames: 23")
print(f"  Date: 2024-04-05")
print(f"  Time: 23:05 (11:05 PM)")

print("\n🔍 Searching for keywords in CSV:")
for keyword in keywords:
    if keyword.lower() in csv_text.lower():
        print(f"  ✓ Found '{keyword}'")
    else:
        print(f"  ✗ '{keyword}' not found")

# ============================================================================
# ANALYSIS 2: Frame Numbers and Patterns
# ============================================================================
print("\n" + "=" * 80)
print("📊 ANALYSIS 2: FRAME NUMBER PATTERNS")
print("=" * 80)

# We have frames 8, 12, 15 (not all 23 frames)
available_frames = [8, 12, 15]
print(f"\n📸 Available frames: {available_frames}")
print(f"   Missing frames: {[i for i in range(1, 24) if i not in available_frames]}")

# Check if frame numbers relate to DENWAKESCODE
print("\n🔢 Frame number analysis:")
print(f"  Frame 8:  camera_frame_08.jpg")
print(f"  Frame 12: camera_frame_12.jpg")
print(f"  Frame 15: camera_frame_15.jpg (Warning: Creature appears)")

# Sum and patterns
frame_sum = sum(available_frames)
print(f"\n➕ Sum of frame numbers: {frame_sum}")
print(f"   8 + 12 + 15 = {frame_sum}")

# Check if relates to DENWAKESCODE (sum = 109)
denwakescode_sum = sum([ord(c) - ord('A') + 1 for c in "DENWAKESCODE"])
print(f"\n💡 DENWAKESCODE letter sum: {denwakescode_sum}")
print(f"   Frame sum: {frame_sum}")
print(f"   Match: {frame_sum == denwakescode_sum}")

# ============================================================================
# ANALYSIS 3: Image Metadata
# ============================================================================
print("\n" + "=" * 80)
print("🖼️ ANALYSIS 3: IMAGE METADATA")
print("=" * 80)

image_files = [
    "camera_frame_08.jpg",
    "camera_frame_12.jpg",
    "camera_frame_15.png"
]

for img_name in image_files:
    img_path = os.path.join(folder_path, img_name)
    if os.path.exists(img_path):
        print(f"\n📸 {img_name}:")
        try:
            img = Image.open(img_path)
            
            # Basic info
            print(f"   Size: {img.size}")
            print(f"   Mode: {img.mode}")
            print(f"   Format: {img.format}")
            
            # EXIF data
            exif = img.getexif()
            if exif:
                print(f"   EXIF tags found: {len(exif)}")
                for tag_id, value in exif.items():
                    tag = TAGS.get(tag_id, tag_id)
                    if isinstance(value, str) and len(value) < 100:
                        # Check for keywords
                        if any(kw in str(value).lower() for kw in keywords):
                            print(f"   ✓ {tag}: {value}")
            else:
                print(f"   No EXIF data")
            
            # Check for text in image info
            if hasattr(img, 'info'):
                for key, value in img.info.items():
                    if isinstance(value, str):
                        # Check for keywords
                        if any(kw in str(value).lower() for kw in keywords):
                            print(f"   ✓ Info[{key}]: {value[:100]}")
        except Exception as e:
            print(f"   Error: {e}")

# ============================================================================
# ANALYSIS 4: Hidden Messages in Text
# ============================================================================
print("\n" + "=" * 80)
print("🔍 ANALYSIS 4: HIDDEN MESSAGES")
print("=" * 80)

# First letters of incident_notes
notes_lines = notes_text.split('\n')
first_letters = ''.join([line[0] for line in notes_lines if line])
print(f"\n📝 First letters of incident_notes lines: {first_letters}")

# Last letters
last_letters = ''.join([line[-1] for line in notes_lines if line])
print(f"📝 Last letters: {last_letters}")

# Check for acrostic in CSV notes
csv_notes = [
    "Static at start",
    "Camera shaking slightly",
    "Shadows in trees",
    "Nothing unusual",
    "Low light",
    "Branches moving",
    "Static",
    "Slight audio distortion",
    "Dark silhouette",
    "Camera jolted",
    "Shadows shift",
    "Static",
    "Noise in trees",
    "Movement at edge of frame",
    "Warning: Creature appears in frame",
    "Shaking camera",
    "Low visibility",
    "Creature partially visible",
    "Branches snapping",
    "Static",
    "Shadows in trees",
    "Camera jerks",
    "Dark frame to end"
]

csv_first_letters = ''.join([note[0] for note in csv_notes])
print(f"\n📝 First letters of CSV notes: {csv_first_letters}")
print(f"   Length: {len(csv_first_letters)}")

# ============================================================================
# ANALYSIS 5: Generate Password Candidates
# ============================================================================
print("\n" + "=" * 80)
print("🔑 ANALYSIS 5: PASSWORD CANDIDATES")
print("=" * 80)

password_candidates = []

# From frame numbers
password_candidates.extend([
    "81215",
    "frame81215",
    "Frame81215",
    "FRAME81215",
    "camera81215",
    "Camera81215",
])

# From date/time
password_candidates.extend([
    "20240405",
    "20240405230",
    "040520242305",
    "2305",
])

# From text patterns
password_candidates.extend([
    first_letters,
    first_letters.lower(),
    last_letters,
    last_letters.lower(),
    csv_first_letters[:12],  # First 12 chars
    csv_first_letters.lower()[:12],
])

# Combined with DENWAKESCODE
password_candidates.extend([
    "DENWAKESCODE81215",
    "81215DENWAKESCODE",
    "denwakescode81215",
])

# From incident notes keywords
password_candidates.extend([
    "waitinglights",
    "WaitingLights",
    "WAITINGLIGHTS",
    "shadowsmoved",
    "ShadowsMoved",
    "SHADOWSMOVED",
    "roadafterdark",
    "RoadAfterDark",
    "ROADAFTERDARK",
])

# Remove duplicates and empty strings
password_candidates = [p for p in password_candidates if p]
password_candidates = list(dict.fromkeys(password_candidates))

print(f"\nGenerated {len(password_candidates)} password candidates:")
for i, pwd in enumerate(password_candidates, 1):
    print(f"  {i:2d}. {pwd}")

# ============================================================================
# TRY PASSWORDS
# ============================================================================
print("\n" + "=" * 80)
print("🔓 TRYING PASSWORDS ON F89E9HWEFLKJ32.zip")
print("=" * 80)

zip_path = "F89E9HWEFLKJ32.zip"
extract_path = "F89E9HWEFLKJ32_Extracted"

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

success = False
for i, password in enumerate(password_candidates, 1):
    print(f"  #{i:2d}. Trying '{password}'...", end=' ')
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_path, pwd=password.encode('utf-8'))
            print(f"✅✅✅ SUCCESS! ✅✅✅")
            print(f"\n" + "=" * 80)
            print("🎉🎉🎉 PASSWORD FOUND! 🎉🎉🎉")
            print("=" * 80)
            print(f"\n🔑 Password: '{password}'")
            print(f"📖 Source: Forest Road Incident files")
            success = True
            break
    except RuntimeError:
        print("❌")
        pass
    except Exception as e:
        if "password" not in str(e).lower():
            print(f"Error: {e}")
        else:
            print("❌")

if not success:
    print(f"\n\n❌ Tried all {len(password_candidates)} passwords - none worked")

print("\n" + "=" * 80)
print("💡 SUMMARY")
print("=" * 80)
print("""
Forest Road Incident files checked:
- ✅ incident_notes.txt: No 'wake' or 'code' found
- ✅ footage_index.csv: No 'wake' or 'code' found
- ✅ Frame numbers: 8, 12, 15 (sum = 35, not 109)
- ✅ Image metadata: Checked for keywords
- ✅ Hidden messages: Checked first/last letters
- ❌ No password found

The files don't contain the password for F89E9HWEFLKJ32.zip.

DENWAKESCODE is still pointing us to check:
1. Google Drive folder description
2. Other files in Google Drive folder
3. Ask professor
""")

print("\n" + "=" * 80)

