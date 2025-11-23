#!/usr/bin/env python3
"""
Extract embedded files from DECODED.txt
Found: BMP at position 29093, MZ at position 177584
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

def extract_bmp(data):
    """Extract BMP file"""
    # BMP signature at position 29093
    bmp_start = 29093
    
    # BMP file structure: BMP header (14 bytes) + DIB header
    # Read header to get file size
    if bmp_start + 14 <= len(data):
        # BMP header: signature (2) + file_size (4) + reserved (4) + data_offset (4)
        header = data[bmp_start:bmp_start+14]
        
        if header[:2] == b'BM':
            # Get file size from header (offset 2-6, little-endian)
            file_size = int.from_bytes(header[2:6], byteorder='little')
            
            print(f"BMP found at position {bmp_start}")
            print(f"  Header indicates size: {file_size} bytes")
            
            # Extract the BMP (try the indicated size, or search for next signature)
            # For safety, extract up to next file or end of data
            next_file_pos = 177584
            extracted_size = min(file_size, next_file_pos - bmp_start)
            
            if extracted_size > 0:
                bmp_data = data[bmp_start:bmp_start+extracted_size]
                return bmp_data, 'bmp'
    
    return None, None

def extract_mz_executable(data):
    """Extract MZ executable"""
    mz_start = 177584
    
    if mz_start + 2 <= len(data):
        if data[mz_start:mz_start+2] == b'MZ':
            # MZ header: signature (2) + lots of fields
            # For now, extract reasonable chunk (PE executables can be large)
            # Extract up to 1MB or end of data
            max_size = min(1024 * 1024, len(data) - mz_start)
            
            print(f"MZ executable found at position {mz_start}")
            print(f"  Extracting up to {max_size} bytes")
            
            mz_data = data[mz_start:mz_start+max_size]
            return mz_data, 'exe'
    
    return None, None

def search_for_all_embedded_files(data):
    """Search for all possible embedded files"""
    signatures = {
        b'\x89PNG\r\n\x1a\n': ('PNG', 'png'),
        b'\xFF\xD8\xFF': ('JPEG', 'jpg'),
        b'GIF87a': ('GIF87a', 'gif'),
        b'GIF89a': ('GIF89a', 'gif'),
        b'BM': ('BMP', 'bmp'),
        b'%PDF': ('PDF', 'pdf'),
        b'PK\x03\x04': ('ZIP', 'zip'),
        b'RIFF': ('RIFF (WAV/AVI)', 'wav'),
        b'\x1F\x8B': ('GZIP', 'gz'),
        b'MZ': ('MZ executable', 'exe'),
        b'PK\x05\x06': ('ZIP (end)', 'zip'),
    }
    
    found_files = []
    
    for sig, (desc, ext) in signatures.items():
        start = 0
        while True:
            pos = data.find(sig, start)
            if pos == -1:
                break
            
            # Extract file
            if ext == 'png':
                # PNG has IEND chunk at end
                iend_pos = data.find(b'IEND\xaeB`\x82', pos)
                if iend_pos != -1:
                    file_data = data[pos:iend_pos+8]
                    found_files.append((pos, desc, ext, file_data))
                    start = iend_pos + 8
                else:
                    found_files.append((pos, desc, ext, data[pos:pos+100000]))  # Fallback
                    start = pos + 1
            elif ext == 'jpg':
                # JPEG ends with FF D9
                end_pos = data.find(b'\xFF\xD9', pos + 3)
                if end_pos != -1:
                    file_data = data[pos:end_pos+2]
                    found_files.append((pos, desc, ext, file_data))
                    start = end_pos + 2
                else:
                    found_files.append((pos, desc, ext, data[pos:pos+100000]))  # Fallback
                    start = pos + 1
            elif ext == 'bmp':
                # Try to read BMP size from header
                if pos + 14 <= len(data):
                    try:
                        file_size = int.from_bytes(data[pos+2:pos+6], byteorder='little')
                        if file_size > 0 and file_size < 50 * 1024 * 1024:  # Max 50MB
                            file_data = data[pos:pos+file_size]
                            found_files.append((pos, desc, ext, file_data))
                            start = pos + file_size
                        else:
                            # Invalid size, skip this occurrence
                            start = pos + 1
                    except:
                        found_files.append((pos, desc, ext, data[pos:pos+100000]))  # Fallback
                        start = pos + 1
                else:
                    start = pos + 1
            elif ext == 'zip':
                # ZIP files are complex, extract reasonable chunk
                file_data = data[pos:pos+5000000]  # 5MB max
                found_files.append((pos, desc, ext, file_data))
                start = pos + 1
            elif ext == 'exe':
                # Executable, extract reasonable chunk
                file_data = data[pos:pos+1000000]  # 1MB max
                found_files.append((pos, desc, ext, file_data))
                start = pos + 1
            else:
                # Generic extraction
                file_data = data[pos:pos+100000]  # 100KB default
                found_files.append((pos, desc, ext, file_data))
                start = pos + 1
    
    return found_files

def main():
    print("=" * 80)
    print("EXTRACTING EMBEDDED FILES FROM DECODED.TXT")
    print("=" * 80)
    
    # Read the decoded file
    with open('DECODED.txt', 'rb') as f:
        data = f.read()
    
    print(f"\nFile size: {len(data)} bytes")
    
    print("\n" + "=" * 80)
    print("SEARCHING FOR ALL EMBEDDED FILES")
    print("=" * 80)
    
    embedded_files = search_for_all_embedded_files(data)
    
    if embedded_files:
        print(f"\nFound {len(embedded_files)} embedded files:")
        
        # Create output directory
        import os
        output_dir = "DOWNLOADED_FILES/EMBEDDED_FROM_DECODED"
        os.makedirs(output_dir, exist_ok=True)
        
        for i, (pos, desc, ext, file_data) in enumerate(embedded_files, 1):
            filename = f"{output_dir}/embedded_file_{i}_{pos}_{desc}.{ext}"
            print(f"\n{i}. {desc} at position {pos}")
            print(f"   Size: {len(file_data)} bytes")
            print(f"   Saving to: {filename}")
            
            with open(filename, 'wb') as f:
                f.write(file_data)
        
        print(f"\n✓ Saved {len(embedded_files)} embedded files to {output_dir}/")
    else:
        print("\nNo embedded files found")
    
    # Also check the specific positions we found earlier
    print("\n" + "=" * 80)
    print("CHECKING SPECIFIC KNOWN POSITIONS")
    print("=" * 80)
    
    # BMP at 29093
    if 29093 < len(data) and data[29093:29095] == b'BM':
        print("\n✓ BMP found at position 29093")
        bmp_data, _ = extract_bmp(data)
        if bmp_data:
            with open(f"{output_dir}/bmp_at_29093.bmp", 'wb') as f:
                f.write(bmp_data)
            print(f"  ✓ Saved {len(bmp_data)} bytes to bmp_at_29093.bmp")
    
    # MZ at 177584
    if 177584 < len(data) and data[177584:177586] == b'MZ':
        print("\n✓ MZ executable found at position 177584")
        mz_data, _ = extract_mz_executable(data)
        if mz_data:
            with open(f"{output_dir}/mz_at_177584.exe", 'wb') as f:
                f.write(mz_data)
            print(f"  ✓ Saved {len(mz_data)} bytes to mz_at_177584.exe")
    
    print("\n" + "=" * 80)
    print("EXTRACTION COMPLETE")
    print("=" * 80)

if __name__ == "__main__":
    main()


