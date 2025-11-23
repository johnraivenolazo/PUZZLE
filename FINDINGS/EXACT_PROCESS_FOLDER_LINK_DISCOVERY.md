# EXACT PROCESS - PAANO NAKUHA ANG FOLDER LINK

## 📍 **TARGET:**
Google Drive Folder: `https://drive.google.com/drive/folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`
Contains: F89E9HWEFLKJ32.zip

---

## 🔍 **EXACT METHOD - STEP BY STEP:**

### **METHOD: PDF Annotation Extraction**

**File:** `BRN_OBS47_Journal_Kessler.pdf`

**Tool:** PyPDF2 (Python library)

**Process:**

1. **Open PDF file**
   ```python
   import PyPDF2
   pdf = PyPDF2.PdfReader(open('BRN_OBS47_Journal_Kessler.pdf', 'rb'))
   ```

2. **Check each page for annotations**
   ```python
   for page_num, page in enumerate(pdf.pages, 1):
       if '/Annots' in page:  # Does this page have annotations?
           annots = page['/Annots']  # Get all annotations
   ```

3. **Extract each annotation**
   ```python
   for annot in annots:
       annot_obj = annot.get_object()  # Get annotation object
       
       # Check if it's a link
       if '/A' in annot_obj:
           action = annot_obj['/A']  # Get action
           
           # Check if it has a URI (URL link)
           if '/URI' in action:
               uri = action['/URI']  # GET THE LINK!
               print(f"Found link: {uri}")
   ```

---

## 🎯 **EXACT RESULT:**

**Page 2, Annotation #1:**
- **Type:** `/Link` (PDF link annotation)
- **Position:** [431.60742, 540.73828, 453.21094, 554.33203]
- **Action:** `/A` → `/URI`
- **URI (Link):** `http://folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`

**Note:** Incomplete URL format pero ang folder ID ay valid!

**Complete URL:** `https://drive.google.com/drive/folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`

---

## 💡 **BAKIT "HIDDEN"?**

**Hindi visible sa text** ng PDF:
- Hindi makikita kapag nag-read ng text
- Hindi makikita kapag nag-print
- Hindi makikita kapag nag-copy/paste

**Nasa PDF annotations:**
- Invisible links embedded sa PDF structure
- Kailangan ng special tool (PyPDF2/pdfplumber) para ma-extract
- "Hidden" = hindi sa text, nasa PDF structure!

---

## 📄 **THE FILE THAT CONTAINS IT:**

**`BRN_OBS47_Journal_Kessler.pdf`**

**Specific location:**
- **Page 2**
- **Annotation #1**
- **Property:** `/A` → `/URI` = `http://folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`

---

## 🔧 **HOW TO SEE IT YOURSELF:**

### **Option 1: Python Script**
Run: `python EXTRACT_PDF_ANNOTATIONS_DETAILED.py`

### **Option 2: Open PDF in Viewer**
1. Open `BRN_OBS47_Journal_Kessler.pdf` in Adobe Acrobat or similar
2. Go to Page 2
3. Look for clickable links/hyperlinks
4. Hover over areas - might be invisible links

### **Option 3: Check PDF Properties**
- Right-click on Page 2
- Check for annotations/links
- Some PDF viewers show annotation layer

---

## ✅ **SUMMARY:**

**Paano nakuha:**
1. ✅ Na-download ang journal PDF
2. ✅ Na-used ang PyPDF2 para mag-extract ng annotations
3. ✅ Na-found ang link annotation sa Page 2
4. ✅ Na-extracted ang URI: `http://folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`
5. ✅ Na-complete ang URL to: `https://drive.google.com/drive/folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`

**Tool Used:** PyPDF2 (Python library)
**Method:** PDF annotation extraction
**File:** `BRN_OBS47_Journal_Kessler.pdf` - Page 2

---

**Kaya "hidden" - dahil nasa PDF annotations structure, hindi sa visible text!**

