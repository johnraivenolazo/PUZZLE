#!/usr/bin/env python3
"""
EXTRACT ALL LINKS AND ANNOTATIONS FROM PDF
Found links in annotations - need to extract all of them!
"""

import pdfplumber

pdf_path = "BRN_OBS47_Journal_Kessler.pdf"

print("=" * 70)
print("EXTRACTING ALL LINKS FROM PDF ANNOTATIONS")
print("=" * 70)

all_links = []
all_annotations = []

with pdfplumber.open(pdf_path) as pdf:
    for page_num, page in enumerate(pdf.pages):
        print(f"\n{'='*70}")
        print(f"PAGE {page_num + 1}")
        print('='*70)
        
        # Extract annotations/links
        if hasattr(page, 'annots') and page.annots:
            print(f"\n⚠️  ANNOTATIONS/LINKS FOUND:")
            for annot in page.annots:
                print(f"\n  Annotation:")
                print(f"    Type: {annot.get('object_type', 'N/A')}")
                print(f"    Position: ({annot.get('x0', 0)}, {annot.get('y0', 0)})")
                
                # Extract URI if present
                uri = annot.get('uri', '')
                if uri:
                    print(f"    ⚠️  URI: {uri}")
                    all_links.append((page_num + 1, uri))
                
                # Check data field
                data = annot.get('data', {})
                if isinstance(data, dict):
                    if 'A' in data:
                        action = data['A']
                        if isinstance(action, dict) and 'URI' in action:
                            uri_bytes = action['URI']
                            if isinstance(uri_bytes, bytes):
                                uri_str = uri_bytes.decode('utf-8', errors='ignore')
                                print(f"    ⚠️  URI from data: {uri_str}")
                                if uri_str not in [link[1] for link in all_links]:
                                    all_links.append((page_num + 1, uri_str))
                
                all_annotations.append(annot)
        
        # Also check for hyperlinks in text
        text = page.extract_text()
        if text:
            import re
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text)
            if urls:
                print(f"\n⚠️  URLs IN TEXT:")
                for url in set(urls):
                    print(f"    {url}")
                    if url not in [link[1] for link in all_links]:
                        all_links.append((page_num + 1, url))

print("\n" + "=" * 70)
print("SUMMARY - ALL LINKS FOUND")
print("=" * 70)

if all_links:
    print("\n⚠️  ALL LINKS DISCOVERED:")
    for page, link in all_links:
        print(f"\n  Page {page}:")
        print(f"    {link}")
        
        # Check if it's a Google Drive/Folder link
        if 'drive.google.com' in link or 'folders' in link:
            print(f"    ⚠️  GOOGLE DRIVE LINK!")
            # Try to convert folder link to proper format
            if 'folders/' in link:
                folder_id = link.split('folders/')[-1]
                proper_link = f"https://drive.google.com/drive/folders/{folder_id}"
                print(f"    → Proper link: {proper_link}")
else:
    print("\nNo links found in annotations")

print("\n" + "=" * 70)
print("NEXT STEPS")
print("=" * 70)

print("""
Found Google Drive folder link!
This might contain the submission instructions!

Check the Google Drive folder for:
- Submission form
- Instructions on how to submit
- Final submission link
""")

print("=" * 70)




