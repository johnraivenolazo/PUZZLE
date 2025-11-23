#!/usr/bin/env python3
"""
Extract QR code using pyzbar with proper error handling
Also includes perspective correction
"""

import sys
import os
from pathlib import Path

# Fix PATH for pyzbar
import pyzbar as pyzbar_module
pyzbar_path = Path(pyzbar_module.__file__).parent
if str(pyzbar_path) not in os.environ.get('PATH', ''):
    os.environ['PATH'] = str(pyzbar_path) + os.pathsep + os.environ.get('PATH', '')

# Also add to Windows DLL search path
if sys.platform == 'win32':
    os.add_dll_directory(str(pyzbar_path))

print("=" * 70)
print("QR CODE EXTRACTION WITH PYZBAR")
print("=" * 70)

# Try importing pyzbar
try:
    from pyzbar import pyzbar
    print("✓ Pyzbar imported successfully!")
except Exception as e:
    print(f"✗ Failed to import pyzbar: {e}")
    print("\n⚠ Pyzbar has dependency issues. Using OpenCV instead...")
    pyzbar = None

from PIL import Image
import numpy as np
import cv2

img_path = "u8x31u98x11xx12.png"

# Load image
img = Image.open(img_path)
print(f"\nImage size: {img.size}")
print(f"Image mode: {img.mode}")

# Convert to RGB
if img.mode == 'RGBA':
    background = Image.new('RGB', img.size, (0, 0, 0))
    background.paste(img, mask=img.split()[3])
    img_rgb = background
else:
    img_rgb = img

# Convert to OpenCV format
img_cv = cv2.cvtColor(np.array(img_rgb), cv2.COLOR_RGB2BGR)
width, height = img.size

print("\n" + "=" * 70)
print("STEP 1: TRY PYZBAR DETECTION")
print("=" * 70)

