# Frames Hidden Text Analysis - Low Brightness Extraction

## ✅ User Confirmation

### Key Findings:
1. **5 frames in center have hidden words**
2. **In dark screenshots:** Words like "SEND" and "NAME" glow faintly
3. **In bright images:** Text is "burned out" (overexposed, solid white/red blobs)
4. **Solution:** Need **LOWER brightness** to see hidden text in frames
5. **Fox frame:** Contains "YOUR" (confirmed by user)

### The Entity:
- **Distorted figure on far right** = "Game Master" / Entity
- This is the character you're submitting your name to
- Adds to the puzzle lore

---

## 🔍 Extraction Strategy

### Problem:
- High brightness = text burned out (white/red blobs)
- Need LOW brightness to reveal glowing text

### Solution:
1. **Reduce brightness** (0.1 - 0.5 levels)
2. **Increase contrast** (to make text visible)
3. **Extract LSB** from darkened images
4. **Check all bit planes** with low brightness

---

## 📋 Expected Words

Based on user confirmation:
- **"SEND"** - visible in dark screenshots
- **"NAME"** - visible in dark screenshots  
- **"YOUR"** - confirmed in Fox frame
- **Other words** - to be extracted from other frames

### Possible Complete Phrase:
- `SEND YOUR [word] NAME`
- `SEND YOUR FULL REAL NAME` (matches original LSB!)
- Or words from each frame in poem order

---

## 🎯 Poem Order Extraction

### Order: hawk → fox → wolf → bear → eagle

1. **Hawk frame:** Extract word (with low brightness)
2. **Fox frame:** Extract "YOUR" (confirmed)
3. **Wolf frame:** Extract word (with low brightness)
4. **Bear frame:** Extract word (with low brightness)
5. **Eagle frame:** Extract word (with low brightness)

### Combined Result:
- Might be: `[hawk] YOUR [wolf] [bear] [eagle]`
- Or: `SEND YOUR [hawk] [wolf] [bear] [eagle] NAME`
- Or complete phrase from all frames

---

## 💡 Connection to Original LSB

### Original Image LSB said:
**"SEND YOUR FULL REAL NAME"**

### Frames might contain:
- Individual words from this phrase
- Or additional words to complete it
- Or words in poem order that form a code

---

## 🔬 Technical Approach

### Methods to Try:
1. ✅ Reduce brightness (0.1 - 0.5)
2. ✅ Increase contrast (3.0x)
3. ✅ Extract LSB from darkened images
4. ✅ Check all bit planes (0-7) with low brightness
5. ✅ Invert and darken
6. ✅ Look for glowing text patterns

---

## 📊 Status

- ✅ Confirmed: Fox frame has "YOUR"
- ✅ Confirmed: "SEND" and "NAME" visible in dark screenshots
- ⏳ Extracting from all frames with low brightness
- ⏳ Combining words in poem order
- ⏳ Forming complete phrase

---

**Next:** Extract all words from frames using low brightness, then combine in poem order!


