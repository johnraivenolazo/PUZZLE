#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CHECK PAGE 1 ANNOTATION - There's a different link!
"""

import PyPDF2

pdf_file = "BRN_OBS47_Journal_Kessler.pdf"

print("=" * 80)
print("CHECKING PAGE 1 ANNOTATION - DIFFERENT LINK FOUND!")
print("=" * 80)

with open(pdf_file, 'rb') as f:
    pdf_reader = PyPDF2.PdfReader(f)
    
    page1 = pdf_reader.pages[0]
    
    if '/Annots' in page1:
        annots = page1['/Annots']
        print(f"\nPage 1 has {len(annots)} annotations:\n")
        
        for i, annot_ref in enumerate(annots, 1):
            annot_obj = annot_ref.get_object()
            
            print(f"Annotation #{i}:")
            print(f"  Type: {annot_obj.get('/Subtype', 'N/A')}")
            print(f"  Position: {annot_obj.get('/Rect', 'N/A')}")
            
            if '/A' in annot_obj:
                action = annot_obj['/A'].get_object()
                
                if '/URI' in action:
                    uri = action['/URI']
                    print(f"  *** URI: {uri} ***")
                    
                    # This is different from Page 2!
                    if uri == 'https://drive.google.com/drive':
                        print(f"\n  *** THIS IS A DIFFERENT LINK! ***")
                        print(f"  Page 1 link: {uri}")
                        print(f"  Page 2 link: http://folders/1_swHf_OGW8FbUkkpG42iOUdUyXAISwSU")
                        print(f"\n  Checking if this leads somewhere else...")
                        
                        # Check if we can extract more from this
                        print(f"\n  Full action object:")
                        for key, value in action.items():
                            print(f"    {key}: {value}")
            
            # Check all properties
            print(f"\n  All properties:")
            for key in annot_obj.keys():
                value = annot_obj[key]
                if hasattr(value, 'get_object'):
                    try:
                        value = value.get_object()
                    except:
                        pass
                print(f"    {key}: {value}")

print("\n" + "=" * 80)
print("PAGE 1 ANNOTATION CHECK COMPLETE")
print("=" * 80)

