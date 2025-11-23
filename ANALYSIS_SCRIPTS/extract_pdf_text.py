#!/usr/bin/env python3
"""
Extract text from PDF to find hidden content
"""

import os

print("=" * 70)
print("EXTRACTING TEXT FROM PDF")
print("=" * 70)

pdf_path = "spreadsheet_hidden_check.pdf"

if os.path.exists(pdf_path):
    print(f"PDF file found: {pdf_path} ({os.path.getsize(pdf_path)} bytes)")
    
    # Try PyPDF2
    try:
        import PyPDF2
        print("\nTrying PyPDF2...")
        with open(pdf_path, "rb") as f:
            pdf_reader = PyPDF2.PdfReader(f)
            print(f"Number of pages: {len(pdf_reader.pages)}")
            
            all_text = ""
            for page_num, page in enumerate(pdf_reader.pages, 1):
                text = page.extract_text()
                all_text += text
                print(f"\nPage {page_num} text length: {len(text)}")
                if text.strip():
                    print(f"First 200 chars: {text[:200]}")
            
            # Save extracted text
            with open("pdf_extracted_text.txt", "w", encoding="utf-8") as f:
                f.write(all_text)
            print(f"\n✓ Saved all PDF text to: pdf_extracted_text.txt")
            
    except ImportError:
        print("PyPDF2 not installed. Installing...")
        os.system("pip install PyPDF2")
        print("Please run again after installation.")
    except Exception as e:
        print(f"Error with PyPDF2: {e}")
    
    # Try pdfplumber (better text extraction)
    try:
        import pdfplumber
        print("\nTrying pdfplumber (better extraction)...")
        with pdfplumber.open(pdf_path) as pdf:
            print(f"Number of pages: {len(pdf.pages)}")
            
            all_text_plumber = ""
            for page_num, page in enumerate(pdf.pages, 1):
                text = page.extract_text()
                if text:
                    all_text_plumber += text
                    print(f"\nPage {page_num}:")
                    print(text[:500])
            
            # Also check for tables
            print("\n" + "=" * 70)
            print("EXTRACTING TABLES FROM PDF")
            print("=" * 70)
            for page_num, page in enumerate(pdf.pages, 1):
                tables = page.extract_tables()
                if tables:
                    print(f"\nPage {page_num} has {len(tables)} table(s)")
                    for table_num, table in enumerate(tables, 1):
                        print(f"\nTable {table_num}:")
                        for row in table[:10]:  # First 10 rows
                            print(f"  {row}")
            
            # Save extracted text
            with open("pdf_extracted_text_plumber.txt", "w", encoding="utf-8") as f:
                f.write(all_text_plumber)
            print(f"\n✓ Saved PDF text (pdfplumber) to: pdf_extracted_text_plumber.txt")
            
    except ImportError:
        print("pdfplumber not installed. Installing...")
        os.system("pip install pdfplumber")
        print("Please run again after installation.")
    except Exception as e:
        print(f"Error with pdfplumber: {e}")

else:
    print(f"PDF file not found: {pdf_path}")

print("\n" + "=" * 70)




