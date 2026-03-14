"""Helper to validate UTF-8 encoding of Markdown files.

Run from an activated project virtual environment to ensure consistent interpreter usage.
"""

from pathlib import Path


for path in Path('.').rglob('*.md'):
    try:
        path.read_text(encoding='utf-8')
    except UnicodeDecodeError as exc:
        print(path, exc)
