#!/usr/bin/env python3
"""Render Yuza Studios pages (Flagship v3). The OAuth routes and their dependencies stay read-only."""
import hashlib
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOST = 'https://yuzastudios.com/'
GUIDES = json.loads((ROOT / 'data/pocketslip-guides.json').read_text())
EDITORIAL = json.loads((ROOT / 'data/editorial.json').read_text())
SCHEMA = json.loads((ROOT / 'data/schema.json').read_text())
APPS = {a['slug']: a for a in json.loads((ROOT / 'data/apps.json').read_text())['apps']}

# Minimal coming-soon routes rendered with the shared studio shell.
LAB = {
    'cantotalk': ('CantoTalk', 'CantoTalk: Offline Hong Kong Cantonese | Yuza Studios',
                  'Practice everyday Hong Kong Cantonese offline on iPhone and iPad with Jyutping, slow system voice, and on-device recording. Outside Mainland China.'),
    'littleatlas': ('Little Atlas', 'Little Atlas | Coming Soon from Yuza Studios',
                    'Little Atlas is coming soon from Yuza Studios.'),
    'chromaclear': ('ChromaClear', 'ChromaClear | Coming soon from Yuza Studios',
                    'A bright, satisfying color-matching puzzle game.'),
}
# Forge Strength 1.3.1 flagship hub + guide routes.
FORGE_ROUTES = ('forge/', 'forge/offline-workout-tracker/', 'forge/free-apple-watch-workout-tracker/')
# Sitemap dates: routes changed in Flagship v3 (bump to the deploy date at release).
V3_LASTMOD = '2026-12-22'
# Pocketslip privacy policy, both addresses: sitemap date. Match to the effective date on the pages.
PS_PRIVACY_DATE = '2027-01-01'
# Main and Swirlbud privacy pages: sitemap date. Match to the effective date on the pages.
PRIVACY_WORDS_DATE = '2026-12-28'
# RELEASE DAY, LAST STEP 1 of 2: set this to the publish day. Forge Strength 1.3.1 sitemap date for /, /forge/* pages and /forge/privacy/.
# RELEASE DAY, LAST STEP 2 of 2: the same day as "Effective date" in templates/editorial/forge-privacy.inc. Then build and check again.
FORGE_LAUNCH_DATE = '2027-01-01'
# Home page: sitemap date for /. Match to the publish day.
HOME_DATE = FORGE_LAUNCH_DATE
# Swirlbud wording fix: sitemap date for /littleatlas/, /swirlbud/ and /swirlbud/privacy/. Match to the publish day.
SB_WORDING_DATE = '2026-12-24'
V3_ROUTES = {'', 'pocketslip/', 'swirlbud/', 'cantotalk/', 'littleatlas/', *FORGE_ROUTES}


def esc(text):
    return escape(str(text), quote=True)


def text(value):
    return escape(str(value), quote=False)


def partial(name):
    return (ROOT / 'templates' / (name + '.inc')).read_text().strip()


def strip_html_comments(markup):
    # Keep launch-day swap comments in templates/source only; strip from built production HTML.
    cleaned = re.sub(r'^[ \t]*<!--.*?-->[ \t]*\n?', '', markup, flags=re.S | re.M)
    return re.sub(r'<!--.*?-->', '', cleaned, flags=re.S)


def version_local_assets(dest_file, dest_root, markup):
    rel_dir = dest_file.relative_to(dest_root).parent
    pattern = re.compile(
        r'(\b(?:src|href|data-art-[a-z-]+)=")'
        r'([^"?#]+\.(?:css|js|webp|png|svg|ico|jpe?g))'
        r'(")'
    )
    def repl(match):
        prefix, url, suffix = match.groups()
        if url.startswith(('http://', 'https://', '//')):
            return match.group(0)
        if url.startswith('/'):
            target = (ROOT / url.lstrip('/')).resolve()
        else:
            target = (ROOT / rel_dir / url).resolve()
        if not target.exists():
            raise FileNotFoundError(f'Missing local asset {url} referenced from {dest_file.relative_to(dest_root)}')
        digest = hashlib.sha256(target.read_bytes()).hexdigest()[:8]
        return f'{prefix}{url}?v={digest}{suffix}'
    return pattern.sub(repl, markup)


