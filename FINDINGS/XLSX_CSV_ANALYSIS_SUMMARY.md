# XLSX/CSV Deep Analysis Summary

## ✅ Password Found: ROAD6120

### Discovery Location
- **File**: `Northern Forest Disappearances - 2024.xlsx`
- **Location**: `xl/sharedStrings.xml`
- **Method**: Extracted XLSX as ZIP, parsed XML, found hex-encoded strings

### Clues Found
1. **"WHERE THE ROAD LEADS"** - Text hint
2. **Hex**: `646F20796F75206B6E6F7720776869636820726F6164206C65616473207`
   - Decodes to: "do you know which road leads "
3. **Hidden text**: `R0A̸D̸6̷1̴2̷0` → Password: **ROAD6120**

## Best Tools for XLSX/CSV Hidden Data Analysis

### 1. **unzip + XML Parsing** ✅ (Used)
- XLSX files are ZIP archives
- Extract and parse XML files directly
- Fast and doesn't require Python libraries

### 2. **openpyxl** (Python library)
- Full Excel file manipulation
- Access formulas, comments, hyperlinks
- Requires: `pip install openpyxl`

### 3. **oletools** (Office file forensics)
- Deep analysis of OLE/Office files
- Extract metadata, macros, hidden data
- Requires: `pip install oletools`

### 4. **strings + grep** ✅ (Used)
- Quick text search in binary files
- Good for finding plaintext passwords

### 5. **xxd/hexdump** ✅ (Used)
- Decode hex-encoded strings
- Essential for finding encoded passwords

### 6. **CSV Analysis**
- `grep`, `awk`, `cut` for column analysis
- Python `csv` module for structured parsing

## Files Successfully Extracted
✅ `Forest Road Incident – DO NOT OPEN.zip` → Password: **ROAD6120**

## Next Steps
- Continue analyzing XLSX for more hidden passwords (F89E9HWEFLKJ32.zip)
- Check extracted files for additional clues
- Look for more hex-encoded strings in spreadsheet
