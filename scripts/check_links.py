"""
check_links.py — Checks all internal href and src paths across all HTML files.
"""
import os, re

ROOT = r"c:\Users\my\Desktop\chatgpt"
broken = []
checked_files = 0
placeholders = []

for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in ['.agents', '.claude', '.cursor', 'scripts', 'node_modules', '.git', 'scss', 'fonts', 'img', 'css', 'js', 'docs', 'scratch']]
    for fname in filenames:
        if not fname.endswith('.html'):
            continue
        fp = os.path.join(dirpath, fname)
        rel_fp = os.path.relpath(fp, ROOT).replace('\\', '/')
        checked_files += 1
        c = open(fp, 'r', encoding='utf-8', errors='ignore').read()

        if 'Placeholder content' in c:
            placeholders.append(rel_fp)

        for m in re.finditer(r'(?:href|src)="([^"]+)"', c):
            val = m.group(1).strip()
            if not val or val.startswith('#') or val.startswith('http') or val.startswith('//') or val.startswith('mailto:') or val.startswith('tel:') or val.startswith('javascript:'):
                continue
            clean = val.split('#')[0].split('?')[0]
            if not clean:
                continue
            target = os.path.normpath(os.path.join(dirpath, clean))
            if not os.path.exists(target):
                broken.append((rel_fp, val))

non_fav = [(s, t) for (s, t) in broken if not t.endswith(('softoweb.png', 'favicon.png'))]
print(f"Checked {checked_files} HTML files.")
print(f"Placeholder pages remaining: {len(placeholders)} {placeholders}")
print(f"Non-favicon broken internal links/assets: {len(non_fav)}")
for src_f, target in non_fav[:40]:
    print(f"  BROKEN in {src_f}: {target}")
print(f"(Pre-existing favicon refs missing: {len(broken) - len(non_fav)})")
