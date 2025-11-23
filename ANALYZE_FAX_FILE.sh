#!/bin/bash
# Analyze the extracted FAX file

FAX_FILE="/tmp/FAX_file.tiff"

echo "=== ANALYZING FAX FILE ==="
echo ""

# Check if file exists
if [ ! -f "$FAX_FILE" ]; then
    echo "FAX file not found. Trying to extract again..."
    cd /mnt/c/Users/aven/Downloads/PUZZLE
    zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b5,rgba,lsb,xy" -o "$FAX_FILE" 2>&1
fi

echo "1. File info:"
file "$FAX_FILE" 2>/dev/null || echo "File not found or error"
ls -lh "$FAX_FILE" 2>/dev/null
echo ""

echo "2. First 50 bytes (hex):"
xxd -l 50 "$FAX_FILE" 2>/dev/null | head -5
echo ""

echo "3. Check for file signatures:"
xxd -l 10 "$FAX_FILE" 2>/dev/null
echo ""

echo "4. Try to convert to PNG (if it's a valid TIFF/FAX):"
if command -v convert &> /dev/null; then
    convert "$FAX_FILE" /tmp/FAX_file.png 2>&1
    if [ -f "/tmp/FAX_file.png" ]; then
        echo "✓ Converted to PNG: /tmp/FAX_file.png"
        file /tmp/FAX_file.png
        ls -lh /tmp/FAX_file.png
        echo "Try viewing: gimp /tmp/FAX_file.png or feh /tmp/FAX_file.png"
    else
        echo "✗ Conversion failed"
    fi
else
    echo "ImageMagick 'convert' not found. Install: sudo apt install imagemagick"
fi
echo ""

echo "5. Check file size vs expected:"
echo "If file is too small (<100 bytes), extraction might have failed"
echo "If file is large (>1KB), it might be valid image data"
echo ""

echo "6. Try alternate extraction method:"
cd /mnt/c/Users/aven/Downloads/PUZZLE
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b5,rgba,lsb,xy" > /tmp/FAX_alt.raw 2>&1
file /tmp/FAX_alt.raw
ls -lh /tmp/FAX_alt.raw
echo ""

echo "7. Check if it's actually text encoded:"
head -20 /tmp/FAX_file.tiff 2>/dev/null | cat -A
echo ""