def keep_store_together(markup):
    # Button labels never leave "Store" alone on a second line on narrow phones.
    markup = re.sub(r'(<a class="btn\b[^>]*>[^<]*)App Store', r'\1App&nbsp;Store', markup)
    return re.sub(r'(data-cta="[^"]*)App Store', r'\1App&nbsp;Store', markup)


def write(path, markup, dest_root=ROOT):
    if path.suffix == '.html':
        markup = strip_html_comments(markup)
        markup = keep_store_together(markup)
        markup = version_local_assets(path, dest_root, markup)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(markup.rstrip() + '\n', encoding='utf-8')


def apple_id(slug):
    app = APPS[slug]
    if not app['live'] or not app['appleId']:
        raise ValueError(f'Cannot link an unpublished app: {slug}')
    return app['appleId']


PS_STORE = f'https://apps.apple.com/app/apple-store/id{apple_id("pocketslip")}?pt=119193405&ct=yuzastudios-web&mt=8'
SB_STORE = f'https://apps.apple.com/app/id{apple_id("swirlbud")}'
FG_STORE = f'https://apps.apple.com/app/id{apple_id("forge")}'


def compact_path(match):
    # Inline copy only: integer path units are sub-0.03px at the 28px lockup height (asset file untouched).
    data = re.sub(r'-?\d+\.\d+', lambda n: str(round(float(n.group()))), match.group(1))
    data = re.sub(r'(L(-?\d+) (-?\d+) )(?:L\2 \3 )+', r'\1', data + ' ')
    return 'd="' + data.strip() + '"'


def asset_hash(rel_path):
    return hashlib.sha256((ROOT / rel_path.lstrip('/')).read_bytes()).hexdigest()[:8]


def versioned(prefix, rel_path):
    return f'{prefix}{rel_path}?v={asset_hash(rel_path)}'


def lockup(group_id, variant='dark'):
    svg = (ROOT / f'svg/yuza-lockup-{variant}.svg').read_text().strip()
    inner = re.sub(r'd="([^"]*)"', compact_path, re.sub(r'^<svg[^>]*>', '', svg).replace('</svg>', ''))
    return f'<svg width="137" height="28" viewBox="0 0 2508 512" aria-hidden="true" focusable="false"><g id="{group_id}">{inner}</g></svg>'


def schema_block(route, indent='  '):
    data = json.dumps(SCHEMA[route], ensure_ascii=False, indent=2).replace('<', '\\u003c')
    return f'{indent}<script type="application/ld+json">\n{data}\n{indent}</script>'


def faq(route):
    """Visible FAQ rendered from the same JSON-LD source for exact parity."""
    graph = SCHEMA[route]['@graph']
    items = next(node for node in graph if node['@type'] == 'FAQPage')['mainEntity']
    rows = [
        f'      <details>\n        <summary>{text(q["name"])}</summary>\n        <p>{text(q["acceptedAnswer"]["text"])}</p>\n      </details>'
        for q in items
    ]
    return '<div class="faq">\n' + '\n'.join(rows) + '\n    </div>'


