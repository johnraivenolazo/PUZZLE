#!/usr/bin/env python3
"""
Check image metadata and look for hidden information
"""
try:
    from PIL import Image
    import sys
    
    img_path = "u8x31u98x11xx12.png"
    
    print("=" * 60)
    print("IMAGE METADATA ANALYSIS")
    print("=" * 60)
    
    try:
        img = Image.open(img_path)
        print(f"\nImage format: {img.format}")
        print(f"Image mode: {img.mode}")
        print(f"Image size: {img.size}")
        
        # Get metadata
        if hasattr(img, '_getexif'):
            exif = img._getexif()
            if exif:
                print("\nEXIF data:")
                for tag, value in exif.items():
                    print(f"  {tag}: {value}")
        
        # Try to access info dict
        if hasattr(img, 'info'):
            print("\nImage info:")
            for key, value in img.info.items():
                if isinstance(value, (str, int, float)):
                    print(f"  {key}: {value}")
                else:
                    print(f"  {key}: <{type(value).__name__}>")
        
        # Check for text embedded in image
        print("\nChecking for text patterns in pixel data...")
        # This is a basic check - steganography would need more advanced tools
        
        img.close()
        
    except Exception as e:
        print(f"Error reading image: {e}")
        import traceback
        traceback.print_exc()
        
except ImportError:
    print("PIL/Pillow not available. Trying alternative methods...")
    import struct
    
    # Try to read PNG chunks
    with open("u8x31u98x11xx12.png", "rb") as f:
        header = f.read(8)
        print(f"PNG header: {header.hex()}")
        
        chunks = []
        while True:
            chunk_size = f.read(4)
            if len(chunk_size) < 4:
                break
            size = struct.unpack(">I", chunk_size)[0]
            chunk_type = f.read(4)
            if len(chunk_type) < 4:
                break
            chunk_type_str = chunk_type.decode('ascii', errors='ignore')
            chunk_data = f.read(size)
            crc = f.read(4)
            
            chunks.append((chunk_type_str, size, chunk_data))
            
            # Check for text chunks
            if chunk_type_str in ['tEXt', 'zTXt', 'iTXt']:
                try:
                    text = chunk_data.decode('latin-1', errors='ignore')
                    print(f"\nFound text chunk: {chunk_type_str}")
                    print(f"  Data: {text[:200]}")
                except:
                    pass
            
            if chunk_type_str == 'IEND':
                break
        
        print(f"\nTotal PNG chunks found: {len(chunks)}")
        text_chunks = [c for c in chunks if 'T' in c[0] and 't' in c[0]]
        if text_chunks:
            print("\nText chunks:")
            for chunk_type, size, data in text_chunks:
                print(f"  {chunk_type}: {size} bytes")
                try:
                    text = data.decode('utf-8', errors='ignore')[:100]
                    print(f"    {text}")
                except:
                    pass

print("\n" + "=" * 60)




