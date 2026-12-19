#!/usr/bin/env python3
"""Print the nearest enclosing section id for each match of a regex in an IGA title HTML.
Usage: where.py <title.html> <regex> [max]
"""
import re, sys, html

path, pat = sys.argv[1], sys.argv[2]
maxhits = int(sys.argv[3]) if len(sys.argv) > 3 else 10
s = open(path, encoding='utf-8', errors='replace').read()
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<div class="section" id="([^"]+)"', s)]
pos_of = [p for p, _ in starts]
rx = re.compile(pat, re.I)
seen = set()
for m in rx.finditer(s):
    i = 0
    # binary search nearest preceding section
    lo, hi = 0, len(pos_of) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if pos_of[mid] <= m.start():
            lo = mid
        else:
            hi = mid - 1
    sid = starts[lo][1]
    if sid in seen:
        continue
    seen.add(sid)
    txt = re.sub(r'<[^>]+>', ' ', s[max(0, m.start() - 60):m.end() + 160])
    txt = re.sub(r'\s+', ' ', html.unescape(txt))
    print(f'--- {sid}\n    ...{txt}...\n')
    if len(seen) >= maxhits:
        break
