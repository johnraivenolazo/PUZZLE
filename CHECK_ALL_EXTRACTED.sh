#!/bin/bash
# Check all extracted files from zsteg

echo "=== CHECKING ALL EXTRACTED FILES ==="
echo ""

cd /mnt/c/Users/aven/Downloads/PUZZLE

# Extract all files again if needed
echo "Extracting all files..."
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b5,rgba,lsb,xy" -o /tmp/FAX.tiff 2>&1
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b5p,abgr,msb,xy" -o /tmp/packed.bin 2>&1
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b7p,abgr,msb,xy" -o /tmp/ADCP.bin 2>&1
zsteg DOWNLOADED_FILES/u8x31u98x11xx12.png -E "b1,bgr,lsb,xy" -o /tmp/color_swatch.aco 2>&1

echo ""
echo "=== FILE ANALYSIS ==="
for f in /tmp/FAX* /tmp/packed* /tmp/ADCP* /tmp/color_swatch*; do
    if [ -f "$f" ]; then
        echo ""
        echo "=== $(basename $f) ==="
        file "$f"
        ls -lh "$f"
        echo "First 20 bytes (hex):"
        xxd -l 20 "$f" 2>/dev/null | head -3
    fi
done

echo ""
echo "=== CHECK FOR READABLE TEXT ==="
for f in /tmp/FAX* /tmp/packed* /tmp/ADCP* /tmp/color_swatch*; do
    if [ -f "$f" ]; then
        echo ""
        echo "=== $(basename $f) - Readable strings ==="
        strings "$f" 2>/dev/null | grep -E "[a-zA-Z]{5,}" | head -10
    fi
done

echo ""
echo "=== SEARCH FOR PUZZLE CLUES ==="
for f in /tmp/FAX* /tmp/packed* /tmp/ADCP* /tmp/color_swatch*; do
    if [ -f "$f" ]; then
        echo "Searching in $(basename $f)..."
        strings "$f" 2>/dev/null | grep -iE "den|bear|hawk|fox|wolf|eagle|thedenisopen|password|submit|instruction|http|www|google" | head -5
    fi
done

