# PAANO NAKUHA ANG FOLDER LINK?

## 📍 **GOOGLE DRIVE FOLDER:**
https://drive.google.com/drive/folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU

**Contains:** F89E9HWEFLKJ32.zip

---

## 🔍 **EXACT PROCESS - PAANO NAKITA:**

### **STEP 1: Natagpuan ang Journal PDF**

1. **Puzzle Image** → QR Code → Form
2. **Form** → Reference Number → Spreadsheet  
3. **Spreadsheet** (E17+E29+E38 hex decoded) → ZIP file URL
4. **ZIP File** (password: ROAD6120) → Extracted files
5. **camera_frame_15.png** → XMP metadata → Base64 → Google Docs link
6. **Google Docs link** → Downloaded as `BRN_OBS47_Journal_Kessler.pdf`

---

### **STEP 2: Na-check ang PDF para sa Annotations**

**File:** `BRN_OBS47_Journal_Kessler.pdf`

**Method:** Used PyPDF2 library to extract PDF annotations

**Code:**
```python
import PyPDF2

with open("BRN_OBS47_Journal_Kessler.pdf", 'rb') as f:
    pdf_reader = PyPDF2.PdfReader(f)
    
    for page_num, page in enumerate(pdf_reader.pages, 1):
        if '/Annots' in page:  # Check if page has annotations
            annots = page['/Annots']  # Get all annotations
            
            for annot in annots:
                annot_obj = annot.get_object()
                
                # Check if it's a link annotation
                if '/A' in annot_obj:
                    action = annot_obj['/A']
                    if '/URI' in action:  # If it has a URI (link)
                        uri = action['/URI']  # Get the link!
                        print(f"Page {page_num}: {uri}")
```

---

### **STEP 3: Na-extract ang Annotations**

**Result:**

**Page 1, Annotation #1:**
- Type: `/Link` (PDF link annotation)
- URI: `https://drive.google.com/drive`
- Position: [467.16, 91.60, 495.96, 105.19]

**Page 2, Annotation #1:** ⭐⭐⭐ **ITO YUNG IMPORTANTE!**
- Type: `/Link` (PDF link annotation)
- URI: `http://folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`
- Position: [431.60, 540.73, 453.21, 554.33]
- **Folder ID:** `1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`

---

### **STEP 4: Na-complete ang URL**

**Incomplete URL from annotation:** `http://folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`

**Completed to:** `https://drive.google.com/drive/folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`

*(Incomplete URL format pero ang folder ID ay valid Google Drive folder ID)*

---

## 📋 **SUMMARY:**

### **Paanong Nakita:**

1. ✅ Na-download ang journal as PDF
2. ✅ Na-check ang PDF gamit ang PyPDF2 para sa annotations
3. ✅ Na-extract ang link annotations from Pages 1 & 2
4. ✅ Na-found ang folder ID sa Page 2 annotation
5. ✅ Na-complete ang URL to Google Drive folder

### **Tool Used:**
- **PyPDF2** - Python library para mag-extract ng PDF annotations
- **File:** `EXTRACT_PDF_ANNOTATIONS_DETAILED.py`

---

## 🎯 **ANSWER:**

**Ang folder link ay nakuha sa:**

**`BRN_OBS47_Journal_Kessler.pdf` - Page 2, Annotation #1**

**Method:** PDF annotation extraction using PyPDF2

**Annotation Type:** Link annotation (`/Link`)

**Annotation Property:** `/A` → `/URI` = `http://folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU`

**Completed URL:** https://drive.google.com/drive/folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU

---

## 💡 **KUNG SAAN NAKITA:**

- **Hindi sa text** ng PDF - walang visible link sa text
- **Nasa PDF annotations** - invisible links embedded sa PDF
- **Hindi makikita kung manual** - kailangan ng PDF annotation extraction tool
- **Kaya "hidden"** - dahil nasa annotations, hindi sa text!

---

**Kaya namin nakuha gamit ang PyPDF2 para mag-extract ng PDF annotations!**

