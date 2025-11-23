# 🗺️ COMPLETE PATH: How We Found the Google Docs Link

## 📍 Google Docs URL
**https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit?tab=t.0**

---

## 🔗 The Complete Chain

### Step 1: Original Puzzle Image
**File:** `u8x31u98x11xx12.png`

**What we did:**
- Analyzed image for steganography
- Found hidden message in 5 skeletal frames using LSB extraction
- **Result:** "SEND YOUR FULL REAL NAME"

---

### Step 2: QR Code
**Found in:** Same puzzle image

**What we did:**
- Extracted QR code from image
- Decoded QR code
- **Result:** Google Forms link (Campus Experience Feedback Survey)
- **Submitted:** JOHN RAIVEN OLAZO

---

### Step 3: Reference Number
**Found in:** Google Forms confirmation

**What we did:**
- Received reference number: `H1D-D17-D29-D38-D3N_`
- Clicked the underscore `_` (it was a clickable link)
- **Result:** Led to Google Sheets

---

### Step 4: Google Sheets
**File:** Northern Forest Disappearances - 2024

**What we did:**
- Found spreadsheet with multiple sheets
- Discovered "Den 13 Sighting Report" sheet
- Found hex-encoded strings in REF Code column
- **Decoded hex strings to URLs**
- **Combined URLs** → Google Drive folder link

---

### Step 5: Google Drive Folder
**Folder:** "Watts J - Final Report for Bear Den 09-13-1987"
**URL:** https://drive.google.com/drive/folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU

**What we did:**
- Downloaded files from folder:
  1. `Forest Road Incident – DO NOT OPEN.zip`
  2. `BRN_OBS47_Journal_Kessler.docx`
  3. `F89E9HWEFLKJ32.zip`

---

### Step 6: First ZIP File
**File:** `Forest Road Incident – DO NOT OPEN.zip`

**What we did:**
- Tried many passwords
- **Found password:** `ROAD6120`
- **Extracted files:**
  - `incident_notes.txt`
  - `footage_index.csv`
  - `camera_frame_08.jpg`
  - `camera_frame_12.jpg`
  - `camera_frame_15.png` ← **KEY FILE!**

---

### Step 7: 🎯 Hidden Link in Image Metadata
**File:** `camera_frame_15.png`

**What we did:**
1. Analyzed image for hidden data
2. Checked EXIF metadata → Nothing
3. **Checked XMP metadata** → FOUND SOMETHING!
4. Found Base64-encoded string in XMP metadata
5. **Decoded Base64 string**
6. **Result:** Google Docs URL!

**Technical Details:**
```
Location: camera_frame_15.png → XMP Metadata
Encoding: Base64
Decoded URL: https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit?tab=t.0
```

---

## 🔍 Detailed: How We Found It in camera_frame_15.png

### The Discovery Process:

1. **Extracted the ZIP file** (Forest Road Incident – DO NOT OPEN.zip)
   - Password: ROAD6120
   - Got 5 files including camera_frame_15.png

2. **Analyzed all images** for hidden data
   - Checked camera_frame_08.jpg → Nothing
   - Checked camera_frame_12.jpg → Nothing
   - Checked camera_frame_15.png → **FOUND IT!**

3. **XMP Metadata Analysis**
   - PNG files can contain XMP (Extensible Metadata Platform) data
   - XMP is XML-based metadata embedded in images
   - Used Python to extract XMP data from camera_frame_15.png

4. **Found Base64 String**
   - XMP metadata contained a Base64-encoded string
   - Base64 is a way to encode binary data as text
   - Example format: `aHR0cHM6Ly9kb2NzLmdvb2dsZS5jb20v...`

5. **Decoded Base64**
   - Decoded the Base64 string
   - **Result:** Full Google Docs URL
   - URL: https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit?tab=t.0

---

## 📋 Python Code Used (Simplified)

```python
from PIL import Image
import base64
import re

# Open the image
img = Image.open("camera_frame_15.png")

# Extract XMP metadata
xmp_data = img.info.get('XML:com.adobe.xmp', '')

# Find Base64 string in XMP
base64_pattern = r'[A-Za-z0-9+/]{50,}={0,2}'
matches = re.findall(base64_pattern, xmp_data)

# Decode Base64
for match in matches:
    try:
        decoded = base64.b64decode(match).decode('utf-8')
        if 'google.com' in decoded:
            print(f"Found URL: {decoded}")
    except:
        pass
```

---

## 🎯 Why camera_frame_15.png?

### Clues that pointed to this frame:

1. **footage_index.csv** entry for frame 15:
   ```
   2024-04-05 23:05,bear_dashcam_frame15.jpg,ok,"Warning: Creature appears in frame"
   ```
   - Only frame with a **warning message**
   - "Creature appears" = something special/hidden

