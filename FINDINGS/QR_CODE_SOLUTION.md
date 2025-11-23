# QR Code Extraction Solution

## Status

**Pyzbar DLL Issue**: Pyzbar has dependency problems on Windows. The DLL files exist but cannot load due to missing dependencies (Visual C++ Redistributable or DLL dependencies).

**Files Created**:
- `qr_left_region.png` - Left half of image where QR code is located
- `qr_corrected_perspective.png` - Perspective-corrected QR code
- `qr_preprocessed_*.png` - Various preprocessing attempts

## To Fix Pyzbar Properly

The issue is that `libzbar-64.dll` exists but cannot load because it's missing dependencies.

### Solution 1: Install Visual C++ Redistributable (Recommended)

1. Download Visual C++ Redistributable from Microsoft:
   - https://aka.ms/vs/17/release/vc_redist.x64.exe
   
2. Install it (this provides the missing DLL dependencies)

3. Test pyzbar:
   ```bash
   python -c "from pyzbar import pyzbar; print('✓ Working!')"
   ```

### Solution 2: Download Complete ZBar for Windows

1. Download zbar for Windows from SourceForge:
   - https://sourceforge.net/projects/zbar/files/zbar/0.23/zbar-0.23-setup.exe

2. Install or extract DLLs from the installer

3. Copy DLLs to pyzbar directory:
   ```
   C:\Users\aven\AppData\Local\Programs\Python\Python311\Lib\site-packages\pyzbar\
   ```
   - libzbar-64.dll
   - libiconv.dll
   - Any other dependencies

### Solution 3: Use Conda (If Available)

```bash
conda install -c conda-forge zbar
```

## Current Files for QR Code Extraction

After fixing pyzbar, use the created files:

1. **qr_corrected_perspective.png** - This is the perspective-corrected QR code
   - Can be scanned with pyzbar after fixing dependencies
   - Can be scanned with a phone QR code scanner

2. **qr_left_region.png** - Left region of image (original location)

3. **qr_preprocessed_*.png** - Various preprocessing attempts

## Using the Corrected Image

Once pyzbar is working:

```python
from pyzbar import pyzbar
from PIL import Image

# Load the perspective-corrected image
img = Image.open("qr_corrected_perspective.png")

# Decode QR code
decoded = pyzbar.decode(img)
if decoded:
    for obj in decoded:
        data = obj.data.decode('utf-8')
        print(f"QR Code Data: {data}")
        if data.startswith('http://') or data.startswith('https://'):
            print(f"LINK FOUND: {data}")
```

## Alternative: Manual Scan

The `qr_corrected_perspective.png` file can be scanned manually with:
- Phone QR code scanner app
- Online QR code scanner
- Any QR code reader tool

## Summary

**Issue**: Pyzbar DLL dependencies missing (Visual C++ Redistributable needed)

**Solution**: Install Visual C++ Redistributable or download complete zbar for Windows

**Files Ready**: Perspective-corrected QR code image created and ready for scanning