if pyzbar:
    try:
        # Try full image
        decoded = pyzbar.decode(img_rgb)
        if decoded:
            print(f"✓✓✓ Found {len(decoded)} QR code(s)!")
            for obj in decoded:
                data = obj.data.decode('utf-8')
                print(f"\nQR Code Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"✓✓✓ LINK FOUND: {data}")
        else:
            print("No QR code found in full image")
            
            # Try left side
            left_region = img_rgb.crop((0, 0, width // 2, height))
            decoded = pyzbar.decode(left_region)
            if decoded:
                print(f"✓✓✓ Found QR code in left region!")
                for obj in decoded:
                    data = obj.data.decode('utf-8')
                    print(f"QR Code Data: {data}")
                    if data.startswith('http://') or data.startswith('https://'):
                        print(f"✓✓✓ LINK FOUND: {data}")
    except Exception as e:
        print(f"Pyzbar detection failed: {e}")

print("\n" + "=" * 70)
print("STEP 2: OPENCV QR DETECTION WITH PREPROCESSING")
print("=" * 70)

# Use OpenCV QRCodeDetector with better preprocessing
detector = cv2.QRCodeDetector()

# Extract left side (where QR code is)
left_region_pil = img_rgb.crop((0, 0, width // 2, height))
left_array = np.array(left_region_pil)
left_cv = cv2.cvtColor(left_array, cv2.COLOR_RGB2BGR)
left_gray = cv2.cvtColor(left_cv, cv2.COLOR_BGR2GRAY)

# Save left region
left_img = Image.fromarray(left_array)
left_img.save("qr_left_region.png")
print("Saved left region to: qr_left_region.png")

# Try different preprocessing methods
preprocessing_methods = [
    ("Original", left_gray),
    ("Threshold", cv2.threshold(left_gray, 127, 255, cv2.THRESH_BINARY)[1]),
    ("Adaptive Threshold", cv2.adaptiveThreshold(left_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)),
    ("Inverted", cv2.bitwise_not(left_gray)),
    ("Inverted Threshold", cv2.bitwise_not(cv2.threshold(left_gray, 127, 255, cv2.THRESH_BINARY)[1])),
]

found_qr = False
for name, processed in preprocessing_methods:
    # Convert to BGR if grayscale
    if len(processed.shape) == 2:
        processed_bgr = cv2.cvtColor(processed, cv2.COLOR_GRAY2BGR)
    else:
        processed_bgr = processed
    
    retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(processed_bgr)
    
    if retval:
        print(f"\n✓✓✓ Found QR code with {name} preprocessing!")
        for data in decoded_info:
            if data:
                print(f"QR Code Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"✓✓✓ LINK FOUND: {data}")
                    found_qr = True
        
        # Save straightened QR code
        if straight_qrcode is not None and straight_qrcode.size > 0:
            straight_img = Image.fromarray(straight_qrcode)
            straight_img.save(f"qr_straightened_{name.lower().replace(' ', '_')}.png")
            print(f"Saved straightened QR code: qr_straightened_{name.lower().replace(' ', '_')}.png")
    
    # Save processed image for inspection
    processed_img = Image.fromarray(processed)
    processed_img.save(f"qr_preprocessed_{name.lower().replace(' ', '_')}.png")

if not found_qr:
    print("\n⚠ QR code not detected with standard methods")
    print("May need perspective correction or manual extraction")

print("\n" + "=" * 70)
print("STEP 3: PERSPECTIVE CORRECTION")
print("=" * 70)

# Try to find QR code corners manually for perspective correction
print("\nAttempting manual perspective correction...")

# Find contours that might be QR code
thresh = cv2.adaptiveThreshold(left_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

# Look for large rectangular contours (QR code boundary)
large_rects = []
for cnt in contours:
    peri = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.02 * peri, True)
    
    if len(approx) == 4:
        area = cv2.contourArea(cnt)
        if area > 10000:  # Large enough
            large_rects.append((approx, area))

large_rects.sort(key=lambda x: x[1], reverse=True)

if large_rects:
    print(f"Found {len(large_rects)} potential QR code boundaries")
    
    # Use the largest rectangle
    qr_boundary, area = large_rects[0]
    print(f"Using boundary with area: {area}")
    
    # Get corner points
    pts = qr_boundary.reshape(-1, 2)
    print(f"Corner points: {pts}")
    
    # Sort corners
    sum_pts = pts.sum(axis=1)
    top_left = pts[sum_pts.argmin()]
    bottom_right = pts[sum_pts.argmax()]
    
    diff_pts = np.diff(pts, axis=1).flatten()
    top_right = pts[diff_pts.argmin()]
    bottom_left = pts[diff_pts.argmax()]
    
    # Define source and destination points
    src_pts = np.float32([top_left, top_right, bottom_left, bottom_right])
    
    # Calculate destination size
    width_avg = int(np.mean([np.linalg.norm(top_right - top_left), 
                             np.linalg.norm(bottom_right - bottom_left)]))
    height_avg = int(np.mean([np.linalg.norm(bottom_left - top_left), 
                              np.linalg.norm(bottom_right - top_right)]))
    
    dst_pts = np.float32([[0, 0], [width_avg, 0], [0, height_avg], [width_avg, height_avg]])
    
    # Get perspective transform
    M = cv2.getPerspectiveTransform(src_pts, dst_pts)
    
    # Apply transformation
    corrected = cv2.warpPerspective(left_cv, M, (width_avg, height_avg))
    
    # Save corrected image
    corrected_img = Image.fromarray(cv2.cvtColor(corrected, cv2.COLOR_BGR2RGB))
    corrected_img.save("qr_corrected_perspective.png")
    print("✓ Saved perspective-corrected QR code: qr_corrected_perspective.png")
    
    # Try detecting in corrected image
    corrected_gray = cv2.cvtColor(corrected, cv2.COLOR_BGR2GRAY)
    retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(corrected)
    
    if retval:
        print(f"✓✓✓ QR CODE DETECTED AFTER PERSPECTIVE CORRECTION!")
        for data in decoded_info:
            if data:
                print(f"QR Code Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"✓✓✓ LINK FOUND: {data}")
    else:
        print("⚠ Still not detected after correction. Try scanning qr_corrected_perspective.png manually")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

print("\nFiles created:")
print("  - qr_left_region.png")
print("  - qr_corrected_perspective.png")
print("  - qr_preprocessed_*.png (various preprocessing attempts)")
print("  - qr_straightened_*.png (if detected)")

print("\n→ Check these files to find the QR code and extract the link")

print("\n" + "=" * 70)