# ---------------------------------------------------------------------------
# Receipt X-Ray static fallbacks (fictional Apple 2.3.9 demo data, COPY-DECK 2.3)
# ---------------------------------------------------------------------------
RECEIPTS = {
    'vellorin': {
        'merchant': 'Vellorin Grocers', 'sub': '418 ALDERBROOK LANE · STORE #014 · REG 03',
        'lock': 'LOCKED · APPLE VISION OCR', 'date': 'Dec 10, 2026', 'category': 'Groceries',
        'lines': [('2% MILK 4L', '6.49', True), ('SOURDOUGH BOULE', '5.50', False), ('FREE RANGE EGGS 12', '6.29', False),
                  ('HONEYCRISP APPLES', '7.15', False), ('ROASTED COFFEE 340G', '13.99', False),
                  ('BABY SPINACH 142G', '4.99', False), ('SALTED BUTTER 454G', '5.49', False)],
        'totals': [('SUBTOTAL', '$49.90'), ('Tax (5%)', '$2.50'), ('TOTAL', '$52.40')], 'tax': '$2.50', 'total': '$52.40',
        'badge': 'PRICE SHIFT DETECTED · LOCAL HISTORY', 'headline': '2% Milk 4L +18% ($5.49 → $6.49)',
        'detail': 'Compared automatically against your prior Vellorin Grocers slips stored in local SwiftData with zero cloud lookup.',
        'csv': ('date,merchant,subtotal,tax,total,note', '"2026-12-10","Vellorin Grocers",49.90,2.50,52.40,"Milk +18%"'),
    },
    'kestrelby': {
        'merchant': 'Kestrelby Hardware', 'sub': '210 CEDAR MILL RD · REGISTER 02',
        'lock': 'LOCKED · RETURN & WARRANTY DETECTED', 'date': 'Dec 7, 2026', 'category': 'Tools & Home',
        'lines': [('ORBITAL DETAIL SANDER', '112.00', True), ('120-GRIT SANDING PADS', '10.86', False),
                  ('RETURN WINDOW: 14 DAYS', 'DEC 21', True), ('1-YR MFR WARRANTY', 'DEC 2027', False)],
        'totals': [('SUBTOTAL', '$122.86'), ('Tax (5%)', '$6.14'), ('TOTAL', '$129.00')], 'tax': '$6.14', 'total': '$129.00',
        'badge': 'RETURN COUNTDOWN · 1 DAY LEFT', 'headline': 'Return window ends tomorrow · Counter Pass ready',
        'detail': 'Local 3-day and 1-day alerts plus a 1-tap Counter Pass till view. Return dates are estimates — check store rules.',
        'csv': ('date,merchant,subtotal,tax,total,return_by', '"2026-12-07","Kestrelby Hardware",122.86,6.14,129.00,"Dec 21"'),
    },
}


def dot_line(value, fit):
    """One line while it fits; below the .xr-sep--{fit} container width it breaks at the first dot, which hides."""
    first, dot, rest = text(value).partition(' · ')
    if not dot:
        return first
    return f'<span class="xr-pt">{first}</span><span class="xr-sep xr-sep--{fit}"> · </span><span class="xr-pt">{rest}</span>'


def xray_fallback(key):
    r = RECEIPTS[key]
    sub = dot_line(r['sub'], f'sub-{key}')
    flagged = ' class="is-flagged"'
    grand = ' class="grand"'
    lines = '\n'.join(
        f'              <li{flagged if flag else ""}><span>{text(name)}</span><span>{text(price)}</span></li>'
        for name, price, flag in r['lines'])
    totals = '\n'.join(
        f'              <div{grand if i == 2 else ""}><span>{text(label)}</span><span>{text(value)}</span></div>'
        for i, (label, value) in enumerate(r['totals']))
    return f'''<div class="v3-fallback xr-fallback" data-v3-fallback>
        <div class="xr-bay">
          <div class="xr-status"><span class="lock">{dot_line(r["lock"], f"lock-{key}")}</span><span>{dot_line("LOCAL SWIFTDATA · ZERO SERVERS", "engine")}</span></div>
          <div class="xr-paper" role="img" aria-label="Fictional {esc(r["merchant"])} thermal receipt, total {esc(r["total"])}">
            <div class="xr-merchant">{text(r["merchant"])}</div>
            <div class="xr-meta">{sub}</div>
            <ul class="xr-lines">
{lines}
            </ul>
            <div class="xr-totals">
{totals}
            </div>
          </div>
        </div>
        <div class="xr-out">
          <div class="xr-head">
            <div><h3>{text(r["merchant"])}</h3><p>{sub}</p></div>
            <div class="xr-total">{text(r["total"])}</div>
          </div>
          <dl class="xr-metrics">
            <div><dt>Tax shown</dt><dd>{text(r["tax"])}</dd></div>
            <div><dt>Date</dt><dd>{text(r["date"])}</dd></div>
            <div><dt>Category</dt><dd>{text(r["category"])}</dd></div>
          </dl>
          <div class="xr-alert">
            <span class="badge">{dot_line(r["badge"], f"badge-{key}")}</span>
            <p class="headline">{dot_line(r["headline"], f"headline-{key}")}</p>
            <p class="detail">{text(r["detail"])}</p>
          </div>
          <div class="xr-csv">
            <div class="bar"><span>{dot_line("EXTRACTED CSV · INCLUDED FREE", "csv")}</span></div>
            <pre><span class="head">{text(r["csv"][0])}</span><span>{text(r["csv"][1])}</span></pre>
          </div>
        </div>
      </div>'''


