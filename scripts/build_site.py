#!/usr/bin/env python3
"""Render Yuza Studios pages. The OAuth routes and their dependencies stay read-only."""
import json
import re
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOST = 'https://yuzastudios.com/'
GUIDES = json.loads((ROOT / 'data/pocketslip-guides.json').read_text())
EDITORIAL = json.loads((ROOT / 'data/editorial.json').read_text())
APPS = {a['slug']: a for a in json.loads((ROOT / 'data/apps.json').read_text())['apps']}
LAB = {
    'forge': ('Forge Strength', 'Plan strength workouts and log sets on iPhone and Apple Watch.'),
    'cantotalk': ('CantoTalk', 'Practice everyday Hong Kong Cantonese on iPhone and iPad. Planned for regions outside mainland China.'),
    'littleatlas': ('Little Atlas', 'Find family-friendly places, playgrounds and nursing rooms wherever you are.'),
    'chromaclear': ('ChromaClear', 'A bright, satisfying color-matching puzzle game.'),
}


def partial(name):
    return (ROOT / 'templates' / (name + '.inc')).read_text().strip()


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + '\n', encoding='utf-8')


def apple_id(slug):
    app = APPS[slug]
    if not app['live'] or not app['appleId']:
        raise ValueError(f'Cannot link an unpublished app: {slug}')
    return app['appleId']


def page(dest, route, title, description, body, *, guide=None):
    url = HOST + route
    header = partial('header')
    if route.rstrip('/') in LAB or route.startswith('swirlbud/'):
        header = re.sub(r' *<a [^>]*data-app-store-link.*?</a>\n', '', header)
    current = '/' + route
    header = re.sub(r'(<a href="' + re.escape(current) + r'")(?= class="nav-link")', r'\1 aria-current="page"', header)
    header = header.replace(f'<a href="{current}">', f'<a href="{current}" aria-current="page">')
    brand = (ROOT / 'svg/yuza-lockup-dark.svg').read_text().strip()
    brand = re.sub(r'^<svg[^>]*>', '<svg viewBox="0 0 1260 512" aria-hidden="true"><g id="wordmark">', brand).replace('</svg>', '</g></svg>')
    header = header.replace('{{brand}}', brand)
    extra = ''
    if route == '':
        extra = '<meta name="google-site-verification" content="hkSEmheCsskOZkzci46e88JAhGOCTA2gwxCjX9pZquE" />'
    if route == '404.html':
        extra = '<meta name="robots" content="noindex">'
    if guide or route == 'pocketslip/':
        extra = f'<meta name="apple-itunes-app" content="app-id={apple_id("pocketslip")}">'
        body += '\n' + partial('get')
    store = f'https://apps.apple.com/app/apple-store/id{apple_id("pocketslip")}?pt=119193405&ct=yuzastudios-web&mt=8'
    if guide:
        schema = json.dumps(guide['schema'], ensure_ascii=False, indent=2).replace('<', '\\u003c')
        extra += f'\n  <script type="application/ld+json">{schema}</script>'
        store = guide['schema']['@graph'][0]['installUrl']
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
  <meta property="og:image" content="{HOST}og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{HOST}og-image.png">
  <title>{esc(title)}</title>
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/svg+xml" href="/svg/yuza-favicon-tile.svg">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
  <link rel="stylesheet" href="/css/tokens.css">
  <link rel="stylesheet" href="/css/studio.css">
  <script src="/js/studio.js" defer></script>
</head>
<body class="{'has-mobile-get-bar' if 'id="mobileGetBar"' in body else 'studio'}">
<a class="skip-link" href="#main-content">Skip to content</a>
{header}
<main id="main-content" tabindex="-1">
{body}
</main>
{partial('footer')}
</body>
</html>'''
    parents = f'https://apps.apple.com/app/id{apple_id("swirlbud")}'
    markup = markup.replace('{{store}}', esc(store)).replace('{{parents}}', parents)
    write(dest / ('404.html' if route == '404.html' else route + 'index.html'), markup)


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


def product():
    # Stack all four notes in one grid cell to reserve the longest note's height.
    body = partial('pocketslip')
    notes = []
    for key, selected, title, desc in re.findall(r'data-feat="(.*?)".*?aria-selected="(.*?)".*?class="feat-tab-title">(.*?)</span>.*?class="feat-tab-desc">(.*?)</span>', body, re.S):
        active = ' class="active"' if selected == 'true' else ''
        notes.append(f'<span id="note-{key}"{active}><strong>{title}:</strong> {desc}</span>')
    return body.replace('{{notes}}', ''.join(notes))


def build(dest):
    page(dest, '', 'Quiet, private iOS apps | Yuza Studios',
         'Explore Pocketslip for iPhone receipts and Swirlbud for family coloring pages. No accounts or ad tracking.', partial('home'))
    page(dest, 'pocketslip/', 'Pocketslip: Private iPhone Receipt Scanner | Yuza Studios',
         'Scan receipts, import PDFs, sync Outlook and track returns on iPhone. Free CSV and summary PDF exports. No bank login.', product())
    page(dest, 'swirlbud/', 'Swirlbud: Family coloring pages | Yuza Studios',
         'A guide for parents on iPhone and iPad. Turn family photos into coloring pages offline with Swirlbud.', partial('swirlbud'))
    page(dest, '404.html', 'Page not found | Yuza Studios', 'Page not found.',
         '<article class="reader"><h1>Page not found</h1><a href="/">Visit Yuza Studios →</a></article>')
    for slug, (name, desc) in LAB.items():
        body = f"""<section class="hero-stage">
  <div class="hero-bg-plate" aria-hidden="true"></div>
  <div class="hero-bg-scrim" aria-hidden="true"></div>
  <article class="reader card lab-intro">
    <span class="badge badge-soon">Coming soon</span>
    <h1>{name}</h1><p class="lead-copy">{desc}</p>
    <div class="card-links"><a href="privacy/">Privacy</a><a href="support/">Support</a></div>
  </article>
</section>"""
        page(dest, slug + '/', name + ' | Coming soon from Yuza Studios', desc, body)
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
    entries = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path in routes:
        modified = '2026-10-15' if path.startswith('receiptly/') else '2026-12-19'
        entries.append(f'  <url><loc>{HOST}{path}</loc><lastmod>{modified}</lastmod></url>')
    write(dest / 'sitemap.xml', '\n'.join(entries + ['</urlset>']))


if __name__ == '__main__':
    build(ROOT)