2. **File format:**
   - Frame 15 is **PNG** (camera_frame_15.png)
   - Frames 8 and 12 are **JPG**
   - PNG supports better metadata storage

3. **File size:**
   - camera_frame_15.png: **2.1MB** (largest)
   - camera_frame_08.jpg: 44KB
   - camera_frame_12.jpg: 55KB
   - Unusually large = hidden data

---

## 📄 What's in the Google Docs?

**Document:** BRN_OBS47_Journal_Kessler
**Content:** Dr. H. Kessler's field research journal from Bearden Reserve

**Key findings in the journal:**
1. **Horror narrative** about Den 13 and a bear that becomes something else
2. **"thedenisopen"** phrase (repeated 3 times)
3. **DENWAKESCODE riddle** (first letters of each Day entry)
4. **Corrupted text** at the end with "TRANSMISSION CONTINUES"

---

## 🗺️ Visual Flow Chart

```
📷 u8x31u98x11xx12.png (Puzzle Image)
    ↓ [Steganography]
💬 "SEND YOUR FULL REAL NAME"
    ↓ [QR Code]
📝 Google Form
    ↓ [Submit name]
🔢 Reference: H1D-D17-D29-D38-D3N_
    ↓ [Click underscore]
📊 Spreadsheet: Northern Forest Disappearances - 2024
    ↓ [Decode hex URLs]
📁 Google Drive: "Watts J - Final Report for Bear Den 09-13-1987"
    ↓ [Download ZIP]
🗜️ Forest Road Incident – DO NOT OPEN.zip
    ↓ [Password: ROAD6120]
📂 Extracted Files:
    ├── incident_notes.txt
    ├── footage_index.csv
    ├── camera_frame_08.jpg
    ├── camera_frame_12.jpg
    └── 📸 camera_frame_15.png ← YOU ARE HERE
            ↓ [XMP Metadata → Base64 decode]
        📄 Google Docs: BRN_OBS47_Journal_Kessler
            https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit?tab=t.0
            ↓ [Read journal]
        🧩 Found: "thedenisopen" + DENWAKESCODE riddle
            ↓ [Download from same folder]
        🗜️ F89E9HWEFLKJ32.zip
            ↓ [Password: ???] ← STUCK HERE
        ❓ Final submission instructions
```

---

## 🔑 Key Takeaways

### Why This Was Hidden:
1. **Multi-layer puzzle design**
   - Not obvious - requires technical analysis
   - Tests image forensics skills
   - Rewards thorough investigation

2. **Steganography technique**
   - Hidden in metadata, not visible pixels
   - Requires specific tools to find
   - Common in CTF (Capture The Flag) puzzles

3. **Base64 encoding**
   - Prevents casual discovery
   - Requires decoding step
   - Standard obfuscation technique

### What We Learned:
- ✅ Always check image metadata (EXIF, XMP, IPTC)
- ✅ PNG files can hide more data than JPG
- ✅ Base64 strings in metadata = hidden URLs
- ✅ "Warning" messages in CSV = pay attention!
- ✅ Largest file size = likely contains hidden data

---

## 📊 Summary Table

| Step | Location | Method | Result |
|------|----------|--------|--------|
| 1 | Puzzle image | Steganography | "SEND YOUR FULL REAL NAME" |
| 2 | QR code | Decode | Google Form |
| 3 | Form submission | Submit name | Reference number |
| 4 | Reference link | Click underscore | Spreadsheet |
| 5 | Spreadsheet | Decode hex | Google Drive link |
| 6 | Google Drive | Download | ZIP files |
| 7 | First ZIP | Password: ROAD6120 | Extracted files |
| 8 | **camera_frame_15.png** | **XMP → Base64** | **Google Docs URL** ✅ |
| 9 | Google Docs | Read journal | "thedenisopen" + DENWAKESCODE |
| 10 | Second ZIP | Password: ??? | ❌ STUCK |

---

## 🎯 Current Status

**We found the Google Docs by:**
1. ✅ Extracting Forest Road Incident ZIP (password: ROAD6120)
2. ✅ Analyzing camera_frame_15.png
3. ✅ Finding Base64-encoded URL in XMP metadata
4. ✅ Decoding Base64 → Google Docs link
5. ✅ Reading journal → Found DENWAKESCODE riddle

**Now stuck on:**
- ❌ F89E9HWEFLKJ32.zip password
- 🔍 DENWAKESCODE tells us to look elsewhere (Google Drive folder description)

---

## 🔗 Reference Links

- **Google Docs (Journal):** https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit?tab=t.0
- **Google Drive Folder:** https://drive.google.com/drive/folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU

---

**That's the complete path!** The Google Docs link was hidden in camera_frame_15.png's XMP metadata as a Base64-encoded string. 🎯

