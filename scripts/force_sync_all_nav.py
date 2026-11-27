"""
force_sync_all_nav.py — Replaces any existing <nav> block with the master
7-section navigation across ALL html pages in the repository (except redirect stubs and index.html).
"""
import os, re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_all_pages import ROOT, nav

def get_prefix(filepath):
    rel = os.path.relpath(filepath, ROOT)
    depth = len(rel.split(os.sep)) - 1
    return "../" * depth

updated_count = 0
skipped = []

for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in ['.agents', '.claude', '.cursor', 'scripts', 'node_modules', '.git', 'scss', 'fonts', 'img', 'css', 'js', 'docs', 'scratch']]
    for fname in filenames:
        if not fname.endswith('.html'):
            continue
        fp = os.path.join(dirpath, fname)
        rel = os.path.relpath(fp, ROOT).replace('\\', '/')

        if rel == 'index.html' or rel in ['lead-crm-automation.html', 'ai-voice-workflow-agents.html']:
            skipped.append(rel)
            continue

        c = open(fp, 'r', encoding='utf-8', errors='ignore').read()
        p = get_prefix(fp)
        new_nav_html = nav(p)

        # Regex find <nav id="navigration" ... </nav> or any <nav ... </nav>
        nav_pattern = re.compile(r'<!--\s*NAVIGATION\s*-->\s*<nav[^>]*>.*?</nav>', re.DOTALL | re.IGNORECASE)
        m = nav_pattern.search(c)
        if not m:
            nav_pattern = re.compile(r'<nav[^>]*id=["\']navigration["\'][^>]*>.*?</nav>', re.DOTALL | re.IGNORECASE)
            m = nav_pattern.search(c)
        if not m:
            nav_pattern = re.compile(r'<nav[^>]*>.*?</nav>', re.DOTALL | re.IGNORECASE)
            m = nav_pattern.search(c)

        if m:
            start, end = m.span()
            new_c = c[:start] + new_nav_html.strip() + c[end:]
            if new_c != c:
                open(fp, 'w', encoding='utf-8').write(new_c)
                updated_count += 1
                print(f"✅ Replaced nav in: {rel}")
        else:
            print(f"⚠️ No <nav> tag found in: {rel}")

print(f"\nTotal files updated: {updated_count}")
