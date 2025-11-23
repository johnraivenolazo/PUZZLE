#!/usr/bin/env python3
"""
Extract and correct QR code perspective, then decode it
"""

try:
    from PIL import Image
    import numpy as np
    import cv2
    import qrcode
    from pyzbar import pyzbar
    import re
except ImportError:
    print("Missing libraries. Installing...")
    import subprocess
    subprocess.check_call(["pip", "install", "opencv-python", "pyzbar", "qrcode"])
    from PIL import Image
    import numpy as np
    import cv2
    from pyzbar import pyzbar

img_path = "u8x31u98x11xx12.png"

print("=" * 70)
print("QR CODE EXTRACTION AND PERSPECTIVE CORRECTION")
print("=" * 70)

# Load image
img = Image.open(img_path)
img_array = np.array(img)

print(f"\nImage size: {img.size}")
print(f"Image mode: {img.mode}")

# Convert to RGB if needed
if img.mode == 'RGBA':
    background = Image.new('RGB', img.size, (0, 0, 0))
    background.paste(img, mask=img.split()[3])
    img_rgb = background
else:
    img_rgb = img

# Convert PIL to OpenCV format
img_cv = cv2.cvtColor(np.array(img_rgb), cv2.COLOR_RGB2BGR)

# Convert to grayscale
gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

print("\n" + "=" * 70)
print("STEP 1: LOCATING QR CODE")
print("=" * 70)

# Method 1: Try direct QR code detection
print("\n1. Direct QR code detection...")
try:
    # Use pyzbar to detect QR codes
    decoded = pyzbar.decode(img_cv)
    if decoded:
        print(f"   ✓ Found {len(decoded)} QR code(s)!")
        for i, obj in enumerate(decoded):
            data = obj.data.decode('utf-8')
            print(f"\n   QR Code {i+1}:")
            print(f"   Data: {data}")
            print(f"   Type: {obj.type}")
            
            # Check if it's a URL
            if data.startswith('http://') or data.startswith('https://'):
                print(f"   ✓✓✓ LINK FOUND: {data}")
    else:
        print("   ✗ No QR code detected directly")
except Exception as e:
    print(f"   ✗ Detection failed: {e}")

# Method 2: Enhance contrast and try again
print("\n2. Enhancing contrast and trying again...")
# Apply adaptive thresholding
thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                cv2.THRESH_BINARY, 11, 2)

# Invert if needed (QR codes are usually dark on light)
inverted = cv2.bitwise_not(thresh)

try:
    decoded = pyzbar.decode(inverted)
    if decoded:
        print(f"   ✓ Found {len(decoded)} QR code(s) after enhancement!")
        for i, obj in enumerate(decoded):
            data = obj.data.decode('utf-8')
            print(f"\n   QR Code {i+1}:")
            print(f"   Data: {data}")
            if data.startswith('http://') or data.startswith('https://'):
                print(f"   ✓✓✓ LINK FOUND: {data}")
except Exception as e:
    print(f"   ✗ Still not detected: {e}")

# Method 3: Find QR code position markers manually (3 squares)
print("\n3. Searching for QR code position markers...")

# QR codes have 3 position markers (finder patterns) - large squares in corners
# They appear as nested squares: outer black, inner white, inner black

# Use contour detection to find squares
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

print(f"   Found {len(contours)} contours")

# Filter for square-like contours (position markers)
squares = []
for i, cnt in enumerate(contours):
    peri = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.04 * peri, True)
    
    # Look for squares (4 vertices)
    if len(approx) == 4:
        area = cv2.contourArea(cnt)
        # Position markers are relatively large
        if area > 1000:  # Adjust threshold as needed
            squares.append((cnt, area, approx))

# Sort by area
squares.sort(key=lambda x: x[1], reverse=True)

print(f"   Found {len(squares)} potential square markers")

if len(squares) >= 3:
    print("   ✓ Found potential QR code position markers!")
    
    # Get the 3 largest squares (position markers)
    markers = squares[:3]
    
    # Extract corners
    corners = []
    for cnt, area, approx in markers:
        # Get bounding box
        x, y, w, h = cv2.boundingRect(approx)
        corners.append((x, y, w, h))
        print(f"   Marker at: ({x}, {y}), size: {w}x{h}")

