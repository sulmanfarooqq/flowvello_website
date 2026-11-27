"""
reorganize.py — Clean up the Techtox project structure.

What this does:
  1. Creates scripts/archive/ and moves all legacy/one-off scripts there
  2. Keeps only "active" scripts at scripts/ root
  3. Removes __pycache__ from scripts/
  4. Cleans scratch/ remnants
  5. Creates a clear README inside scripts/

What this does NOT touch:
  - Any .html files (would break all internal links)
  - css/, js/, img/, fonts/, scss/ (all referenced by HTML)
  - Root config: .gitignore, netlify.toml, robots.txt, sitemap.xml
"""

import os, shutil, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'scripts')
ARCHIVE = os.path.join(SCRIPTS, 'archive')

# ── Active scripts to KEEP at scripts/ root ────────────────────────────────
ACTIVE = {
    'validate_site.py',
    'check_links.py',
    'build_all_pages.py',
    'finish_pages.py',
    'force_sync_all_nav.py',
    'update_footer_and_cta.py',
    'fix_favicons.py',
    'reorganize.py',   # keep self
}

os.makedirs(ARCHIVE, exist_ok=True)

moved = []
kept  = []

for f in sorted(os.listdir(SCRIPTS)):
    full = os.path.join(SCRIPTS, f)

    # Skip directories (we handle __pycache__ separately)
    if os.path.isdir(full):
        continue

    # Skip non-Python files (data.json, services_backup.html, diff.txt, etc.)
    if not f.endswith('.py'):
        # Move stray non-py files to archive too (except README)
        if f not in ('README.md',):
            dest = os.path.join(ARCHIVE, f)
            shutil.move(full, dest)
            moved.append(f)
        continue

    if f in ACTIVE:
        kept.append(f)
        continue

    # Archive everything else
    dest = os.path.join(ARCHIVE, f)
    shutil.move(full, dest)
    moved.append(f)

# ── Remove __pycache__ ─────────────────────────────────────────────────────
pycache = os.path.join(SCRIPTS, '__pycache__')
if os.path.isdir(pycache):
    shutil.rmtree(pycache)
    print('Removed __pycache__')

# ── Clean scratch/ at root ─────────────────────────────────────────────────
scratch = os.path.join(ROOT, 'scratch')
if os.path.isdir(scratch):
    scratch_files = os.listdir(scratch)
    if scratch_files:
        scratch_archive = os.path.join(SCRIPTS, 'archive', 'scratch')
        os.makedirs(scratch_archive, exist_ok=True)
        for sf in scratch_files:
            sfull = os.path.join(scratch, sf)
            shutil.move(sfull, os.path.join(scratch_archive, sf))
        print(f'Moved {len(scratch_files)} scratch files to scripts/archive/scratch/')
    # Remove empty scratch dir
    try:
        os.rmdir(scratch)
        print('Removed empty scratch/ directory')
    except OSError:
        pass   # not empty after partial move — leave it

# ── Write scripts/README.md ────────────────────────────────────────────────
readme = os.path.join(SCRIPTS, 'README.md')
readme_content = """# Techtox — Build & Maintenance Scripts

> **Dev-only folder** — not served by the website. Never commit secrets or keys here.

## Active Scripts (run from project root)

| Script | Purpose |
|--------|---------|
| `validate_site.py` | Checks all HTML files for unclosed tags — run before every commit |
| `check_links.py` | Verifies all internal `href` / `src` links resolve — 0 broken expected |
| `build_all_pages.py` | Rebuilds generated pages (solutions, industries, academy) from templates |
| `finish_pages.py` | Adds breadcrumbs and cross-sell sections to service/industry pages |
| `force_sync_all_nav.py` | Syncs the global nav HTML across every page |
| `update_footer_and_cta.py` | Syncs footer + CTA split block across non-homepage pages |
| `fix_favicons.py` | Ensures every page has a correct relative favicon link |

## Usage

```bash
cd c:\\Users\\my\\Desktop\\chatgpt
python scripts\\validate_site.py
python scripts\\check_links.py
```

## Archive

`archive/` contains legacy one-off scripts used during the initial build.
They are kept for reference but should not be run on the live site.
"""
with open(readme, 'w', encoding='utf-8') as f:
    f.write(readme_content)
print('Written scripts/README.md')

print(f'\n✅ Kept active: {len(kept)} scripts')
print(f'📦 Archived:    {len(moved)} files → scripts/archive/')
print('\nActive scripts:')
for s in sorted(kept):
    print(f'  • {s}')
