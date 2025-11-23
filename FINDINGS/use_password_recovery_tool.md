# 🔐 How to Use Password Recovery Tool with Wordlist

## 📁 Files Created:
- `password_wordlist.txt` - Contains 200+ possible passwords

---

## 🛠️ RECOMMENDED TOOLS:

### 1. **John the Ripper** (Best for ZIP files)
- Download: https://www.openwall.com/john/
- Command: `john --wordlist=password_wordlist.txt F89E9HWEFLKJ32.zip`

### 2. **Hashcat** (Fast GPU acceleration)
- Download: https://hashcat.net/hashcat/
- Command: `hashcat -m 13600 -a 0 F89E9HWEFLKJ32.zip password_wordlist.txt`

### 3. **ZIP Password Recovery** (Windows GUI)
- Download: https://www.lostmypass.com/file-types/zip/
- Or search "ZIP password recovery tool" on Google

### 4. **Advanced Archive Password Recovery** (Commercial)
- Download: https://www.elcomsoft.com/archpr.html
- Has free trial

---

## 📋 STEPS TO USE:

### Option 1: Using John the Ripper (Command Line)

1. **Download John the Ripper**
2. **Extract the ZIP file**
3. **Open Command Prompt/Terminal**
4. **Navigate to folder:**
   ```bash
   cd C:\Users\aven\Downloads\PUZZLE
   ```
5. **Run:**
   ```bash
   john --wordlist=password_wordlist.txt F89E9HWEFLKJ32.zip
   ```

### Option 2: Using GUI Tool (Easier)

1. **Download a ZIP password recovery tool** (like Advanced Archive Password Recovery)
2. **Open the tool**
3. **Select:** `F89E9HWEFLKJ32.zip`
4. **Load wordlist:** `password_wordlist.txt`
5. **Click "Start" or "Recover"**

---

## 💡 TIPS:

- The wordlist file contains 200+ passwords we've tried
- These tools will try them automatically
- If password is found, it will be displayed
- Some tools can also do brute-force if wordlist doesn't work

---

## 🎯 QUICK START:

**Easiest Method:**
1. Download "Advanced Archive Password Recovery" (free trial)
2. Open `F89E9HWEFLKJ32.zip`
3. Load `password_wordlist.txt` as dictionary
4. Click Start

---

**The wordlist file is ready to use!**




