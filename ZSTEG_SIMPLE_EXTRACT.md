# ✅ Working ZSTEG Commands - Try These!

## The Problem:
The `zsteg -E` command syntax might be different. Try these simpler methods:

---

## **Method 1: Save Full zsteg Output** (Easiest!)
```bash
cd /mnt/c/Users/aven/Downloads/PUZZLE
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -a > /tmp/zsteg_full.txt
cat /tmp/zsteg_full.txt
```

---

## **Method 2: Try Different zsteg Syntax**

Some versions of zsteg use different flags. Try:

```bash
# Option A: Direct output
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b4,g,lsb,xy" > /tmp/b4_g.txt

# Option B: With -o flag
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b4,g,lsb,xy" -o /tmp/b4_g.bin

# Option C: Using stdout redirection
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b4,g,lsb,xy" 2>/tmp/b4_g.txt
```

---

## **Method 3: Use the Working Script**
```bash
chmod +x ZSTEG_EXTRACT_WORKING.sh
bash ZSTEG_EXTRACT_WORKING.sh
```

---

## **Method 4: Manual Inspection (If extraction doesn't work)**

Since we already know what's in each bit plane, we can work with what we have:

### **Interesting Findings:**
1. **b4,g,lsb,xy** = `"#334DC3"` (color code)
2. **b1,bgr,lsb,xy** = Adobe Photoshop Color swatch (18720 colors!)
3. **b4,rgb,msb,xy** = `HDDDDDDD`

### **Try Decoding #334DC3:**
```bash
# Convert hex color to RGB
python3 -c "print('RGB:', tuple(int('#334DC3'[i:i+2], 16) for i in (1, 3, 5)))"

# Or try as hex string
python3 -c "print(bytes.fromhex('334DC3').decode('utf-8', errors='ignore'))"

# Or try as ASCII
python3 -c "print(chr(0x33), chr(0x4D), chr(0xC3))"
```

---

## **Method 5: Check Other Images**

Since extraction might be tricky, check Frame 15:

```bash
zsteg "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_15.png"
```

---

## **Quick Check - What zsteg Version?**

```bash
zsteg --version
# or
zsteg --help
```

This will show the correct syntax for your version!

---

## **Most Likely Working Command:**

```bash
cd /mnt/c/Users/aven/Downloads/PUZZLE
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b4,g,lsb,xy" > /tmp/extract.txt 2>&1
cat /tmp/extract.txt
```

If that doesn't create a file, try saving the stdout directly:
```bash
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b4,g,lsb,xy" 2>/tmp/error.txt 1>/tmp/output.txt
cat /tmp/output.txt
cat /tmp/error.txt
```

