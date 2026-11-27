#!/usr/bin/env bash
# Rebuilds all pages, then optimises the CSS and JS.
set -e
cd "$(dirname "$0")/.."
python3 scripts/build_site.py
bash scripts/optimize.sh
python3 scripts/retrofit.py .   # meta, policy pages, a11y fixes, sitemap lastmod, llms.txt, headers (idempotent)
python3 scripts/qa.py | tail -4
PROJECT_RE="Gateway|Charholi|Getway" python3 scripts/audit_seo.py . https://getwaytoeurope.com | tail -3
