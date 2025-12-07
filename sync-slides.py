#!/usr/bin/env python3

"""
Sync slides.md content into index.html

Usage: python3 sync-slides.py
Or: ./sync-slides.py (after chmod +x sync-slides.py)
"""

import re
import sys

SLIDES_FILE = 'slides.md'
HTML_FILE = 'index.html'

def sync_slides():
    try:
        # Read slides.md
        print('📖 Reading slides.md...')
        with open(SLIDES_FILE, 'r', encoding='utf-8') as f:
            slides_content = f.read()
        
        # Read index.html
        print('📖 Reading index.html...')
        with open(HTML_FILE, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        # Find and replace the EMBEDDED_MARKDOWN content
        pattern = r'(const EMBEDDED_MARKDOWN = `)([^`]*)`'
        
        if not re.search(pattern, html_content, re.DOTALL):
            print('❌ Error: Could not find EMBEDDED_MARKDOWN in index.html')
            sys.exit(1)
        
        # Escape backticks in slides content
        escaped_content = slides_content.replace('`', '\\`')
        
        # Replace the embedded markdown
        updated_html = re.sub(
            pattern,
            r'\g<1>' + escaped_content + '`',
            html_content,
            flags=re.DOTALL
        )
        
        # Write back to index.html
        print('💾 Updating index.html...')
        with open(HTML_FILE, 'w', encoding='utf-8') as f:
            f.write(updated_html)
        
        print('✅ Success! slides.md content synced to index.html')
        print(f'📊 Synced {len(slides_content)} characters')
        
    except FileNotFoundError as e:
        print(f'❌ Error: File not found - {e.filename}')
        sys.exit(1)
    except Exception as e:
        print(f'❌ Error: {str(e)}')
        sys.exit(1)

if __name__ == '__main__':
    sync_slides()
