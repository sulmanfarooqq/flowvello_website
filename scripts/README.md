# Techtox — Build & Maintenance Scripts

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
cd c:\Users\my\Desktop\chatgpt
python scripts\validate_site.py
python scripts\check_links.py
```

## Archive

`archive/` contains legacy one-off scripts used during the initial build.
They are kept for reference but should not be run on the live site.
