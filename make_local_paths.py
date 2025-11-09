#!/usr/bin/env python3
"""
Script to convert absolute WordPress URLs to relative paths for local development.
This allows the site to work when viewing files directly without a web server.
"""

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

def convert_to_relative_paths(content):
    """Convert absolute WordPress URLs to relative paths."""
    # Pattern to match https://finaxisbd.com/wp-content/...
    # Replace with relative path /wp-content/...
    content = re.sub(r'https://finaxisbd\.com/wp-content/', r'/wp-content/', content)
    content = re.sub(r'https://finaxisbd\.com/', r'/', content)
    
    # Also handle http://
    content = re.sub(r'http://finaxisbd\.com/wp-content/', r'/wp-content/', content)
    content = re.sub(r'http://finaxisbd\.com/', r'/', content)
    
    return content

def replace_in_file(file_path):
    """Convert absolute URLs to relative paths in a file."""
    if not is_text_file(file_path):
        return 0
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        content = convert_to_relative_paths(content)
        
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
    
    print("Converting absolute URLs to relative paths for local development...")
    print("This will make the site work when viewing files directly.\n")
    
    response = input("This will modify all HTML files. Continue? (y/n): ")
    if response.lower() != 'y':
        print("Cancelled.")
        return
    
    files_modified = 0
    
    # Only process HTML files
    for file_path in workspace_root.rglob('*.html'):
        if '.git' in file_path.parts:
            continue
        
        if replace_in_file(file_path) > 0:
            files_modified += 1
            print(f"✓ Fixed: {file_path.name}")
    
    print(f"\n{'='*60}")
    print(f"Files modified: {files_modified}")
    print(f"{'='*60}")
    print("\nNote: For production deployment, you'll need to:")
    print("1. Run WordPress search-replace tool to update database URLs")
    print("2. Or restore from backup and use proper WordPress migration tools")

if __name__ == "__main__":
    main()

