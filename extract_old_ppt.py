#!/usr/bin/env python3
import olefile
import struct
import re

def extract_text_from_old_ppt(ppt_path):
    """Extract text from old .ppt format using olefile"""
    
    if not olefile.isOleFile(ppt_path):
        return "Not a valid OLE file"
    
    ole = olefile.OleFileIO(ppt_path)
    
    # Try to find text streams
    all_text = []
    
    # List all streams
    for entry in ole.listdir():
        stream_name = '/'.join(entry)
        
        # Look for PowerPoint Document stream
        if 'PowerPoint Document' in stream_name or 'Current User' in stream_name:
            try:
                data = ole.openstream(entry).read()
                
                # Extract printable ASCII and Unicode text
                # Look for sequences of printable characters
                text_chunks = re.findall(b'[\x20-\x7E]{4,}', data)
                
                for chunk in text_chunks:
                    try:
                        decoded = chunk.decode('ascii', errors='ignore').strip()
                        if len(decoded) > 3 and not decoded.startswith('<?'):
                            all_text.append(decoded)
                    except:
                        pass
                
                # Also try Unicode
                unicode_chunks = re.findall(b'(?:[\x20-\x7E]\x00){4,}', data)
                for chunk in unicode_chunks:
                    try:
                        decoded = chunk.decode('utf-16-le', errors='ignore').strip()
                        if len(decoded) > 3:
                            all_text.append(decoded)
                    except:
                        pass
                        
            except Exception as e:
                pass
    
    ole.close()
    
    # Remove duplicates while preserving order
    seen = set()
    unique_text = []
    for text in all_text:
        if text not in seen and len(text) > 5:
            seen.add(text)
            unique_text.append(text)
    
    return '\n'.join(unique_text)

if __name__ == "__main__":
    ppt_path = "uploads/Chapter01-OS7e.ppt"
    
    try:
        content = extract_text_from_old_ppt(ppt_path)
        
        # Save to file
        with open("chapter01_extracted.txt", "w", encoding="utf-8") as f:
            f.write(content)
        
        print(content)
        print(f"\n\nExtracted {len(content)} characters")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
