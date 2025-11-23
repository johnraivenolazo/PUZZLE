#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ANALYZE FORM RESPONSE URL
Maybe this URL contains clues or is the submission location
"""

import re

print("=" * 80)
print("ANALYZE FORM RESPONSE URL")
print("=" * 80)

form_url = "https://docs.google.com/forms/u/1/d/e/1FAIpQLSfNqmPDbXm084XoAyzN8yO7rNse17OBt1PdkYOMowFcdyAH3A/formResponse"

print(f"\nForm Response URL: {form_url}")

# Extract form ID
form_id_match = re.search(r'/d/e/([^/]+)', form_url)
if form_id_match:
    form_id = form_id_match.group(1)
    print(f"\nForm ID: {form_id}")
    print(f"Length: {len(form_id)} characters")

# Check if form ID decodes to something
print("\n" + "=" * 80)
print("ANALYZING FORM ID:")
print("=" * 80)

form_id = "1FAIpQLSfNqmPDbXm084XoAyzN8yO7rNse17OBt1PdkYOMowFcdyAH3A"

print(f"\nForm ID: {form_id}")

# This looks like a Base64-encoded form ID (Google Forms use this format)
# But it's not standard Base64 - it's a Google Forms specific ID

# Check if it contains any patterns
print("\nChecking for patterns:")
print(f"  Contains 'FAIpQL': {form_id.startswith('1FAIpQL')}")
print(f"  This is a Google Forms form ID format")

# Maybe the form ID itself is a clue?
# Or maybe we need to use this URL differently?

print("\n" + "=" * 80)
print("CONFIRMATION PAGE ANALYSIS:")
print("=" * 80)

print("""
From the confirmation page image:
- "Your response has been recorded"
- "Submit another response" link
- "Contact form owner" link ⭐⭐⭐ THIS MIGHT BE IT!

The "Contact form owner" link might lead to submission instructions!
Or the form owner's email might be where to submit!
""")

print("\n" + "=" * 80)
print("KEY FINDING:")
print("=" * 80)

print("""
The confirmation page has:
- "Contact form owner" link

This might be where the submission instructions are!
Click the "Contact form owner" link - it might:
1. Show the form owner's email
2. Lead to submission instructions
3. Or be the submission location itself

The professor said instructions will be VISIBLE - and "Contact form owner" 
is visible on the confirmation page!
""")

print("\n" + "=" * 80)
print("ACTION:")
print("=" * 80)

print("""
1. On the confirmation page, click "Contact form owner"
2. This might show:
   - Form owner's email (where to submit)
   - Submission instructions
   - Or a link to instructions

The "Contact form owner" link is the visible instruction on the confirmation page!
""")

print("\n" + "=" * 80)