# Method 4: Crop left side of image (user mentioned QR code is on the left)
print("\n4. Extracting left side of image (QR code location)...")

width, height = img.size
left_region = img_rgb.crop((0, 0, width // 2, height))  # Left half

# Convert to OpenCV
left_array = np.array(left_region)
left_cv = cv2.cvtColor(left_array, cv2.COLOR_RGB2BGR)
left_gray = cv2.cvtColor(left_cv, cv2.COLOR_BGR2GRAY)

# Save for inspection
left_image = Image.fromarray(left_cv)
left_image.save("qr_left_region.png")
print("   Saved left region to: qr_left_region.png")

# Try detecting QR code in left region
try:
    decoded = pyzbar.decode(left_cv)
    if decoded:
        print(f"   ✓ Found QR code in left region!")
        for i, obj in enumerate(decoded):
            data = obj.data.decode('utf-8')
            print(f"   Data: {data}")
            if data.startswith('http://') or data.startswith('https://'):
                print(f"   ✓✓✓ LINK FOUND: {data}")
except Exception as e:
    print(f"   ✗ Not detected in left region: {e}")

# Method 5: Apply perspective correction
print("\n5. Applying perspective correction...")

# Enhance the left region
left_thresh = cv2.adaptiveThreshold(left_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                    cv2.THRESH_BINARY, 11, 2)

# Find contours in left region
left_contours, left_hierarchy = cv2.findContours(left_thresh, cv2.RETR_TREE, 
                                                 cv2.CHAIN_APPROX_SIMPLE)

# Look for nested squares (position markers)
finder_patterns = []
for i, cnt in enumerate(left_contours):
    peri = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.02 * peri, True)
    
    if len(approx) == 4:
        area = cv2.contourArea(cnt)
        # Check if it has nested contours (characteristic of QR position markers)
        if area > 500:
            # Check hierarchy for nested contours
            if left_hierarchy[0][i][2] != -1:  # Has child
                finder_patterns.append((approx, area))

finder_patterns.sort(key=lambda x: x[1], reverse=True)

print(f"   Found {len(finder_patterns)} potential finder patterns")

if len(finder_patterns) >= 3:
    print("   ✓ Found 3 finder patterns - attempting perspective correction...")
    
    # Get corners from finder patterns
    # QR codes typically have markers at: top-left, top-right, bottom-left
    # We need to identify which is which and correct perspective
    
    # Extract corner points
    marker_corners = []
    for approx, area in finder_patterns[:3]:
        # Get center of marker
        M = cv2.moments(approx)
        if M["m00"] != 0:
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
            marker_corners.append((cx, cy, approx))
    
    if len(marker_corners) == 3:
        # Sort by position (rough estimate)
        marker_corners.sort(key=lambda x: (x[1], x[0]))  # Sort by y then x
        
        print("   Attempting perspective transformation...")
        
        # For now, try to detect and decode with corrected image
        # Save enhanced left region for manual inspection
        left_enhanced = cv2.bitwise_not(left_thresh)
        enhanced_img = Image.fromarray(left_enhanced)
        enhanced_img.save("qr_left_enhanced.png")
        print("   Saved enhanced left region to: qr_left_enhanced.png")
        
        # Try decoding enhanced image
        try:
            decoded = pyzbar.decode(left_enhanced)
            if decoded:
                print(f"   ✓✓✓ FOUND QR CODE AFTER ENHANCEMENT!")
                for i, obj in enumerate(decoded):
                    data = obj.data.decode('utf-8')
                    print(f"\n   QR Code Data: {data}")
                    if data.startswith('http://') or data.startswith('https://'):
                        print(f"\n   ✓✓✓ LINK: {data}")
        except Exception as e:
            print(f"   Enhancement didn't work: {e}")

print("\n" + "=" * 70)
print("STEP 2: MANUAL PERSPECTIVE CORRECTION")
print("=" * 70)

# Method 6: Manual corner detection and perspective transformation
print("\n6. Manual perspective correction...")

# Use Canny edge detection to find edges
edges = cv2.Canny(left_gray, 50, 150)
edges_img = Image.fromarray(edges)
edges_img.save("qr_edges.png")
print("   Saved edge detection to: qr_edges.png")

# Find contours in edge image
edge_contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Find large rectangular contours (QR code boundary)
large_rects = []
for cnt in edge_contours:
    peri = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.02 * peri, True)
    
    if len(approx) == 4:
        area = cv2.contourArea(cnt)
        if area > 10000:  # Large enough to be QR code boundary
            large_rects.append((approx, area))

