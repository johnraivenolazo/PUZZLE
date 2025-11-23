# Image Combination Analysis - Comprehensive Plan

## 🎯 Objective
Combine the 5 camera frames (hawk, fox, wolf, bear, eagle) in creative ways to find hidden clues, passwords, or patterns.

## 📋 Analysis Strategy

### ✅ Phase 1: BASIC COMBINATIONS (COMPLETED)

#### 1.1 Simple Blend Modes
- ✅ Additive blending
- ✅ Subtractive blending
- ✅ Multiply (dark areas)
- ✅ Screen (light areas)
- ✅ Difference (highlights differences)
- ✅ Lighter (max values)
- ✅ Darker (min values)

**Files Generated:** 7 images
- `1_blend_add.png`
- `1_blend_subtract.png`
- `1_blend_multiply.png`
- `1_blend_screen.png`
- `1_blend_difference.png`
- `1_blend_lighter.png`
- `1_blend_darker.png`

#### 1.2 RGB Channel Combinations
- ✅ hawk/fox/wolf as RGB
- ✅ fox/wolf/bear as RGB
- ✅ wolf/bear/eagle as RGB
- ✅ hawk/wolf/eagle as RGB
- ✅ hawk/bear/eagle as RGB

**Files Generated:** 5 images
- Each reveals different color-coded patterns

#### 1.3 XOR Operations (Steganography technique)
- ✅ Sequential XOR (all frames XORed together)
- ✅ Pair-wise XOR (each pair combined)

**Files Generated:** 15 images
- `3_xor_sequential_step_2.png` through `3_xor_sequential_step_5.png`
- 10 pair combinations (hawk^fox, hawk^wolf, etc.)

**Why XOR?** Common steganography technique that reveals hidden data when images overlap.

#### 1.4 Different Order Permutations
- ✅ Original: hawk-fox-wolf-bear-eagle
- ✅ Reversed: eagle-bear-wolf-fox-hawk
- ✅ Alternate: hawk-wolf-eagle-fox-bear
- ✅ Middle-out: wolf-fox-hawk-eagle-bear

**Files Generated:** 4 images with different ordering

### ✅ Phase 2: ADVANCED EXTRACTION (COMPLETED)

#### 2.1 LSB (Least Significant Bit) Extraction
- ✅ LSB from each individual frame
- ✅ LSB from combined (add mode)
- ✅ LSB from combined (multiply mode)

**Files Generated:** 7 images
- Hidden text/data often stored in LSB plane

#### 2.2 Tiled Arrangements
- ✅ 5x1 (horizontal strip)
- ✅ 1x5 (vertical strip)
- ✅ 3x2 grid (will show 5 frames + 1 blank)
- ✅ 2x3 grid (will show 5 frames + 1 blank)

**Files Generated:** 4 images
- **Purpose:** See if arrangement reveals patterns or text

#### 2.3 Overlay with Transparency
- ✅ Stacked with decreasing opacity
- Each frame contributes less, revealing underlying patterns

**Files Generated:** 1 image
- `7_overlay_transparency.png`

#### 2.4 Averaged Image
- ✅ Average pixel values across all frames
- Reveals consistent patterns (what stays the same)

**Files Generated:** 1 image
- `8_averaged_all_frames.png`

---

## 🔍 Phase 3: DATA EXTRACTION (IN PROGRESS)

### 3.1 Extract Text from Combined Images
- [ ] LSB steganography extraction
- [ ] Check all 8 bit planes (0-7)
- [ ] Look for printable ASCII text
- [ ] Extract password-like strings

### 3.2 Pattern Detection
- [ ] QR code detection in combined images
- [ ] Text/OCR on combined images
- [ ] Shape/pattern recognition
- [ ] Look for hidden symbols or clues

### 3.3 Password Extraction
- [ ] Try extracted text as F89E9HWEFLKJ32.zip password
- [ ] Check for hex-encoded strings
- [ ] Look for base64 encoded data
- [ ] Extract animal names in order (might form password)

---

## 💡 Creative Ideas to Try Next

### 4.1 Align Based on Features
- Detect keypoints in each frame
- Align frames based on matching features
- Combine aligned frames

### 4.2 Frequency Domain Analysis
- FFT (Fast Fourier Transform) of each frame
- Combine frequency domains
- Inverse FFT to reveal hidden patterns

### 4.3 Motion Detection
- Since these are sequential frames
- Create difference maps
- Highlight what changed between frames

### 4.4 Extract from Specific Regions
- The incident notes mention "shadows moved before sound"
- Focus on shadow regions
- Combine only shadow areas

### 4.5 Animal Order Analysis
- hawk, fox, wolf, bear, eagle
- First letters: H-F-W-B-E
- Could spell something: "HFWBE" or anagrams
- Try as password variations

### 4.6 Combine with Original Image
- Combine frames with `u8x31u98x11xx12.png`
- Maybe they align or overlay in a specific way

### 4.7 Extract Metadata
- Check EXIF/XMP from combined images
- Metadata might contain clues

---

## 📊 Current Status

**Total Images Generated:** 43 combined images

**Location:** `DOWNLOADED_FILES/COMBINED_FRAMES_ANALYSIS/`

**Next Steps:**
1. ✅ Complete basic combinations
2. ✅ Generate all combination types
3. ⏳ Extract text/data from combined images
4. ⏳ Try extracted passwords
5. ⏳ Manual inspection of promising images
6. ⏳ Try creative alignment methods

---

## 🔑 Key Findings So Far

1. **All frames are same size:** 274x270 pixels, grayscale
2. **Frames represent animals:** hawk, fox, wolf, bear, eagle (in order)
3. **Incident notes clue:** "The shadows moved before the sound"
   - Suggests focusing on shadow regions
   - Motion/change is important
4. **Footage index mentions:** Frame 15 has "Warning: Creature appears in frame"
   - Frame 5 (eagle) might be special
5. **XOR images:** Often reveal hidden data in steganography
   - Check all XOR combinations carefully

---

## 🎯 Priority Actions

### High Priority:
1. Extract LSB text from XOR images
2. Check RGB channel combinations for color-coded clues
3. Extract text from LSB planes
4. Try animal order as password: `hawkfoxwolfbeareagle` or variations

### Medium Priority:
1. Manual inspection of all 43 combined images
2. Try aligning frames based on features
3. Focus on shadow regions as per incident notes

### Low Priority:
1. Frequency domain analysis
2. Combine with original puzzle image
3. Extract metadata

---

**Created:** $(date)  
**Status:** Phase 1 & 2 Complete, Phase 3 In Progress


