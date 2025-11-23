# 📦 Install ImageMagick in WSL

## Quick Install:

```bash
sudo apt update
sudo apt install imagemagick
```

## Or Install Specific Version:

```bash
sudo apt install imagemagick-6.q16
# or
sudo apt install graphicsmagick-imagemagick-compat
```

## After Installation:

```bash
# Convert FAX to PNG:
convert /tmp/FAX_file.tiff /tmp/FAX_view.png

# Check if it worked:
file /tmp/FAX_view.png
ls -lh /tmp/FAX_view.png

# Copy to Windows to view:
cp /tmp/FAX_view.png /mnt/c/Users/aven/Downloads/PUZZLE/FINDINGS/FAX_view.png
```

## Alternative: Use Python (PIL/Pillow)

If you don't want to install ImageMagick:

```bash
# Install Pillow:
pip3 install Pillow

# Then use Python script:
python3 -c "from PIL import Image; img = Image.open('/tmp/FAX_file.tiff'); img.save('/tmp/FAX_view.png'); print('Converted!')"
```

## Or Just View in Windows:

```bash
# Copy FAX file to Windows location:
cp /tmp/FAX_file.tiff /mnt/c/Users/aven/Downloads/PUZZLE/FINDINGS/FAX_file.tiff

# Then open FINDINGS/FAX_file.tiff in Windows:
# - Windows Photos app
# - Windows Fax and Scan
# - Paint
# - Any image viewer that supports TIFF
```

