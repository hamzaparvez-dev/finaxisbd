#!/usr/bin/env python3
"""
Script to fix theme folder references and paths for WordPress deployment.
1. Replaces 'finaxisglobal' theme folder with 'finaxisbd' (but keeps 'finaxisglobal-framework')
2. Optionally converts absolute URLs to relative paths for local development
"""

import os
import re
from pathlib import Path

def is_text_file(file_path):
    """Check if file is likely a text file."""
    binary_extensions = {'.png', '.jpg', '.jpeg', '.gif', '.ico', '.svg', '.woff', '.woff2', 
                         '.ttf', '.eot', '.otf', '.pdf', '.zip', '.gz', '.tar', '.exe', 
                         '.dll', '.so', '.bin', '.pyc', '.class'}
    
    if file_path.suffix.lower() in binary_extensions:
        return False
    
    if '.git' in file_path.parts:
        return False
    
    return True

def fix_theme_paths(content):
    """Replace theme folder references from finaxisglobal to finaxisbd."""
    # Replace /themes/finaxisglobal/ with /themes/finaxisbd/
    # But NOT finaxisglobal-framework (parent theme)
    # Use word boundary to ensure we don't match finaxisglobal-framework
    
    # Pattern 1: /themes/finaxisglobal/ (with trailing slash)
    content = re.sub(r'/themes/finaxisglobal/', r'/themes/finaxisbd/', content)
    
    # Pattern 2: /themes/finaxisglobal followed by quote, space, or end of line
    # But NOT followed by -framework
    content = re.sub(r'/themes/finaxisglobal(?![^/]*-framework)', r'/themes/finaxisbd', content)
    
    # Also fix any incorrect finaxisbd-framework back to finaxisglobal-framework
    content = re.sub(r'/themes/finaxisbd-framework/', r'/themes/finaxisglobal-framework/', content)
    
    return content

def replace_in_file(file_path, fix_theme=True):
    """Fix theme paths in a single file."""
    if not is_text_file(file_path):
        return 0
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        if fix_theme:
            content = fix_theme_paths(content)
        
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return 1
        return 0
    except (UnicodeDecodeError, UnicodeError):
        return 0
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return 0

def main():
    workspace_root = Path(__file__).parent
    
    print("Fixing theme folder references...")
    print("Replacing '/themes/finaxisglobal' with '/themes/finaxisbd'")
    print("(Keeping 'finaxisglobal-framework' unchanged)\n")
    
    files_modified = 0
    
    for file_path in workspace_root.rglob('*'):
        if file_path.is_dir():
            continue
        
        if file_path.name in {'.git', 'node_modules', '__pycache__', '.DS_Store', 'fix_theme_paths.py', 'replace_domain.py'}:
            continue
        
        if '.git' in file_path.parts:
            continue
        
        if replace_in_file(file_path, fix_theme=True) > 0:
            files_modified += 1
            print(f"✓ Fixed: {file_path.name}")
    
    print(f"\n{'='*60}")
    print(f"Files modified: {files_modified}")
    print(f"{'='*60}")
    print("\nNote: For local development, you may need to:")
    print("1. Use a local WordPress installation")
    print("2. Or set up a local domain mapping")
    print("3. Or use relative paths (requires additional configuration)")

if __name__ == "__main__":
    main()

