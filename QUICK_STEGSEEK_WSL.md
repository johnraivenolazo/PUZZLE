# 🚀 QUICK STEGSEEK COMMANDS - Run in WSL

## ⚡ MOST IMPORTANT (Run These First!)

### **1. Original Image (WITH wordlist)**
```bash
cd /mnt/c/Users/aven/Downloads/PUZZLE
stegseek DOWNLOADED_FILES/u8x31u98x11xx12.png FINDINGS/stegseek_wordlist.txt /tmp/original_extracted
file /tmp/original_extracted
cat /tmp/original_extracted
```

### **2. Original Image (WITHOUT password)**
```bash
stegseek DOWNLOADED_FILES/u8x31u98x11xx12.png '' /tmp/original_nopass
file /tmp/original_nopass
cat /tmp/original_nopass
```

### **3. Frame 15 - The Critical One! (WITH wordlist)**
```bash
stegseek "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_15.png" FINDINGS/stegseek_wordlist.txt /tmp/frame15_extracted
file /tmp/frame15_extracted
cat /tmp/frame15_extracted
```

### **4. Frame 15 (WITHOUT password)**
```bash
stegseek "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_15.png" '' /tmp/frame15_nopass
file /tmp/frame15_nopass
cat /tmp/frame15_nopass
```

---

## 🎯 IF YOU FIND SOMETHING:

Check the file type:
```bash
file /tmp/original_extracted
```

If it's text, read it:
```bash
cat /tmp/original_extracted
head -50 /tmp/original_extracted
```

If it's binary, analyze it:
```bash
xxd /tmp/original_extracted | head -20
strings /tmp/original_extracted
```

---

## 📋 ONE-LINER TO CHECK ORIGINAL + FRAME 15:

```bash
stegseek DOWNLOADED_FILES/u8x31u98x11xx12.png '' /tmp/1 && stegseek "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_15.png" '' /tmp/2 && echo "=== CHECKING RESULTS ===" && file /tmp/1 /tmp/2 && echo "=== ORIGINAL ===" && head -20 /tmp/1 && echo "=== FRAME 15 ===" && head -20 /tmp/2
```

---

## 🎯 POEM ORDER FRAMES (Hawk, Fox, Wolf, Bear, Eagle):

```bash
# Frame 1 (Hawk)
stegseek "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_01.png" '' /tmp/f1 && file /tmp/f1

# Frame 2 (Fox)
stegseek "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_02.png" '' /tmp/f2 && file /tmp/f2

# Frame 3 (Wolf)
stegseek "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_03.png" '' /tmp/f3 && file /tmp/f3

# Frame 4 (Bear)
stegseek "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_04.png" '' /tmp/f4 && file /tmp/f4

# Frame 5 (Eagle)
stegseek "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_05.png" '' /tmp/f5 && file /tmp/f5
```

---

## 🔍 CHECK ALL RESULTS:

```bash
ls -lh /tmp/*extracted /tmp/*nopass /tmp/f[1-5] 2>/dev/null
```

---

**Note:** Ang `''` ay empty string (no password). Gamitin ito pag hindi gumana ang wordlist!

