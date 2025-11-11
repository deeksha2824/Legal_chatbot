import os
import re
import json

PROCESSED_DIR = 'data/processed'
CHUNKS_DIR = 'data/chunks'
os.makedirs(CHUNKS_DIR, exist_ok=True)

SECTION_PATTERN = re.compile(r"(Section\s\d+[A-Za-z]?(?:\s*\([^)]+\))?(?:\s*-\s*[^\.]+)?)", re.IGNORECASE)

def split_by_section(text):
    parts = SECTION_PATTERN.split(text)
    # The regex splits before every section heading
    sections = []
    for i in range(1, len(parts), 2):
        section_heading = parts[i].strip()
        section_text = parts[i+1].strip() if (i+1) < len(parts) else ""
        if section_text:
            sections.append({"section_heading": section_heading, "text": section_text})
    return sections

for fname in os.listdir(PROCESSED_DIR):
    if fname.endswith('.txt'):
        with open(os.path.join(PROCESSED_DIR, fname), 'r', encoding='utf-8') as f:
            text = f.read()
        chunks = split_by_section(text)
        out_path = os.path.join(CHUNKS_DIR, fname.replace('.txt', '_sections.json'))
        with open(out_path, 'w', encoding='utf-8') as f:
            json.dump(chunks, f, indent=2)

print("Done! Each processed text is now chunked by section with metadata.")
