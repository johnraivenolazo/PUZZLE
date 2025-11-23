# 🔍 STEGSEEK Usage Guide - Extract Hidden Data from Images

## What is Stegseek?

Stegseek is a tool that extracts hidden data from images using LSB (Least Significant Bit) steganography. It can:
- Extract hidden files/text from images
- Brute-force passwords (with wordlist)
- Find hidden data without passwords (sometimes)

---

## Installation (Already Done ✓)

You've successfully installed stegseek in WSL. To verify:
```bash
stegseek --help
```

---

## Basic Usage

### 1. **Simple Extraction with Wordlist**
```bash
stegseek <image_file> <wordlist_file> <output_file>
```

**Example:**
```bash
stegseek DOWNLOADED_FILES/u8x31u98x11xx12.png FINDINGS/stegseek_wordlist.txt /tmp/extracted
```

### 2. **Try Without Password (Empty Wordlist)**
```bash
stegseek <image_file> '' <output_file>
```

### 3. **Use RockYou Wordlist (Common Passwords)**
```bash
stegseek <image_file> /usr/share/wordlists/rockyou.txt <output_file>
```

**Note:** This might take a long time!

---

## Automated Analysis

### **Option 1: Run Python Script (Recommended)**
```bash
python ANALYSIS_SCRIPTS/RUN_STEGSEEK_ALL_IMAGES.py
```

This will:
- ✅ Check all puzzle images automatically
- ✅ Use the generated wordlist
- ✅ Save extracted files in `FINDINGS/STEGSEEK_EXTRACTED/`
- ✅ Show results for each image

### **Option 2: Run Shell Script (WSL)**
```bash
chmod +x ANALYSIS_SCRIPTS/STEGSEEK_COMPREHENSIVE_ANALYSIS.sh
bash ANALYSIS_SCRIPTS/STEGSEEK_COMPREHENSIVE_ANALYSIS.sh
```

---

## Manual Examples

### **Check Original Image**
```bash
stegseek DOWNLOADED_FILES/u8x31u98x11xx12.png FINDINGS/stegseek_wordlist.txt /tmp/original_extracted
```

### **Check Camera Frame 15 (The Critical One!)**
```bash
stegseek "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_15.png" \
         FINDINGS/stegseek_wordlist.txt \
         /tmp/frame15_extracted
```

### **Check All Camera Frames (Loop)**
```bash
for i in {01..23}; do
    echo "Checking frame $i..."
    stegseek "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_$i.png" \
             FINDINGS/stegseek_wordlist.txt \
             "/tmp/frame${i}_extracted"
done
```

---

## Wordlist

The wordlist (`FINDINGS/stegseek_wordlist.txt`) contains:
- ✅ Puzzle solution: `thedenisopen`
- ✅ Known passwords: `ROAD6120`, `road6120`, etc.
- ✅ Journal keywords: `den`, `bear`, `Bearden`, etc.
- ✅ Poem animals: `hawk`, `fox`, `wolf`, `bear`, `eagle`
- ✅ Day numbers: `47`, `51`, `58`, `63`, `67`, etc.
- ✅ All words from journal (308 words)
- ✅ Common passwords: `password`, `123456`, etc.

**Total:** 389 words

---

## What to Look For

After running stegseek, check the extracted files:

### **1. Check File Type**
```bash
file FINDINGS/STEGSEEK_EXTRACTED/*_extracted
```

### **2. If It's Text, Read It**
```bash
cat FINDINGS/STEGSEEK_EXTRACTED/*_extracted
# or
head -50 FINDINGS/STEGSEEK_EXTRACTED/*_extracted
```

### **3. If It's Binary, Analyze It**
```bash
xxd FINDINGS/STEGSEEK_EXTRACTED/*_extracted | head -20
strings FINDINGS/STEGSEEK_EXTRACTED/*_extracted
```

### **4. Check for ZIP/PDF/Other Files**
```bash
hexdump -C FINDINGS/STEGSEEK_EXTRACTED/*_extracted | head -20
# Look for file signatures:
# - ZIP: 50 4B 03 04
# - PDF: 25 50 44 46
# - PNG: 89 50 4E 47
```

---

## Expected Results

Based on the puzzle clues:

### **Likely to Have Hidden Data:**
1. **`u8x31u98x11xx12.png`** (Original image)
   - Already has LSB steganography (found poem + skeleton frames)
   - Might have MORE hidden data!

2. **`camera_frame_15.png`** (The "Creature" frame!)
   - Has XMP metadata with Google Docs URL
   - Might have additional hidden data

3. **Other camera frames** (01-23)
   - Poem order: hawk, fox, wolf, bear, eagle
   - Might have hidden text in specific frames

---

## Troubleshooting

### **"stegseek: command not found"**
```bash
# Install in WSL
sudo apt update
sudo apt install stegseek
```

### **"No valid data found"**
- Try different passwords
- Try without password: `stegseek image.png '' output`
- Try brute force with rockyou.txt (slower)

### **"File is empty"**
- No hidden data in that image (or wrong password)
- Try another image

---

## Quick Start Command

```bash
# Run everything automatically
python ANALYSIS_SCRIPTS/RUN_STEGSEEK_ALL_IMAGES.py
```

Then check results:
```bash
ls -lh FINDINGS/STEGSEEK_EXTRACTED/
cat FINDINGS/STEGSEEK_EXTRACTED/*_extracted 2>/dev/null | head -100
```

---

## Next Steps After Extraction

1. **Check file types** of extracted data
2. **Read text files** for clues
3. **Extract ZIP files** if found
4. **Analyze binary data** for patterns
5. **Look for URLs, passwords, or other clues**

Good luck! 🎯

