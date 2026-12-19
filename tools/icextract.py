#!/usr/bin/env python3
"""Extract Indiana Code section text from the IGA HTML export.
Usage: icextract.py <title.html> [--list REGEX] [section_id ...]
--list: print id + short description for sections matching REGEX.
positional: extract full text of those sections (tags stripped).
"""
import re, sys, html

path = sys.argv[1]
args = sys.argv[2:]

s = open(path, encoding='utf-8', errors='replace').read()

# section start: <div class="section" id="ID" ...><span id="ic_number">IC ...</span><span id="shortdescription">TITLE</span>
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<div class="section" id="([^"]+)"', s)]

def section_text(idx):
    end = starts[idx + 1][0] if idx + 1 < len(starts) else len(s)
    chunk = s[starts[idx][0]:end]
    # strip scripts/styles then tags
    chunk = re.sub(r'<[^>]+>', ' ', chunk)
    chunk = html.unescape(chunk)
    chunk = re.sub(r'[ \t]+', ' ', chunk)
    chunk = re.sub(r'\n\s*\n+', '\n', chunk)
    return chunk.strip()

by_id = {sid: i for i, (_, sid) in enumerate(starts)}

if args and args[0] == '--list':
    pat = re.compile(args[1])
    for i, (pos, sid) in enumerate(starts):
        if pat.match(sid):
            m = re.search(r'shortdescription"[^>]*>([^<]*)', s[pos:pos + 600])
            print(f'{sid}  |  {m.group(1).strip() if m else "?"}')
else:
    for sid in args:
        if sid not in by_id:
            print(f'### {sid}: NOT FOUND'); continue
        print(f'\n===== {sid} =====\n{section_text(by_id[sid])}\n')
