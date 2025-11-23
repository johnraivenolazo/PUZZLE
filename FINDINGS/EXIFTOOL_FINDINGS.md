# ExifTool Findings - New Discovery!

## 🎉 MAJOR FINDING:

### Base64-Encoded Google Docs URL Found!
**Location:** User Comment field in camera_frame_15.png metadata

**Encoded:** `aHR0cHM6Ly9kb2NzLmdvb2dsZS5jb20vZG9jdW1lbnQvZC8xd09PcDB4Q0ZNZGZYRjlkaWFueVlVbHFSczBMSl9keEdtam0xRi1YTEFiVS9lZGl0P3VzcD1zaGFyaW5n`

**Decoded:** `https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit?usp=sharing`

## 📋 OTHER METADATA FOUND:

### Creator:
- **Mary Collin Hampershire**

### Rights:
- **Bickend Forestries Inc.**

### Other Fields:
- Instance ID: `xmp:iid:3f4975b9-48ae-42b0-b210-cf8f6413275d`
- Created by: **GPT-4o**
- Title: `image.png`

## 🔍 ANALYSIS:

### Document ID:
`1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU`

**Tested as password:**
- Full document ID
- All variations (lowercase, uppercase, without dashes/underscores)
- Parts of document ID
- All combinations

**Result:** ❌ None worked as password

## 💡 HYPOTHESIS:

The password might be:
1. **In the Google Docs document itself** - Need to access it
2. **Derived from the document ID** - Different encoding/format
3. **In the document content** - Password might be written in the doc
4. **Related to Creator/Rights** - Different combination

## 📋 NEXT STEPS:

1. **Access the Google Docs** - Check if password is in the document
2. **Try more document ID variations** - Different encodings
3. **Check if password is in document content** - If accessible
