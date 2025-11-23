#!/usr/bin/env python3
"""
Check the Google Docs URL from Frame 15 XMP metadata
Try to access and see if it contains submission instructions or password
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import urllib.request
import urllib.error
import re

def check_google_docs_url():
    """Check the Google Docs URL"""
    url = "https://docs.google.com/document/d/1wOOp0xCFMdfXF9dianyYUlqRs0LJ_dxGmjm1F-XLAbU/edit?usp=sharing"
    
    print("Checking Google Docs URL from Frame 15 XMP Metadata")
    print("="*60)
    print(f"URL: {url}\n")
    
    results = {
        'url': url,
        'accessible': False,
        'content': None,
        'keywords_found': [],
        'possible_password': None,
        'submission_instructions': None
    }
    
    try:
        # Try to access the URL
        print("Attempting to access URL...")
        req = urllib.request.Request(url)
        req.add_header('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        
        with urllib.request.urlopen(req, timeout=10) as response:
            html = response.read().decode('utf-8', errors='ignore')
            results['accessible'] = True
            results['content'] = html[:5000]  # First 5000 chars
            
            print("✓ URL is accessible")
            print(f"Content length: {len(html)} bytes\n")
            
            # Search for keywords
            keywords = [
                'password', 'pass', 'submit', 'submission', 'instruction',
                'thedenisopen', 'denisopen', 'den', 'open',
                'F89E9HWEFLKJ32', 'f89e9hweflkj32',
                'email', 'form', 'answer', 'solution'
            ]
            
            print("=== Searching for Keywords ===")
            found_keywords = []
            for keyword in keywords:
                if keyword.lower() in html.lower():
                    found_keywords.append(keyword)
                    # Find context
                    pattern = re.compile(re.escape(keyword), re.IGNORECASE)
                    matches = list(pattern.finditer(html))
                    if matches:
                        match = matches[0]
                        start = max(0, match.start() - 100)
                        end = min(len(html), match.end() + 100)
                        context = html[start:end].replace('\n', ' ').replace('\r', ' ')
                        print(f"  ✓ '{keyword}' found")
                        print(f"    Context: ...{context}...")
            
            results['keywords_found'] = found_keywords
            
            # Extract text content (remove HTML tags)
            text = re.sub(r'<[^>]+>', ' ', html)
            text = re.sub(r'\s+', ' ', text)
            
            # Look for password patterns
            password_patterns = [
                r'password[:\s]+([A-Za-z0-9]{8,})',
                r'pass[:\s]+([A-Za-z0-9]{8,})',
                r'code[:\s]+([A-Za-z0-9]{8,})',
                r'F89E9HWEFLKJ32',
            ]
            
            print("\n=== Searching for Password Patterns ===")
            for pattern in password_patterns:
                matches = re.findall(pattern, text, re.IGNORECASE)
                if matches:
                    print(f"  ✓ Pattern '{pattern}' found: {matches[0]}")
                    results['possible_password'] = matches[0]
            
            # Look for submission instructions
            instruction_patterns = [
                r'submit[^.]{0,200}',
                r'instruction[^.]{0,200}',
                r'email[^.]{0,200}',
                r'send[^.]{0,200}',
            ]
            
            print("\n=== Searching for Submission Instructions ===")
            instructions = []
            for pattern in instruction_patterns:
                matches = re.findall(pattern, text, re.IGNORECASE)
                if matches:
                    for match in matches[:3]:
                        if len(match.strip()) > 10:
                            instructions.append(match.strip())
                            print(f"  ✓ Found: {match.strip()[:100]}...")
            
            if instructions:
                results['submission_instructions'] = instructions
            
            # Save HTML content
            output_file = "FINDINGS/GOOGLE_DOCS_CONTENT.html"
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(html)
            print(f"\n✓ Saved HTML content to {output_file}")
            
    except urllib.error.HTTPError as e:
        print(f"✗ HTTP Error: {e.code} - {e.reason}")
        if e.code == 403:
            print("  → Document might require permission")
        elif e.code == 404:
            print("  → Document not found")
    except urllib.error.URLError as e:
        print(f"✗ URL Error: {e.reason}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    # Save results
    results_file = "FINDINGS/GOOGLE_DOCS_CHECK_RESULTS.txt"
    with open(results_file, 'w', encoding='utf-8') as f:
        f.write("Google Docs URL Check Results\n")
        f.write("="*60 + "\n\n")
        f.write(f"URL: {results['url']}\n")
        f.write(f"Accessible: {results['accessible']}\n\n")
        
        if results['keywords_found']:
            f.write("=== Keywords Found ===\n")
            for keyword in results['keywords_found']:
                f.write(f"  - {keyword}\n")
            f.write("\n")
        
        if results['possible_password']:
            f.write(f"=== Possible Password ===\n")
            f.write(f"  {results['possible_password']}\n\n")
        
        if results['submission_instructions']:
            f.write("=== Submission Instructions ===\n")
            for inst in results['submission_instructions']:
                f.write(f"  {inst}\n")
            f.write("\n")
        
        if results['content']:
            f.write("=== Content Preview ===\n")
            f.write(results['content'][:2000])
    
    print(f"\n✓ Results saved to {results_file}")
    
    return results

def main():
    results = check_google_docs_url()
    
    if results['accessible']:
        print("\n✓ Document is accessible!")
        if results['keywords_found']:
            print(f"  Found {len(results['keywords_found'])} keywords")
        if results['possible_password']:
            print(f"  Possible password: {results['possible_password']}")
        if results['submission_instructions']:
            print(f"  Found {len(results['submission_instructions'])} instruction snippets")
    else:
        print("\n✗ Could not access document")
        print("  → Try opening it manually in browser")

if __name__ == "__main__":
    main()


