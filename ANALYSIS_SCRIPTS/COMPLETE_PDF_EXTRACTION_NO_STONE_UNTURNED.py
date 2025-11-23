#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
COMPLETE PDF EXTRACTION - NO STONE UNTURNED
Extract EVERYTHING from PDF: annotations, metadata, form fields, bookmarks, JavaScript, etc.
"""

import sys
import json

pdf_file = "BRN_OBS47_Journal_Kessler.pdf"

print("=" * 80)
print("COMPLETE PDF EXTRACTION - NO STONE UNTURNED")
print("=" * 80)

all_findings = {
    'annotations': [],
    'metadata': {},
    'bookmarks': [],
    'form_fields': [],
    'javascript': [],
    'urls': [],
    'emails': [],
    'hidden_text': []
}

# Try PyPDF2
try:
    import PyPDF2
    print("\nUsing PyPDF2 for complete extraction...\n")
    
    with open(pdf_file, 'rb') as f:
        pdf_reader = PyPDF2.PdfReader(f)
        
        print(f"PDF has {len(pdf_reader.pages)} pages\n")
        
        # Check document metadata
        print("=" * 80)
        print("DOCUMENT METADATA")
        print("=" * 80)
        
        if pdf_reader.metadata:
            print("\nDocument metadata found:")
            for key, value in pdf_reader.metadata.items():
                print(f"  {key}: {value}")
                all_findings['metadata'][key] = str(value)
        else:
            print("  No metadata found")
        
        # Check document info
        if hasattr(pdf_reader, 'xmp_metadata') and pdf_reader.xmp_metadata:
            print("\nXMP metadata found:")
            print(f"  {pdf_reader.xmp_metadata}")
            all_findings['metadata']['xmp'] = str(pdf_reader.xmp_metadata)
        
        # Check all pages
        print("\n" + "=" * 80)
        print("CHECKING ALL PAGES - COMPLETE EXTRACTION")
        print("=" * 80)
        
        for page_num, page in enumerate(pdf_reader.pages, 1):
            print(f"\n{'=' * 80}")
            print(f"PAGE {page_num} - COMPLETE ANALYSIS")
            print(f"{'=' * 80}")
            
            # Extract text
            try:
                text = page.extract_text()
                if text:
                    print(f"\nPage {page_num} text length: {len(text)} characters")
                    
                    # Check for URLs in text
                    import re
                    urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text)
                    emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
                    
                    if urls:
                        print(f"\n  [URLS IN TEXT]:")
                        for url in urls:
                            print(f"    {url}")
                            all_findings['urls'].append({'page': page_num, 'type': 'text', 'url': url})
                    
                    if emails:
                        print(f"\n  [EMAILS IN TEXT]:")
                        for email in emails:
                            print(f"    {email}")
                            all_findings['emails'].append({'page': page_num, 'type': 'text', 'email': email})
            except Exception as e:
                print(f"  Error extracting text: {e}")
            
            # Check annotations - COMPLETE EXTRACTION
            if '/Annots' in page:
                annots = page['/Annots']
                print(f"\n  Page {page_num} has {len(annots)} annotations:")
                
                for i, annot_ref in enumerate(annots, 1):
                    try:
                        annot_obj = annot_ref.get_object()
                        
                        print(f"\n    Annotation #{i}:")
                        
                        annotation_data = {
                            'page': page_num,
                            'index': i,
                            'type': None,
                            'subtype': None,
                            'properties': {},
                            'uri': None,
                            'contents': None,
                            'subject': None,
                            'title': None,
                            'popup': None,
                            'rect': None,
                            'all_keys': []
                        }
                        
                        # Get ALL keys in annotation
                        all_keys = list(annot_obj.keys())
                        annotation_data['all_keys'] = [str(k) for k in all_keys]
                        print(f"      All keys: {all_keys}")
                        
                        # Extract ALL properties
                        for key in all_keys:
                            try:
                                value = annot_obj[key]
                                
                                # Convert IndirectObject to actual object
                                if hasattr(value, 'get_object'):
                                    try:
                                        value = value.get_object()
                                    except:
                                        pass
                                
                                # Store property
                                annotation_data['properties'][str(key)] = str(value)
                                
                                # Print important ones
                                if key == '/Type':
                                    annotation_data['type'] = str(value)
                                    print(f"      Type: {value}")
                                
                                if key == '/Subtype':
                                    annotation_data['subtype'] = str(value)
                                    print(f"      Subtype: {value}")
                                
                                if key == '/Rect':
                                    annotation_data['rect'] = value
                                    print(f"      Position: {value}")
                                
                                if key == '/Contents':
                                    contents = value
                                    if hasattr(contents, 'get_object'):
                                        contents = contents.get_object()
                                    annotation_data['contents'] = str(contents)
                                    print(f"      Contents: {contents}")
                                
                                if key == '/Subj':
                                    subj = value
                                    if hasattr(subj, 'get_object'):
                                        subj = subj.get_object()
                                    annotation_data['subject'] = str(subj)
                                    print(f"      Subject: {subj}")
                                
                                if key == '/T':
                                    title = value
                                    if hasattr(title, 'get_object'):
                                        title = title.get_object()
                                    annotation_data['title'] = str(title)
                                    print(f"      Title: {title}")
                                
                                # CRITICAL: Check for URI (link)
                                if key == '/A':
                                    action = value
                                    if hasattr(action, 'get_object'):
                                        action = action.get_object()
                                    
                                    print(f"      Action: {action}")
                                    
                                    # Check if it's a URI action
                                    if isinstance(action, dict):
                                        if '/URI' in action:
                                            uri = action['/URI']
                                            annotation_data['uri'] = str(uri)
                                            print(f"      *** URI/LINK: {uri} ***")
                                            all_findings['urls'].append({
                                                'page': page_num,
                                                'type': 'annotation',
                                                'annotation': i,
                                                'uri': str(uri)
                                            })
                                        
                                        # Check all action properties
                                        for action_key, action_value in action.items():
                                            if action_key not in ['/URI']:
                                                if hasattr(action_value, 'get_object'):
                                                    try:
                                                        action_value = action_value.get_object()
                                                    except:
                                                        pass
                                                print(f"        Action {action_key}: {action_value}")
                                
                                # Check Popup
                                if key == '/Popup':
                                    popup = value
                                    if hasattr(popup, 'get_object'):
                                        popup = popup.get_object()
                                    
                                    print(f"      Popup: {popup}")
                                    annotation_data['popup'] = str(popup)
                                    
                                    # Get popup contents if available
                                    if isinstance(popup, dict):
                                        if '/Contents' in popup:
                                            popup_contents = popup['/Contents']
                                            if hasattr(popup_contents, 'get_object'):
                                                popup_contents = popup_contents.get_object()
                                            print(f"        Popup Contents: {popup_contents}")
                                
                                # Check for any other interesting keys
                                if key not in ['/Type', '/Subtype', '/Rect', '/Contents', '/Subj', '/T', '/A', '/Popup', '/F', '/Border', '/StructParent']:
                                    if hasattr(value, 'get_object'):
                                        try:
                                            value = value.get_object()
                                        except:
                                            pass
                                    print(f"      {key}: {value}")
                            
                            except Exception as e:
                                print(f"      Error reading {key}: {e}")
                        
                        all_findings['annotations'].append(annotation_data)
                        
                    except Exception as e:
                        print(f"      Error reading annotation #{i}: {e}")
            else:
                print(f"\n  Page {page_num}: No annotations")
            
            # Check for form fields
            if '/Annots' in page:
                annots = page.get('/Annots', [])
                for annot_ref in annots:
                    try:
                        annot_obj = annot_ref.get_object()
                        if annot_obj.get('/Subtype') == '/Widget':  # Form field
                            form_field = {
                                'page': page_num,
                                'field': str(annot_obj)
                            }
                            all_findings['form_fields'].append(form_field)
                            print(f"\n  Form field found on page {page_num}")
                    except:
                        pass
        
        # Check bookmarks/outline
        print("\n" + "=" * 80)
        print("CHECKING BOOKMARKS/OUTLINE")
        print("=" * 80)
        
        if pdf_reader.outline:
            print(f"\nFound {len(pdf_reader.outline)} bookmarks/outline items:")
            for item in pdf_reader.outline:
                print(f"  {item}")
                all_findings['bookmarks'].append(str(item))
        else:
            print("  No bookmarks/outline found")
        
        # Check for JavaScript (if any)
        print("\n" + "=" * 80)
        print("CHECKING FOR JAVASCRIPT")
        print("=" * 80)
        
        try:
            if '/Names' in pdf_reader.trailer:
                names = pdf_reader.trailer['/Names']
                if hasattr(names, 'get_object'):
                    names = names.get_object()
                    print(f"  Names object: {names}")
        except Exception as e:
            print(f"  Error checking JavaScript: {e}")
        
        # Check root object for anything else
        print("\n" + "=" * 80)
        print("CHECKING ROOT OBJECT")
        print("=" * 80)
        
        try:
            root = pdf_reader.trailer.get('/Root', {})
            if hasattr(root, 'get_object'):
                root = root.get_object()
            
            root_keys = list(root.keys()) if isinstance(root, dict) else []
            print(f"\n  Root object keys: {root_keys}")
            
            for key in root_keys:
                if key not in ['/Pages', '/Type', '/Metadata']:
                    value = root[key]
                    if hasattr(value, 'get_object'):
                        try:
                            value = value.get_object()
                        except:
                            pass
                    print(f"    {key}: {value}")
        except Exception as e:
            print(f"  Error checking root: {e}")

except Exception as e:
    print(f"PyPDF2 error: {e}")
    import traceback
    traceback.print_exc()

# Final summary
print("\n" + "=" * 80)
print("COMPLETE SUMMARY - ALL FINDINGS")
print("=" * 80)

print(f"\nTotal annotations: {len(all_findings['annotations'])}")
for ann in all_findings['annotations']:
    print(f"\n  Page {ann['page']}, Annotation #{ann['index']}:")
    print(f"    Type: {ann['subtype']}")
    if ann['uri']:
        print(f"    *** URI: {ann['uri']} ***")
    if ann['contents']:
        print(f"    Contents: {ann['contents'][:100]}...")
    if ann['subject']:
        print(f"    Subject: {ann['subject']}")
    if ann['title']:
        print(f"    Title: {ann['title']}")

print(f"\nTotal URLs found: {len(all_findings['urls'])}")
for url_info in all_findings['urls']:
    print(f"  Page {url_info['page']} ({url_info['type']}): {url_info.get('uri') or url_info.get('url')}")

print(f"\nTotal emails found: {len(all_findings['emails'])}")
for email_info in all_findings['emails']:
    print(f"  Page {email_info['page']}: {email_info['email']}")

print(f"\nTotal bookmarks: {len(all_findings['bookmarks'])}")
print(f"Total form fields: {len(all_findings['form_fields'])}")
print(f"Total JavaScript items: {len(all_findings['javascript'])}")

# Save to file
with open('COMPLETE_PDF_EXTRACTION_RESULTS.json', 'w', encoding='utf-8') as f:
    json.dump(all_findings, f, indent=2, default=str)

print("\n" + "=" * 80)
print("COMPLETE EXTRACTION FINISHED - NO STONE UNTURNED!")
print("=" * 80)
print("\nResults saved to: COMPLETE_PDF_EXTRACTION_RESULTS.json")