# ---------------------------------------------------------------------------
# Flagship v3 shell
# ---------------------------------------------------------------------------
NAV = [('', 'Home'), ('pocketslip/', 'Pocketslip'), ('swirlbud/', 'Swirlbud'),
       ('forge/', 'Forge Strength'), ('privacy/', 'Privacy'), ('support/', 'Support')]
FONT_SETS = {
    'studio': ('plus-jakarta-sans-700', 'plus-jakarta-sans-400', 'instrument-serif-400-italic'),
    'paper': ('fraunces-700', 'plus-jakarta-sans-400', 'plus-jakarta-sans-600'),
    'forge': ('plus-jakarta-sans-700', 'plus-jakarta-sans-400', 'jetbrains-mono-600'),
}
FLAGSHIP = {
    '': dict(tpl='home', fonts='studio', theme='#05070B', body='', instruments=True,
             title='Pocketslip, Swirlbud & Private iOS Apps | Yuza Studios',
             desc='Private iPhone and iPad apps built on-device first. Scan receipts with Pocketslip 1.3.1 or make family coloring pages with Swirlbud 1.1. Data Not Collected.'),
    'pocketslip/': dict(tpl='pocketslip', fonts='studio', theme='#05070B', body='has-mobile-get-bar', instruments=True,
                        title='Pocketslip 1.3.1: Private iPhone Receipt Scanner | Yuza',
                        desc='Scan paper receipts, share price-hidden Gift PDFs or .pocketslip gift receipts, sync personal Outlook, and export free CSV and PDF files on iPhone.'),
    'swirlbud/': dict(tpl='swirlbud', fonts='paper', theme='#FAF6EE', body='theme-paper', instruments=True,
                      title='Swirlbud 1.1: Family Photo Coloring Pages for Parents',
                      desc='Turn a photo of something your child loves into a coloring page, right on your device. For ages 5 and under. No ads, no accounts, no tracking.'),
    'forge/': dict(tpl='forge', fonts='forge', theme='#090B0A', body='theme-forge', instruments=True,
                   title='Forge Strength: Offline Gym & Watch Log | Yuza Studios',
                   desc='Log barbell and dumbbell sets offline on iPhone with a 100% free Apple Watch companion. No account, no ads, Data Not Collected. Optional Forge Plus.'),
    'forge/offline-workout-tracker/': dict(tpl='forge-offline', fonts='forge', theme='#090B0A', body='theme-forge', instruments=False,
                                           title='Offline Workout Tracker for iPhone (No Account) | Yuza',
                                           desc='Log barbell and dumbbell workouts completely offline on iPhone with no account, no ads, and Data Not Collected. Free core log + free Apple Watch app.'),
    'forge/free-apple-watch-workout-tracker/': dict(tpl='forge-watch', fonts='forge', theme='#090B0A', body='theme-forge', instruments=False,
                                                    title='Free Apple Watch Strength & Barbell Tracker | Yuza Studios',
                                                    desc="Log barbell and dumbbell sets, run rest timers with wrist haptics, and sync to iPhone and Apple Health with Forge Strength's 100% free Apple Watch app."),
}
SOCIAL = partial('social')


