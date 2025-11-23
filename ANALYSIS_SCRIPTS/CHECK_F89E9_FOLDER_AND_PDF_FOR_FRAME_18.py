#!/usr/bin/env python3
"""
CHECK F89E9HWEFLKJ32 FOLDER AND PDF FOR FRAME 18
Folder: "Watts J - Final Report for Bear Den 09-13-1987"
Contains: F89E9HWEFLKJ32.zip
ZIP contains: F89E9HWEFLKJ32.pdf
"""

import sys
from pathlib import Path
import zipfile

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("DOWNLOADED_FILES")

def check_f89e9_folder_structure():
    print("\n" + "="*80)
    print("📁 F89E9HWEFLKJ32 FOLDER STRUCTURE ANALYSIS")
    print("="*80)
    
    print("\n📂 FOLDER STRUCTURE:")
    print("   Google Drive Folder: 'Watts J - Final Report for Bear Den 09-13-1987'")
    print("   └── F89E9HWEFLKJ32.zip")
    print("       └── F89E9HWEFLKJ32.pdf")
    
    # Check if ZIP exists
    zip_file = BASE_DIR / "F89E9HWEFLKJ32.zip"
    
    if zip_file.exists():
        print(f"\n✅ ZIP file found: {zip_file.name}")
        print(f"   Size: {zip_file.stat().st_size / 1024:.2f} KB")
        
        # Check ZIP contents
        try:
            with zipfile.ZipFile(zip_file, 'r') as zip_ref:
                all_files = zip_ref.namelist()
                
                print(f"\n📦 ZIP CONTENTS ({len(all_files)} files):")
                print("="*80)
                
                for filename in all_files:
                    print(f"   - {filename}")
                    
                    # Check if Frame 18
                    if 'frame18' in filename.lower() or 'frame_18' in filename.lower() or 'bear_dashcam_frame18' in filename.lower():
                        print(f"      ⚠️ FRAME 18 FOUND!")
                
                # Check for PDF
                pdf_files = [f for f in all_files if f.endswith('.pdf')]
                if pdf_files:
                    print(f"\n📄 PDF FILES:")
                    for pdf in pdf_files:
                        print(f"   - {pdf}")
                        # Check if we can read it
                        try:
                            pdf_info = zip_ref.getinfo(pdf)
                            print(f"      Size: {pdf_info.file_size / 1024:.2f} KB")
                        except:
                            pass
        except zipfile.BadZipFile:
            print("\n⚠️ ZIP file is password-protected or corrupted")
        except Exception as e:
            print(f"\n❌ Error reading ZIP: {e}")
    else:
        print(f"\n❌ ZIP file not found: {zip_file.name}")
    
    # Check extracted PDF
    pdf_file = BASE_DIR / "F89E9HWEFLKJ32_Extracted" / "F89E9HWEFLKJ32.pdf"
    
    if pdf_file.exists():
        print(f"\n✅ Extracted PDF found: {pdf_file.name}")
        print(f"   Size: {pdf_file.stat().st_size / 1024:.2f} KB")
        
        # Check if PDF has content
        if pdf_file.stat().st_size == 0:
            print(f"   ⚠️ PDF is EMPTY (0 bytes) - might be corrupted!")
        else:
            print(f"   ✅ PDF has content")
            
            # Try to read PDF for Frame 18 references
            try:
                import PyPDF2
                with open(pdf_file, 'rb') as f:
                    pdf_reader = PyPDF2.PdfReader(f)
                    num_pages = len(pdf_reader.pages)
                    print(f"\n📄 PDF INFO:")
                    print(f"   Pages: {num_pages}")
                    
                    # Search for Frame 18 in text
                    print(f"\n🔍 Searching PDF for Frame 18 references...")
                    frame_18_found = False
                    for page_num, page in enumerate(pdf_reader.pages, 1):
                        try:
                            text = page.extract_text()
                            if text:
                                text_lower = text.lower()
                                if any(ref in text_lower for ref in ['frame18', 'frame_18', 'bear_dashcam_frame18', 'creature partially']):
                                    print(f"\n   ⚠️ Frame 18 reference found on page {page_num}!")
                                    print(f"      Text: {text[:200]}...")
                                    frame_18_found = True
                        except:
                            pass
                    
                    if not frame_18_found:
                        print(f"   ❌ No Frame 18 references found in PDF text")
                    
                    # Check metadata
                    if pdf_reader.metadata:
                        print(f"\n📋 PDF METADATA:")
                        for key, value in pdf_reader.metadata.items():
                            print(f"   {key}: {value}")
                            if value and ('frame18' in str(value).lower() or '18' in str(value).lower()):
                                print(f"      ⚠️ MIGHT BE FRAME 18 REFERENCE!")
            except ImportError:
                print(f"\n⚠️ PyPDF2 not installed - cannot read PDF content")
            except Exception as e:
                print(f"\n❌ Error reading PDF: {e}")
    else:
        print(f"\n❌ Extracted PDF not found")
        print(f"   PDF might be password-protected in ZIP")
    
    print("\n" + "="*80)
    print("💡 ANALYSIS:")
    print("="*80)
    
    print("\n📁 FOLDER STRUCTURE:")
    print("   Google Drive Folder: 'Watts J - Final Report for Bear Den 09-13-1987'")
    print("   ├── F89E9HWEFLKJ32.zip (password-protected)")
    print("   └── (other files?)")
    
    print("\n🔍 CHECK:")
    print("   1. Are there OTHER files in the Google Drive folder?")
    print("   2. Is Frame 18 image in the folder (not in ZIP)?")
    print("   3. Does F89E9HWEFLKJ32.pdf contain Frame 18 reference?")
    print("   4. Is Frame 18 link in folder description?")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    check_f89e9_folder_structure()


