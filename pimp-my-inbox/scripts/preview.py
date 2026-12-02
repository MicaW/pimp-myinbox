#!/usr/bin/env python3
"""Preview the Pimp my inbox page locally, without publishing anything.

Builds a single HTML file from templates/index.html and a folder of dataset
JSON files, using a small stand-in for the dashboard runtime (window.dash),
local copies of the fonts and a vendored d3. Optionally takes phone-sized
screenshots of each tab with Playwright.

Usage:
  python3 scripts/preview.py                         # sample data, name "Sam"
  python3 scripts/preview.py --data ./my-data --name Alex --shots ./shots
"""
import argparse, json, os, pathlib, re, sys

SKILL = pathlib.Path(__file__).resolve().parent.parent
DATASETS = ['actions', 'insights', 'labels', 'upcoming', 'travel', 'deliveries', 'events', 'info',
            'security', 'stats', 'unsubscribe', 'newsletters', 'money', 'subscriptions', 'spending']
FONTS = {
    'ARCHIVO_400': 'archivo-latin-400-normal.woff2', 'ARCHIVO_500': 'archivo-latin-500-normal.woff2',
    'ARCHIVO_800': 'archivo-latin-800-normal.woff2', 'MONO_400': 'space-mono-latin-400-normal.woff2',
    'MONO_700': 'space-mono-latin-700-normal.woff2', 'OSWALD_700': 'oswald-latin-700-normal.woff2',
    'CASLON_400': 'libre-caslon-text-latin-400-normal.woff2', 'CASLON_700': 'libre-caslon-text-latin-700-normal.woff2',
    'CASLON_400_ITALIC': 'libre-caslon-text-latin-400-italic.woff2',
}

RUNTIME = """
const calcs = {}; const draws = [];
window.dash = {
  colors: ['#FF4F12', '#121212'],
  data(id) {
    if (DATA[id]) return {status: 'ok', data: DATA[id]};
    if (calcs[id]) { const c = calcs[id]; return {status: 'ok', data: c.fn(...c.inputs.map((i) => DATA[i] || []))}; }
    return {status: 'missing', data: []};
  },
  calc(id, o) { calcs[id] = o; }, loader() {}, onData(f) { f(); },
  draw(name, f) { if (!f) { draws.filter((d) => d[0] === name).forEach(run); return; } draws.push([name, f]); },
  params() { return {}; }, setParams() {}, resetParams() {}, setLink() {}, refresh() {},
};
function run([name, f]) {
  document.querySelectorAll('[data-draw=' + JSON.stringify(name) + ']').forEach((el) => {
    if (typeof f === 'function') f(el);
    else { if (!el._m) { el.replaceChildren(); el._m = f.mount ? f.mount(el) : {}; } f.update(el, el._m); }
  });
}
// Stand-in for saved ticks: nothing ticked, ticks kept in memory only.
let mockTicks = {};
window.claude = {use: async (n) => n === 'db' ? {doc: () => ({
  onSnapshot: (f) => { setTimeout(() => f({exists: true, data: () => ({done: mockTicks})}), 30); return () => {}; },
  set: async (d) => { mockTicks = d.done || {}; }})} : n === 'user' ? {id: async () => 'preview'} : null};
"""


def build(data_dir, name, out):
    page = (SKILL / 'templates' / 'index.html').read_text()
    page = page.replace('{{FIRST_NAME}}', name)
    for key, file in FONTS.items():
        page = page.replace('{{FONT_' + key + '}}', (SKILL / 'assets' / 'fonts' / file).as_uri())
    left = re.findall(r'\{\{[A-Z_0-9]+\}\}', page)
    if left:
        sys.exit('Unfilled placeholders: ' + ', '.join(sorted(set(left))))
    data = {}
    for ds in DATASETS:
        f = pathlib.Path(data_dir) / (ds + '.json')
        if f.exists():
            data[ds] = json.loads(f.read_text())
        else:
            print('note: no', f.name, '- that section will show as empty')
    m = re.search(r'<script>(.*)</script>', page, re.S)
    html, script = page[:m.start()], m.group(1)
    d3 = (SKILL / 'scripts' / 'vendor' / 'd3.min.js').as_uri()
    doc = ('<!doctype html><html lang=en-GB><head><meta charset=utf-8>'
           '<meta name=viewport content="width=device-width,initial-scale=1">'
           '<style>:root{--font-anthropic-sans:system-ui,-apple-system,Segoe UI,Helvetica,Arial,sans-serif}body{margin:0;background:#faf9f5} #dash-root{padding:0}</style>'
           f'<script src="{d3}"></script><script>const DATA = '
           + json.dumps(data).replace('</', '<\\/') + ';' + RUNTIME + '</script></head><body>'
           '<div id=dash-root>' + html + '</div><script>' + script + '\ndraws.forEach(run);</script></body></html>')
    pathlib.Path(out).write_text(doc)
    return pathlib.Path(out).resolve()


def shots(html, folder):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit('Screenshots need Playwright: pip install playwright && playwright install chromium')
    os.makedirs(folder, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 400, 'height': 900}, device_scale_factor=2)
        errors = []
        pg.on('pageerror', lambda e: errors.append(str(e)))
        pg.goto(html.as_uri())
        pg.wait_for_timeout(1000)
        for i, tab in enumerate(['today', 'calendar', 'news', 'money'], 1):
            pg.click(f'label[for=mx-t{i}]')
            pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(folder, f'{i}-{tab}.png'), full_page=True)
        b.close()
    if errors:
        print('Page errors:\n  ' + '\n  '.join(errors))
        sys.exit(1)
    print('Screenshots saved in', folder)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default=str(SKILL / 'templates' / 'sample-data'))
    ap.add_argument('--name', default='Sam')
    ap.add_argument('--out', default='preview.html')
    ap.add_argument('--shots', help='folder for phone screenshots of each tab')
    a = ap.parse_args()
    path = build(a.data, a.name, a.out)
    print('Preview written to', path)
    if a.shots:
        shots(path, a.shots)