def flagship_header(route, root, kids):
    links, drawer = [], []
    for path, label in NAV:
        cur = ' aria-current="page"' if path == route else ''
        hub = ' data-ct-hub' if path == 'pocketslip/' and not kids else ''
        links.append(f'      <a href="{root}{path}" class="nav-link"{cur}{hub}>{label}</a>')
        drawer.append(f'    <a href="{root}{path}"{cur}{hub}>{label} <span aria-hidden="true">→</span></a>')
    cta = drawer_cta = ''
    if route in ('', 'pocketslip/'):
        cta = f'\n      <a class="btn btn-primary btn-sm nav-cta-desktop" data-app-store-link href="{esc(PS_STORE)}">Get Pocketslip</a>'
        drawer_cta = f'\n    <a class="btn btn-primary" data-app-store-link href="{esc(PS_STORE)}">Get Pocketslip on the App Store</a>'
    group = 'wordmark-paper' if kids else 'wordmark'
    return f'''<header class="site-nav">
  <div class="nav-inner">
    <a href="{root}" class="brand-lockup" aria-label="Yuza Studios home">
      {lockup(group, 'light' if kids else 'dark')}
    </a>
    <nav class="nav-links" aria-label="Primary navigation">
{chr(10).join(links)}
    </nav>
    <div class="nav-actions">{cta}
      <button class="mobile-menu-btn" id="mobileMenuBtn" type="button" aria-expanded="false" aria-controls="mobileDrawer" aria-label="Open menu">
        <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg>
      </button>
    </div>
  </div>
  <nav class="mobile-drawer" id="mobileDrawer" aria-label="Mobile navigation">
{chr(10).join(drawer)}{drawer_cta}
  </nav>
</header>'''


def flagship_footer(root, kids):
    group = 'wordmark-paper' if kids else 'wordmark'
    hub = '' if kids else ' data-ct-hub'
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <a href="{root}" class="brand-lockup" aria-label="Yuza Studios">
        <svg width="137" height="28" viewBox="0 0 2508 512" aria-hidden="true" focusable="false"><use href="#{group}"/></svg>
      </a>
{SOCIAL}
    </div>
    <nav class="footer-links" aria-label="Footer navigation">
      <a href="{root}">Home</a>
      <a href="{root}pocketslip/"{hub}>Pocketslip</a>
      <a href="{root}swirlbud/">Swirlbud</a>
      <a href="{root}forge/">Forge Strength</a>
      <a href="{root}cantotalk/">CantoTalk</a>
      <a href="{root}littleatlas/">Little Atlas</a>
      <a href="{root}chromaclear/">ChromaClear</a>
      <a href="{root}privacy/">Privacy</a>
      <a href="https://yuzastudios.com/support/">Support</a>
      <a href="mailto:support@yuzastudios.com">support@yuzastudios.com</a>
    </nav>
    <div class="footer-legal">
      <div><strong>No tracking cookies, ad pixels, or cross-site trackers.</strong> Cookieless site analytics via Cloudflare.</div>
      <div>© 2026 Yuza Studios.</div>
      <div>Apple, the Apple Logo, iPhone and iPad are trademarks of Apple Inc., registered in the U.S. and other countries.</div>
    </div>
  </div>
