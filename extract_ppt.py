#!/usr/bin/env python3
from pptx import Presentation
import sys

def extract_text_from_ppt(ppt_path):
    """Extract all text from a PowerPoint presentation"""
    prs = Presentation(ppt_path)
    
    all_text = []
    
    for slide_num, slide in enumerate(prs.slides, 1):
        slide_text = [f"\n{'='*80}\nSLIDE {slide_num}\n{'='*80}\n"]
        
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text = shape.text.strip()
                if text:
                    slide_text.append(text)
        
        if len(slide_text) > 1:  # More than just the header
            all_text.extend(slide_text)
    
    return '\n\n'.join(all_text)

if __name__ == "__main__":
    ppt_path = "uploads/Chapter01-OS7e.ppt"
    
    try:
        content = extract_text_from_ppt(ppt_path)
        print(content)
        
        # Also save to a file
        with open("chapter01_content.txt", "w", encoding="utf-8") as f:
            f.write(content)
        
        print("\n\n" + "="*80)
        print("Content saved to chapter01_content.txt")
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
