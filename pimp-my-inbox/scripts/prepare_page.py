#!/usr/bin/env python3
"""Fill the page template and flatten it for publishing.

The page is stored in the dashboard as one JSON string (files/index.html ->
{text}). Writing it by hand is error-prone, so this script:
  1. fills {{FIRST_NAME}} and the {{FONT_*}} placeholders,
  2. checks the page has no double quotes and no backslashes (so it can be
     pasted into a JSON string without escaping),
  3. collapses it onto one line and writes page_one.txt.

Usage:
  python3 scripts/prepare_page.py --name Alex --fonts fonts.json --out page_one.txt
fonts.json maps each placeholder key to the url upload_asset returned, e.g.
  {"ARCHIVO_400": "/_blob/abc...", "ARCHIVO_500": "/_blob/def...", ...}
"""
import argparse, json, pathlib, re, sys

SKILL = pathlib.Path(__file__).resolve().parent.parent

ap = argparse.ArgumentParser()
ap.add_argument('--name', required=True)
ap.add_argument('--fonts', required=True)
ap.add_argument('--template', default=str(SKILL / 'templates' / 'index.html'))
ap.add_argument('--out', default='page_one.txt')
a = ap.parse_args()

page = pathlib.Path(a.template).read_text()
fonts = json.loads(pathlib.Path(a.fonts).read_text())
page = page.replace('{{FIRST_NAME}}', a.name)
for key, url in fonts.items():
    if not str(url).startswith('/_blob/'):
        sys.exit(f'{key}: expected a /_blob/ url from upload_asset, got {url!r}')
    page = page.replace('{{FONT_' + key + '}}', url)

left = sorted(set(re.findall(r'\{\{[A-Z_0-9]+\}\}', page)))
if left:
    sys.exit('Unfilled placeholders: ' + ', '.join(left))
if '"' in page or '\\' in page:
    bad = [i for i, ch in enumerate(page) if ch in '"\\'][:5]
    sys.exit(f'Page contains double quotes or backslashes (first at offsets {bad}). Use single quotes and real characters.')

one = re.sub(r'\n\s*', ' ', page).strip()
pathlib.Path(a.out).write_text(one)
print(f'Wrote {a.out}: {len(one):,} characters on one line. Paste it as the text field of files/index.html.')
