#!/usr/bin/env python3
"""
Extract and combine URLs from spreadsheet reference numbers
"""

print("=" * 70)
print("EXTRACTING URLS FROM SPREADSHEET REFERENCE NUMBERS")
print("=" * 70)

# From reference number: H1D-D17-D29-D38-D3N_
# These cells contain hex-encoded URLs

# D17 hex: 68747470733A2F2F64726976652E676F6F676C652E636F6D2F66696C652F642F314F6561354B
d17_hex = "68747470733A2F2F64726976652E676F6F676C652E636F6D2F66696C652F642F314F6561354B"
d17_decoded = bytes.fromhex(d17_hex).decode('utf-8')
print(f"\nD17 - 'Check':")
print(f"  URL: {d17_decoded}")

# D29 hex: 5162694175553963736B7147
d29_hex = "5162694175553963736B7147"
d29_decoded = bytes.fromhex(d29_hex).decode('utf-8')
print(f"\nD29 - 'Camera':")
print(f"  Decoded: {d29_decoded}")

# D38 hex: 6F75373336584E4B5A644474656B342F766965773F7573703D73686172696E67
d38_hex = "6F75373336584E4B5A644474656B342F766965773F7573703D73686172696E67"
d38_decoded = bytes.fromhex(d38_hex).decode('utf-8')
print(f"\nD38 - 'Recovery':")
print(f"  URL part: {d38_decoded}")

print("\n" + "=" * 70)
print("COMBINING URLS")
print("=" * 70)

# D17 gives: https://drive.google.com/file/d/1Oea5K
# D38 gives: ou736XNKZdDtek4/view?usp=sharing

# Combine them!
complete_url = d17_decoded + d38_decoded
print(f"\n✓✓✓ COMPLETE GOOGLE DRIVE URL:")
print(f"{complete_url}")

# D29 might be something else
print(f"\nD29 - 'Camera' decoded: {d29_decoded}")
print("  This might be:")
print("  - Part of another URL")
print("  - Base64 encoded")
print("  - A code/password")

# Try base64 decoding D29
import base64
try:
    d29_b64 = base64.b64decode(d29_decoded + '==').decode('utf-8', errors='ignore')
    print(f"  Base64 decoded: {d29_b64}")
except:
    pass

# Also check if D29 could be part of the URL
print(f"\nPossible D29 uses:")
print(f"  1. Separate code/password")
print(f"  2. Part of filename or link")
print(f"  3. Reference to something else")

print("\n" + "=" * 70)
print("FINAL LINKS EXTRACTED")
print("=" * 70)

print("\n✓✓✓ COMPLETE GOOGLE DRIVE LINK:")
print(f"   {complete_url}")
print("\n→ Open this link to access the file!")
print("\n" + "=" * 70)

# Save the complete URL
with open("GOOGLE_DRIVE_LINK_FROM_SHEET.txt", "w") as f:
    f.write(complete_url + "\n")

print("\n✓ Saved complete URL to: GOOGLE_DRIVE_LINK_FROM_SHEET.txt")