</footer>'''


def flagship(dest, route, cfg):
    depth = route.count('/')
    root = './' if depth == 0 else '../' * depth
    kids = route.startswith('swirlbud/')
    url = HOST + route
    preloads = '\n'.join(
        f'  <link rel="preload" href="{root}fonts/{name}.woff2" as="font" type="font/woff2" crossorigin>'
        for name in FONT_SETS[cfg['fonts']])
    styles = [versioned(root, 'css/flagship.css')] + ([versioned(root, 'css/v3-instruments.css')] if cfg['instruments'] else [])
    scripts = [versioned(root, 'js/flagship.js')] + ([versioned(root, 'js/v3-instruments.js')] if cfg['instruments'] else [])
    share_image = 'og-image.png'
    extra = []
    if route == '':
        extra.append('  <meta name="google-site-verification" content="hkSEmheCsskOZkzci46e88JAhGOCTA2gwxCjX9pZquE" />')
    if route == 'pocketslip/':
        styles.append(versioned(root, 'css/pocketslip-hub.css'))
        scripts.append(versioned(root, 'js/pocketslip-hub.js'))
        share_image = 'assets/apps/pocketslip/pocketslip-share.png'
        extra.append(f'  <meta name="apple-itunes-app" content="app-id={apple_id("pocketslip")}">')
    if kids:
        styles.append(versioned(root, 'css/swirlbud.css'))
        scripts.append(versioned(root, 'js/swirlbud.js'))
    if route == 'swirlbud/':
        share_image = 'assets/swirlbud/swirlbud-share.png'
    body = partial(cfg['tpl'])
    for key, value in (('{{root}}', root), ('{{ps_store}}', esc(PS_STORE)), ('{{sb_store}}', SB_STORE), ('{{fg_store}}', FG_STORE),
                       ('{{faq}}', faq(route) if '{{faq}}' in body else ''),
                       ('{{xray:vellorin}}', xray_fallback('vellorin')), ('{{xray:kestrelby}}', xray_fallback('kestrelby'))):
        body = body.replace(key, value)
    head_links = '\n'.join(f'  <link rel="stylesheet" href="{href}">' for href in styles)
    head_scripts = '\n'.join(f'  <script src="{src}" defer></script>' for src in scripts)
    body_class = f' class="{cfg["body"]}"' if cfg['body'] else ''
    markup = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{text(cfg["title"])}</title>
  <meta name="description" content="{esc(cfg["desc"])}">
  <meta name="theme-color" content="{cfg["theme"]}">
{chr(10).join(extra) + chr(10) if extra else ''}  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Yuza Studios">
  <meta property="og:title" content="{esc(cfg["title"])}">
  <meta property="og:description" content="{esc(cfg["desc"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{versioned(HOST, share_image)}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{versioned(HOST, share_image)}">
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/svg+xml" href="{root}svg/yuza-favicon-tile.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="{root}favicon-32.png">
  <link rel="apple-touch-icon" sizes="180x180" href="{root}apple-touch-icon.png">
{preloads}
{head_links}
{head_scripts}
{schema_block(route)}
</head>
<body{body_class}>
<a class="skip-link" href="#main-content">Skip to content</a>
{flagship_header(route, root, kids)}
<main id="main-content" tabindex="-1">
{body}
</main>
{flagship_footer(root, kids)}
</body>
</html>'''
    write(dest / route / 'index.html', markup, dest)


# ---------------------------------------------------------------------------
# Studio shell (editorial, coming-soon stubs, Pocketslip guides, 404)
# ---------------------------------------------------------------------------
def page(dest, route, title, description, body, *, guide=None):
    url = HOST + route
    header = partial('header')
    if route.rstrip('/') in LAB or route.startswith('swirlbud/'):
        header = re.sub(r' *<a [^>]*data-app-store-link.*?</a>\n', '', header)
    current = '/' + route
    header = re.sub(r'(<a href="' + re.escape(current) + r'")(?= class="nav-link")', r'\1 aria-current="page"', header)
    header = header.replace(f'<a href="{current}">', f'<a href="{current}" aria-current="page">')
    header = header.replace('{{brand}}', lockup('wordmark'))
    extra = ''
    if route == '404.html':
        extra = '<meta name="robots" content="noindex">'
    if route == 'cantotalk/':
        extra = (
            '  <link rel="preload" href="/fonts/plus-jakarta-sans-700.woff2" as="font" type="font/woff2" crossorigin>\n'
            '  <link rel="preload" href="/fonts/plus-jakarta-sans-400.woff2" as="font" type="font/woff2" crossorigin>'
        )
    if guide or route == 'pocketslip/':
        extra = f'<meta name="apple-itunes-app" content="app-id={apple_id("pocketslip")}">'
        body += '\n' + partial('get')
    store = PS_STORE
    if guide:
        schema = json.dumps(guide['schema'], ensure_ascii=False, indent=2).replace('<', '\\u003c')
        extra += f'\n  <script type="application/ld+json">{schema}</script>'
        store = guide['schema']['@graph'][0]['installUrl']
    body_cls = 'has-mobile-get-bar' if 'id="mobileGetBar"' in body else ('studio page-cantotalk' if route == 'cantotalk/' else 'studio')
    markup = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="description" content="{esc(description)}">
  <meta name="theme-color" content="#0B101B">
{extra}
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{HOST}og-image.png?v={asset_hash('og-image.png')}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{HOST}og-image.png?v={asset_hash('og-image.png')}">
  <title>{esc(title)}</title>
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/svg+xml" href="/svg/yuza-favicon-tile.svg">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
  <link rel="stylesheet" href="{versioned('/', 'css/tokens.css')}">
  <link rel="stylesheet" href="{versioned('/', 'css/studio.css')}">
  <script src="{versioned('/', 'js/studio.js')}" defer></script>
