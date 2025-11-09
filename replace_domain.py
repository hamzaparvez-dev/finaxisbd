#!/usr/bin/env python3
"""
Script to replace 'finaxisglobal.ae' with 'finaxisbd.com' across all files in the codebase.
"""

import os
import re
from pathlib import Path

def is_text_file(file_path):
    """Check if file is likely a text file."""
    # Skip binary file extensions
    binary_extensions = {'.png', '.jpg', '.jpeg', '.gif', '.ico', '.svg', '.woff', '.woff2', 
                         '.ttf', '.eot', '.otf', '.pdf', '.zip', '.gz', '.tar', '.exe', 
                         '.dll', '.so', '.bin', '.pyc', '.class'}
    
    if file_path.suffix.lower() in binary_extensions:
        return False
    
    # Skip git directory
    if '.git' in file_path.parts:
        return False
    
    return True

def replace_in_file(file_path, old_text, new_text):
    """Replace text in a single file."""
    if not is_text_file(file_path):
        return 0
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Count occurrences before replacement
        count_before = content.count(old_text)
        
        if count_before > 0:
            # Perform replacement
            content = content.replace(old_text, new_text)
            
            # Write back to file
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            return count_before
        return 0
    except (UnicodeDecodeError, UnicodeError):
        # Skip binary files that can't be decoded as UTF-8
        return 0
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return 0

def main():
    # Get the script directory (workspace root)
    workspace_root = Path(__file__).parent
    
    old_domain = "finaxisglobal.ae"
    new_domain = "finaxisbd.com"
    
    print(f"Replacing '{old_domain}' with '{new_domain}' in all files...")
    print(f"Working directory: {workspace_root}\n")
    
    total_replacements = 0
    files_modified = 0
    
    # Find all files (excluding the script itself and common ignore patterns)
    ignore_patterns = {'.git', 'node_modules', '__pycache__', '.DS_Store'}
    
    for file_path in workspace_root.rglob('*'):
        # Skip directories and ignored patterns
        if file_path.is_dir() or file_path.name in ignore_patterns:
            continue
        
        # Skip the script itself
        if file_path.name == 'replace_domain.py':
            continue
        
        # Process the file
        replacements = replace_in_file(file_path, old_domain, new_domain)
        
        if replacements > 0:
            files_modified += 1
            total_replacements += replacements
            print(f"✓ {file_path.name}: {replacements} replacement(s)")
    
    print(f"\n{'='*60}")
    print(f"Summary:")
    print(f"  Files modified: {files_modified}")
    print(f"  Total replacements: {total_replacements}")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()

