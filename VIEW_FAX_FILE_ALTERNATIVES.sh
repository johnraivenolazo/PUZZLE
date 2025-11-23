#!/bin/bash
# Alternative methods to view/analyze the FAX file

echo "=== ALTERNATIVE METHODS TO VIEW FAX FILE ==="
echo ""

cd /mnt/c/Users/aven/Downloads/PUZZLE

# Method 1: Check file type first
echo "1. Check file type and size:"
file /tmp/FAX_file.tiff 2>/dev/null || echo "File not found"
ls -lh /tmp/FAX_file.tiff 2>/dev/null || echo "File not found"
echo ""

# Method 2: Check file signature (what type of file is it?)
echo "2. Check file signature (first 20 bytes):"
xxd -l 20 /tmp/FAX_file.tiff 2>/dev/null || echo "File not found"
echo ""

# Method 3: Try Python to read as image (if PIL/Pillow available)
echo "3. Try Python to convert (if PIL available):"
python3 << 'EOF'
try:
    from PIL import Image
    import sys
    try:
        img = Image.open('/tmp/FAX_file.tiff')
        print(f"✓ Opened as image! Size: {img.size}, Mode: {img.mode}")
        # Try to convert to PNG
        img.save('/tmp/FAX_view.png', 'PNG')
        print(f"✓ Converted to PNG: /tmp/FAX_view.png")
        print(f"  File size: {img.size[0]}x{img.size[1]} pixels")
    except Exception as e:
        print(f"✗ Error: {e}")
        sys.exit(1)
except ImportError:
    print("✗ PIL/Pillow not installed. Install with: pip3 install Pillow")
    sys.exit(1)
EOF
echo ""

# Method 4: Copy to Windows location for viewing
echo "4. Copy to Windows location for viewing:"
cp /tmp/FAX_file.tiff /mnt/c/Users/aven/Downloads/PUZZLE/FINDINGS/FAX_file.tiff 2>/dev/null && \
    echo "✓ Copied to: FINDINGS/FAX_file.tiff (open with Windows image viewer)" || \
    echo "✗ Copy failed or file not found"
echo ""

# Method 5: Check if it's actually a different file type
echo "5. Check if extraction worked - try different method:"
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b5,rgba,lsb,xy" > /tmp/FAX_alt.raw 2>&1
if [ -f "/tmp/FAX_alt.raw" ] && [ -s "/tmp/FAX_alt.raw" ]; then
    file /tmp/FAX_alt.raw
    ls -lh /tmp/FAX_alt.raw
    echo "First 20 bytes:"
    xxd -l 20 /tmp/FAX_alt.raw
else
    echo "✗ Alternative extraction failed"
fi
echo ""

# Method 6: Check packed data instead (might have readable text!)
echo "6. Check PACKED DATA instead (might have readable text!):"
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b5p,abgr,msb,xy" > /tmp/packed.raw 2>&1
if [ -f "/tmp/packed.raw" ] && [ -s "/tmp/packed.raw" ]; then
    file /tmp/packed.raw
    ls -lh /tmp/packed.raw
    echo "First 100 bytes (readable text):"
    strings /tmp/packed.raw | head -20
    echo ""
    echo "Searching for puzzle clues:"
    strings /tmp/packed.raw | grep -iE "den|bear|hawk|fox|wolf|eagle|thedenisopen|password|submit|instruction|http|www|google" | head -10
else
    echo "✗ Packed data extraction failed"
fi

