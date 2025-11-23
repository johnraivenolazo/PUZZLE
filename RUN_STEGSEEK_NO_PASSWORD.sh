#!/bin/bash
# Run this in WSL to check images WITHOUT password

echo "=== STEGSEEK - CHECKING WITHOUT PASSWORD ==="
echo ""

# Critical images to check
IMAGES=(
    "DOWNLOADED_FILES/u8x31u98x11xx12.png"
    "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_15.png"
    "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_01.png"
    "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_02.png"
    "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_03.png"
    "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_04.png"
    "DOWNLOADED_FILES/Forest Road Incident – DO NOT OPEN/camera_frame_05.png"
)

mkdir -p FINDINGS/STEGSEEK_NO_PASS

for img in "${IMAGES[@]}"; do
    if [ ! -f "$img" ]; then
        continue
    fi
    
    basename=$(basename "$img" .png)
    output="FINDINGS/STEGSEEK_NO_PASS/${basename}_nopass"
    
    echo "Checking: $basename"
    echo "  Running: stegseek \"$img\" '' \"$output\""
    
    # Try with empty password
    if stegseek "$img" '' "$output" 2>&1 | tee /tmp/stegseek_output.txt; then
        if [ -f "$output" ] && [ -s "$output" ]; then
            echo "  ✓ FOUND DATA! ($(stat -c%s "$output") bytes)"
            file "$output"
            echo "  First 100 bytes:"
            hexdump -C "$output" | head -5
            echo ""
        else
            echo "  ✗ No data"
        fi
    else
        echo "  ✗ No data or error"
    fi
    echo ""
done

echo "=== Summary ==="
echo "Check results in: FINDINGS/STEGSEEK_NO_PASS/"

