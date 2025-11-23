#!/usr/bin/env python3
"""
Extract QR code from the enhanced_full_red_focus_max.png image
"""

import sys
import os
from pathlib import Path

# Fix PATH for pyzbar if needed
try:
    import pyzbar as pyzbar_module
    pyzbar_path = Path(pyzbar_module.__file__).parent
    if str(pyzbar_path) not in os.environ.get('PATH', ''):
        os.environ['PATH'] = str(pyzbar_path) + os.pathsep + os.environ.get('PATH', '')
    if sys.platform == 'win32':
        os.add_dll_directory(str(pyzbar_path))
except:
    pass

from PIL import Image
import numpy as np
import cv2

print("=" * 70)
print("EXTRACTING QR CODE FROM ENHANCED IMAGE")
print("=" * 70)

img_path = "enhanced_full_red_focus_max.png"

# Load the enhanced image
print(f"\nLoading: {img_path}")
img = Image.open(img_path)
print(f"Image size: {img.size}")
print(f"Image mode: {img.mode}")

# Convert to RGB if needed
if img.mode != 'RGB':
    if img.mode == 'RGBA':
        background = Image.new('RGB', img.size, (255, 255, 255))  # White background
        background.paste(img, mask=img.split()[3])
        img_rgb = background
    else:
        img_rgb = img.convert('RGB')
else:
    img_rgb = img

# Convert to OpenCV format
img_array = np.array(img_rgb)
img_cv = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
img_gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

print("\n" + "=" * 70)
print("METHOD 1: OPENCV QRCodeDetector")
print("=" * 70)

detector = cv2.QRCodeDetector()

# Try full image
print("\n1. Trying full enhanced image...")
retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(img_cv)

if retval and decoded_info:
    print(f"✓✓✓ Found {len(decoded_info)} QR code(s)!")
    for i, data in enumerate(decoded_info):
        if data:
            print(f"\nQR Code {i+1}:")
            print(f"Data: {data}")
            if data.startswith('http://') or data.startswith('https://'):
                print(f"✓✓✓ LINK FOUND: {data}")
            
            # Save straightened QR code
            if straight_qrcode is not None and len(straight_qrcode) > i and straight_qrcode[i].size > 0:
                straight_img = Image.fromarray(straight_qrcode[i])
                straight_img.save(f"qr_decoded_{i+1}.png")
                print(f"Saved straightened QR code: qr_decoded_{i+1}.png")
else:
    print("No QR code detected in full image")

# Try with grayscale
print("\n2. Trying grayscale version...")
retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(img_gray)

if retval and decoded_info:
    print(f"✓✓✓ Found {len(decoded_info)} QR code(s) in grayscale!")
    for i, data in enumerate(decoded_info):
        if data:
            print(f"\nQR Code {i+1}:")
            print(f"Data: {data}")
            if data.startswith('http://') or data.startswith('https://'):
                print(f"✓✓✓ LINK FOUND: {data}")
else:
    print("No QR code detected in grayscale")

# Try different preprocessing
print("\n3. Trying with threshold preprocessing...")
thresh = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY)[1]
thresh_bgr = cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)

retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(thresh_bgr)

if retval and decoded_info:
    print(f"✓✓✓ Found {len(decoded_info)} QR code(s) with threshold!")
    for i, data in enumerate(decoded_info):
        if data:
            print(f"\nQR Code {i+1}:")
            print(f"Data: {data}")
            if data.startswith('http://') or data.startswith('https://'):
                print(f"✓✓✓ LINK FOUND: {data}")

# Try inverted
print("\n4. Trying inverted version...")
inverted = cv2.bitwise_not(img_gray)
inverted_bgr = cv2.cvtColor(inverted, cv2.COLOR_GRAY2BGR)

retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(inverted_bgr)

if retval and decoded_info:
    print(f"✓✓✓ Found {len(decoded_info)} QR code(s) in inverted!")
    for i, data in enumerate(decoded_info):
        if data:
            print(f"\nQR Code {i+1}:")
            print(f"Data: {data}")
            if data.startswith('http://') or data.startswith('https://'):
                print(f"✓✓✓ LINK FOUND: {data}")

print("\n" + "=" * 70)
print("METHOD 2: PYZBAR (IF AVAILABLE)")
print("=" * 70)

try:
    from pyzbar import pyzbar
    
    print("\n1. Trying pyzbar on full image...")
    decoded = pyzbar.decode(img_rgb)
    
    if decoded:
        print(f"✓✓✓ Found {len(decoded)} QR code(s) with pyzbar!")
        for i, obj in enumerate(decoded):
            data = obj.data.decode('utf-8')
            print(f"\nQR Code {i+1}:")
            print(f"Data: {data}")
            if data.startswith('http://') or data.startswith('https://'):
                print(f"✓✓✓ LINK FOUND: {data}")
    else:
        print("No QR code detected with pyzbar")
        
        # Try grayscale
        print("\n2. Trying pyzbar on grayscale...")
        decoded = pyzbar.decode(img_gray)
        if decoded:
            print(f"✓✓✓ Found {len(decoded)} QR code(s)!")
            for obj in decoded:
                data = obj.data.decode('utf-8')
                print(f"Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"✓✓✓ LINK FOUND: {data}")
        
        # Try inverted
        print("\n3. Trying pyzbar on inverted...")
        inverted_img = Image.fromarray(inverted)
        decoded = pyzbar.decode(inverted_img)
        if decoded:
            print(f"✓✓✓ Found {len(decoded)} QR code(s)!")
            for obj in decoded:
                data = obj.data.decode('utf-8')
                print(f"Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"✓✓✓ LINK FOUND: {data}")
                    
except ImportError:
    print("⚠ Pyzbar not available (DLL dependencies issue)")
except Exception as e:
    print(f"⚠ Pyzbar error: {e}")

print("\n" + "=" * 70)
print("METHOD 3: MANUAL QR CODE REGION EXTRACTION")
print("=" * 70)

# Try to extract just the QR code region
print("\nExtracting QR code region manually...")

# QR code is usually in the left-center area based on description
width, height = img.size
qr_region_left = img_rgb.crop((0, 0, width // 2, height))
qr_region_left_array = np.array(qr_region_left)
qr_region_left_cv = cv2.cvtColor(qr_region_left_array, cv2.COLOR_RGB2BGR)

print("Trying left region...")
retval, decoded_info, points, straight_qrcode = detector.detectAndDecodeMulti(qr_region_left_cv)

if retval and decoded_info:
    print(f"✓✓✓ Found QR code in left region!")
    for i, data in enumerate(decoded_info):
        if data:
            print(f"Data: {data}")
            if data.startswith('http://') or data.startswith('https://'):
                print(f"✓✓✓ LINK FOUND: {data}")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

print("\nIf QR code detected, the link will be shown above.")
print("If not, try scanning qr_decoded_*.png files manually or use a phone QR scanner.")

print("\n" + "=" * 70)