large_rects.sort(key=lambda x: x[1], reverse=True)

if large_rects:
    print(f"   Found {len(large_rects)} potential QR code boundaries")
    
    # Use the largest rectangle
    qr_boundary, area = large_rects[0]
    
    print(f"   QR boundary area: {area}")
    print(f"   Corners: {qr_boundary.reshape(-1, 2)}")
    
    # Get corner points
    pts = qr_boundary.reshape(-1, 2)
    
    # Sort corners: top-left, top-right, bottom-left, bottom-right
    # Sort by sum (top-left has smallest sum, bottom-right has largest)
    sum_pts = pts.sum(axis=1)
    top_left = pts[sum_pts.argmin()]
    bottom_right = pts[sum_pts.argmax()]
    
    # Sort by difference (top-right has smallest diff, bottom-left has largest)
    diff_pts = np.diff(pts, axis=1).flatten()
    top_right = pts[diff_pts.argmin()]
    bottom_left = pts[diff_pts.argmax()]
    
    # Define source points (tilted corners)
    src_pts = np.float32([top_left, top_right, bottom_left, bottom_right])
    
    # Calculate QR code size (use average of opposite sides)
    width_avg = int(np.mean([
        np.linalg.norm(top_right - top_left),
        np.linalg.norm(bottom_right - bottom_left)
    ]))
    height_avg = int(np.mean([
        np.linalg.norm(bottom_left - top_left),
        np.linalg.norm(bottom_right - top_right)
    ]))
    
    # Define destination points (corrected rectangle)
    dst_pts = np.float32([
        [0, 0],
        [width_avg, 0],
        [0, height_avg],
        [width_avg, height_avg]
    ])
    
    # Get perspective transform matrix
    M = cv2.getPerspectiveTransform(src_pts, dst_pts)
    
    # Apply perspective transformation
    corrected = cv2.warpPerspective(left_cv, M, (width_avg, height_avg))
    
    # Save corrected QR code
    corrected_img = Image.fromarray(cv2.cvtColor(corrected, cv2.COLOR_BGR2RGB))
    corrected_img.save("qr_corrected_perspective.png")
    print("   ✓ Saved perspective-corrected QR code to: qr_corrected_perspective.png")
    
    # Try decoding corrected image
    corrected_gray = cv2.cvtColor(corrected, cv2.COLOR_BGR2GRAY)
    try:
        decoded = pyzbar.decode(corrected)
        if decoded:
            print(f"\n   ✓✓✓ QR CODE DECODED AFTER PERSPECTIVE CORRECTION!")
            for i, obj in enumerate(decoded):
                data = obj.data.decode('utf-8')
                print(f"\n   QR Code Data: {data}")
                if data.startswith('http://') or data.startswith('https://'):
                    print(f"\n   ✓✓✓ LINK: {data}")
        else:
            print("   Still not decoded, trying with threshold...")
            # Try with threshold
            _, thresh_corrected = cv2.threshold(corrected_gray, 127, 255, cv2.THRESH_BINARY)
            try:
                decoded = pyzbar.decode(thresh_corrected)
                if decoded:
                    print(f"   ✓✓✓ DECODED WITH THRESHOLD!")
                    for obj in decoded:
                        data = obj.data.decode('utf-8')
                        print(f"   Data: {data}")
                        if data.startswith('http://') or data.startswith('https://'):
                            print(f"   ✓✓✓ LINK: {data}")
            except:
                pass
    except Exception as e:
        print(f"   Decoding failed: {e}")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

print("\nFiles created for inspection:")
print("  - qr_left_region.png (left half of image)")
print("  - qr_left_enhanced.png (enhanced left region)")
print("  - qr_edges.png (edge detection)")
print("  - qr_corrected_perspective.png (perspective-corrected QR code)")

print("\n→ Please check these files and manually scan if needed")

print("\n" + "=" * 70)