</head>
<body class="{body_cls}">
<a class="skip-link" href="#main-content">Skip to content</a>
{header}
<main id="main-content" tabindex="-1">
{body}
</main>
{partial('footer')}
</body>
</html>'''
    markup = markup.replace('{{store}}', esc(store)).replace('{{parents}}', SB_STORE)
    write(dest / ('404.html' if route == '404.html' else route + 'index.html'), markup, dest)


def guide_links(current: str = "") -> str:
    prefix = "../" if current else ""
    links = [
        f'<a href="{prefix}{slug}/">{esc(guide["label"])}<span aria-hidden="true">→</span></a>'
        for slug, guide in GUIDES.items() if slug != current
    ]
    return '<nav class="guide-links" aria-label="Pocketslip guides">\n' + "\n".join(links) + "\n</nav>"


def comparison(rows: list) -> str:
    headings = rows[0]
    cells = "".join(f'<th scope="col">{name}</th>' for name in headings)
    parts = [f'<table><thead><tr>{cells}</tr></thead><tbody>']
    for label, *values in rows[1:]:
        parts.append(f'<tr><th scope="row">{label}</th>')
        for name, value in zip(headings[1:], values):
            parts.append(f'<td><span aria-hidden="true">{name}</span>{value}</td>')
        parts.append('</tr>')
    return "\n".join(parts + ["</tbody></table>"])


def guide_section(section: dict) -> str:
    # Paragraphs, list items, table cells and FAQ answers are local editorial HTML.
    parts = [f'<section><h2>{esc(section["title"])}</h2>']
    for block in section.get("blocks", []):
        if "paragraph" in block:
            parts.append(f'<p>{block["paragraph"]}</p>')
        else:
            tag = block["tag"]
            parts.append(f'<{tag}>')
            parts.extend(f"<li>{item}</li>" for item in block["items"])
            parts.append(f'</{tag}>')
    if "table" in section:
        parts.append(comparison(section["table"]))
    for item in section.get("faq", []):
        parts.append(f'<details><summary>{esc(item["question"])}</summary><p>{item["answer"]}</p></details>')
    return "\n".join(parts + ["</section>"])


LAB_BODY = {
    'cantotalk': '''<p class="lead-copy">Practice everyday Hong Kong Cantonese offline on iPhone and iPad with Jyutping, Traditional Chinese, and on-device speaking practice. Planned for regions outside Mainland China.</p>
    <ul class="lab-points">
      <li>27 guided everyday Hong Kong Cantonese conversations across 6 stages (Cantonese, not Mandarin)</li>
      <li>Jyutping romanization, Traditional Chinese, word-by-word meanings, and spaced flashcard review</li>
      <li>Slow and extra-slow playback powered by the built-in iOS Cantonese (Hong Kong) system voice</li>
      <li>On-device hold-to-record playback so you can hear your own pronunciation offline</li>
      <li>Works offline with no account required (App Store privacy label: Data Not Collected)</li>
    </ul>
    <p class="lab-note">Lesson 1 ("Nice to meet you", 3 turns) is free offline with no account. Optional Full Course monthly or annual subscription unlocks all 27 conversations in-app; local pricing appears on the App Store at launch.</p>
    <!-- LAUNCH-DAY PRICING SWAP: Lesson 1 ("Nice to meet you", 3 turns) is free offline. Optional Full Course subscription: US$4.99/mo (US$1.99 first-month intro for eligible new subscribers) or US$29.99/yr (verify current intro offer in App Store Connect before launch). Subscriptions auto-renew unless canceled at least 24 hours before renewal in Apple Account Settings. App Store shows local currency. Apple's Standard EULA applies. Family Sharing is not included. -->
    <p class="lab-note">Planned for App Store regions outside Mainland China.</p>
    <div class="card-links"><a href="privacy/">CantoTalk Privacy Policy →</a><a href="support/">CantoTalk Support →</a></div>''',
    'littleatlas': '''<div class="card-links"><a href="privacy/">Privacy</a><a href="support/">Support</a></div>''',
    'chromaclear': '''<p class="lead-copy">A bright, satisfying color-matching puzzle game.</p>
    <div class="card-links"><a href="privacy/">Privacy</a><a href="support/">Support</a></div>''',
}
LAB_ICON = {'cantotalk': 'cantotalk', 'littleatlas': 'little-atlas'}


def build(dest):
    for route, cfg in FLAGSHIP.items():
        flagship(dest, route, cfg)
    page(dest, '404.html', 'Page not found | Yuza Studios', 'Page not found.',
         '<article class="reader"><h1>Page not found</h1><a href="/">Visit Yuza Studios →</a></article>')
    for slug, (name, title, desc) in LAB.items():
        icon = ''
        if slug in LAB_ICON:
            icon = (f'\n    <img class="lab-hero-icon" src="/assets/apps/icons/{LAB_ICON[slug]}.webp" width="96" height="96" '
                    f'alt="{esc(name)} app icon">')
        status = 'Coming soon to the App Store' if slug == 'cantotalk' else 'Coming soon'
        body = f"""<section class="hero-stage">
  <div class="hero-bg-plate" aria-hidden="true"></div>
  <div class="hero-bg-scrim" aria-hidden="true"></div>
  <article class="reader card lab-intro">{icon}
    <span class="badge badge-soon">{status}</span>
    <h1>{name}</h1>
    {LAB_BODY[slug]}
  </article>
</section>"""
        page(dest, slug + '/', title, desc, body)
    for route, (title, desc) in EDITORIAL.items():
        article = partial('editorial/' + route.strip('/').replace('/', '-'))
        page(dest, route, title, desc, f'<article class="reader">\n{article}\n</article>')
    for slug, guide in GUIDES.items():
        body = partial('guide').format(
            **{key: esc(guide[key]) for key in ('heading', 'lead', 'cta', 'note')},
            url=esc(guide['schema']['@graph'][0]['installUrl']),
            sections='\n'.join(guide_section(s) for s in guide['sections']),
            links=guide_links(slug))
        page(dest, f'pocketslip/{slug}/', guide['title'], guide['description'], body, guide=guide)

    routes = ['', 'privacy/', 'support/']
    for slug in ('forge', 'cantotalk', 'littleatlas', 'pocketslip', 'receiptly', 'chromaclear', 'swirlbud'):
        routes.extend(slug + '/' + sub for sub in ('', 'privacy/', 'support/'))
    routes.extend(f'pocketslip/{slug}/' for slug in GUIDES)
    routes.extend(FORGE_ROUTES[1:])
    entries = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path in routes:
        if path == '':
            modified = HOME_DATE
        elif path in (*FORGE_ROUTES, 'forge/privacy/'):
            modified = FORGE_LAUNCH_DATE
        elif path in ('littleatlas/', 'swirlbud/', 'swirlbud/privacy/'):
            modified = SB_WORDING_DATE
        elif path.startswith('receiptly/'):
            modified = '2026-10-15'
        elif path in ('pocketslip/', 'pocketslip/holiday-return-tracker/', 'pocketslip/send-gift-receipt-without-price/'):
            modified = '2026-12-23'
        elif path == 'pocketslip/tax-receipt-csv-export/':
            modified = '2026-12-24'
        elif path in V3_ROUTES or path.startswith('pocketslip/') and path not in ('pocketslip/privacy/', 'pocketslip/support/'):
            modified = V3_LASTMOD
        else:
            modified = '2026-12-19'
        if path in ('pocketslip/privacy/', 'receiptly/privacy/'):
            modified = PS_PRIVACY_DATE
        elif path in ('privacy/', 'swirlbud/privacy/'):
            modified = PRIVACY_WORDS_DATE
        entries.append(f'  <url><loc>{HOST}{path}</loc><lastmod>{modified}</lastmod></url>')
    write(dest / 'sitemap.xml', '\n'.join(entries + ['</urlset>']))


if __name__ == '__main__':
    build(ROOT)
