#!/usr/bin/env python3
"""Check the committed Yuza Studios site against the generator and the legal constraints."""

from __future__ import annotations

import hashlib
import html
import importlib.util
import json
import re
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
FLAGSHIP = {
    "index.html": ("Organization", "Yuza Studios", "#05070B"),
    "pocketslip/index.html": ("SoftwareApplication", "Pocketslip", "#05070B"),
    "swirlbud/index.html": ("SoftwareApplication", "Swirlbud", "#FAF6EE"),
    "forge/index.html": ("MobileApplication", "Forge Strength", "#090B0A"),
    "forge/offline-workout-tracker/index.html": ("MobileApplication", "Forge Strength", "#090B0A"),
    "forge/free-apple-watch-workout-tracker/index.html": ("MobileApplication", "Forge Strength", "#090B0A"),
}
# Flagship pages that mount the v3 interactive instruments (js/v3-instruments.js + css/v3-instruments.css).
INSTRUMENTED = {"index.html", "pocketslip/index.html", "swirlbud/index.html", "forge/index.html"}
# Live Forge Strength 1.3.1 pages (hub + 2 guides).
FORGE_PAGES = ("forge/index.html", "forge/offline-workout-tracker/index.html", "forge/free-apple-watch-workout-tracker/index.html")
FORGE_STORE = "https://apps.apple.com/app/id6816285160"
SWIRLBUD_STORE = "https://apps.apple.com/app/id6820383163"
FORGE_BANNED = re.compile(
    r"\b(?:AI|Smart|Algorithm|Coach|Ready|Readiness|HRV|Epley|Rogue|Eleiko|Garmin|Whoop|freeweek)\b|recovery score|"
    r"Progression Advisor|Live Activit|Plate Sleeve|Muscle Map|PR Share|iPhone Duo|\$1\.99|\$2\.50|\$19\.99|\b1\.4\b",
    re.IGNORECASE,
)
POCKETSLIP_BANNED = ("Core Data", "native AI", "100% free", "Most receipt apps", "Pocketslip works on Android", "Google Play")
CANTOTALK_BANNED = re.compile(
    r"native speaker|real speaker|recorded in Hong Kong|studio recording|\bAI\b|live partner|\bDuo\b|14\.99", re.IGNORECASE)
LOCALE_BANNED = re.compile(r"\bCanadian\b|Built in Canada|CA\$|\bCAD\b|YuZa")


def strip_comments(markup: str) -> str:
    """Launch-day swap comments may hold future store links and prices; visible markup may not."""
    return re.sub(r"<!--.*?-->", "", markup, flags=re.S)


def visible_text(markup: str) -> str:
    body = re.sub(r"<(script|style)\b.*?</\1>", " ", strip_comments(markup), flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body)))
GUIDE_CAMPAIGNS = {
    "pocketslip/private-receipt-scanner/index.html": "seo-private-scanner",
    "pocketslip/holiday-return-tracker/index.html": "seo-return-tracker",
    "pocketslip/send-gift-receipt-without-price/index.html": "seo-gift-receipt",
    "pocketslip/tax-receipt-csv-export/index.html": "seo-tax-csv-export",
    "pocketslip/offline-receipt-scanner-no-subscription/index.html": "seo-offline-no-sub",
    "pocketslip/expensify-dext-alternative-iphone/index.html": "seo-expensify-dext-alt",
}


def fail(message: str) -> None:
    ERRORS.append(message)


def load_builder():
    path = ROOT / "scripts" / "build_site.py"
    spec = importlib.util.spec_from_file_location("build_site", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load build_site.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rel_luminance(hex_color: str) -> float:
    hex_color = hex_color.lstrip("#")
    channels = [int(hex_color[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = []
    for channel in channels:
        if channel <= 0.04045:
            linear.append(channel / 12.92)
        else:
            linear.append(((channel + 0.055) / 1.055) ** 2.4)
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a: str, b: str) -> float:
    left, right = rel_luminance(a), rel_luminance(b)
    lighter, darker = max(left, right), min(left, right)
    return (lighter + 0.05) / (darker + 0.05)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.h1 = 0
        self.main = False
        self.skip = False
        self.lang = False
        self.script_srcs: list[str | None] = []
        self.inline_scripts: list[str] = []
        self.schemas: list[str] = []
        self._is_schema = False
        self._in_inline_script = False
        self._script_buf: list[str] = []
        self.iframes = 0
        self.imgs_missing_alt: list[str] = []
        self.imgs: list[dict[str, str | None]] = []
        self.svgs: list[dict[str, str | None]] = []
        self.hrefs: list[str] = []
        self.css: list[str] = []
        self.icon_links: list[str] = []
        self.preload_assets: list[str] = []
        self.data_art_urls: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: value for key, value in attrs}
        if tag == "html" and data.get("lang") == "en":
            self.lang = True
        if tag == "h1":
            self.h1 += 1
        if tag == "main":
            self.main = True
        if tag == "script":
            src = data.get("src")
            self.script_srcs.append(src)
            if src is None:
                self._is_schema = data.get("type") == "application/ld+json"
                self._in_inline_script = True
                self._script_buf = []
        if tag == "iframe":
            self.iframes += 1
        if tag == "img":
            self.imgs.append(data)
            if "alt" not in data:
                self.imgs_missing_alt.append(str(data.get("src")))
        if tag == "a" and data.get("href"):
            self.hrefs.append(data["href"])
            classes = data.get("class") or ""
            if set(classes.split()) & {"skip", "skip-link"}:
                self.skip = True
        for k, v in attrs:
            if k.startswith("data-art-") and k != "data-art-key" and v:
                self.data_art_urls.append(v)
        if tag == "svg":
            self.svgs.append(data)
        if tag == "link" and data.get("rel") == "stylesheet" and data.get("href"):
            self.css.append(data["href"])
        if tag == "link" and data.get("rel") in ("icon", "apple-touch-icon", "shortcut icon") and data.get("href"):
            self.icon_links.append(data["href"])
        if tag == "link" and data.get("rel") == "preload" and data.get("as") in ("style", "script", "image") and data.get("href"):
            self.preload_assets.append(data["href"])

    def handle_endtag(self, tag: str) -> None:
        if tag == "script" and self._in_inline_script:
            scripts = self.schemas if self._is_schema else self.inline_scripts
            scripts.append("".join(self._script_buf))
            self._in_inline_script = False
            self._script_buf = []

    def handle_data(self, data: str) -> None:
        if self._in_inline_script:
            self._script_buf.append(data)


def resolve_href(page: Path, href: str, root: Path) -> Path | None:
    raw = href.split("#", 1)[0].split("?", 1)[0]
    if raw.startswith("https://yuzastudios.com/"):
        raw = raw[len("https://yuzastudios.com"):]
    if raw == "" or raw.startswith(("mailto:", "http://", "https://")):
        return None
    if raw.startswith("/"):
        target = (root / raw.lstrip("/")).resolve()
    else:
        target = (page.parent / raw).resolve()
    try:
        target.relative_to(root.resolve())
    except ValueError:
        fail(f"{page.relative_to(root)} links outside the site: {href}")
        return None
    if raw.endswith("/") or (target.exists() and target.is_dir()):
        target = target / "index.html"
    return target


def css_variables(css: str) -> dict[str, str]:
    root = re.search(r":root \{([^}]+)\}", css)
    if not root:
        fail("CSS is missing :root color tokens")
        return {}
    if re.search(r"@media \(prefers-color-scheme: dark\) \{\s*:root \{", css):
        fail("CSS still overrides the navy palette for a second color scheme")
    if re.search(r'data-theme=', css):
        fail("CSS still switches background themes")
    return dict(re.findall(r"(--[a-z0-9-]+):\s*(#[0-9a-fA-F]{6})", root.group(1)))


def check_contrast(css: str) -> None:
    tokens = css_variables(css)
    required = {
        "--bg": "#0e1420",
        "--surface": "#161d2b",
        "--section": "#12192a",
        "--ink": "#f4f7fb",
        "--muted": "#c5d0e0",
        "--accent": "#f5b82e",
        "--focus": "#9dccff",
    }
    for key, value in required.items():
        if tokens.get(key, "").lower() != value:
            fail(f"{key} is {tokens.get(key)}, expected {value}")
    pairs = [
        ("--ink", "--bg", 4.5),
        ("--ink", "--surface", 4.5),
        ("--ink", "--section", 4.5),
        ("--muted", "--bg", 4.5),
        ("--muted", "--surface", 4.5),
        ("--muted", "--section", 4.5),
        ("--accent", "--bg", 4.5),
        ("--accent", "--surface", 4.5),
        ("--accent", "--section", 4.5),
        ("--focus", "--bg", 3.0),
        ("--focus", "--surface", 3.0),
        ("--focus", "--section", 3.0),
    ]
    for fg, bg, minimum in pairs:
        if fg not in tokens or bg not in tokens:
            fail(f"missing token {fg} or {bg}")
            continue
        ratio = contrast(tokens[fg], tokens[bg])
        if ratio < minimum:
            fail(f"{fg} on {bg} contrast {ratio:.2f} < {minimum}")
    for name in ("--forge", "--canto", "--atlas", "--receipt", "--chroma"):
        if name not in tokens:
            fail(f"missing mark color {name}")
            continue
        ratio = contrast("#ffffff", tokens[name])
        if ratio < 4.5:
            fail(f"white on {name} contrast {ratio:.2f} < 4.5")
    if "#f7f4ee" not in css:
        fail("Forge marketing plates are no longer the light plate")


def check_generated(module) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)
        module.build(dest)
        for path in sorted(p for p in dest.rglob("*") if p.is_file()):
            rel = path.relative_to(dest)
            committed = ROOT / rel
            if not committed.exists():
                fail(f"generator output missing from repo: {rel}")
                continue
            if path.read_bytes() != committed.read_bytes():
                fail(f"committed file differs from generator: {rel}")


def check_pages() -> list[Path]:
    slugs = ["forge", "cantotalk", "littleatlas", "pocketslip", "receiptly", "chromaclear", "swirlbud"]
    expected = [
        ROOT / "index.html",
        ROOT / "404.html",
        ROOT / "privacy" / "index.html",
        ROOT / "support" / "index.html",
        ROOT / "CNAME",
        ROOT / "css" / "site.css",
        ROOT / "favicon.ico", ROOT / "llms.txt", ROOT / "css/tokens.css", ROOT / "css/studio.css",
        ROOT / "favicon-16.png",
        ROOT / "favicon-32.png",
        ROOT / "favicon-48.png",
        ROOT / "apple-touch-icon.png",
        ROOT / "og-image.png",
        ROOT / "svg" / "yuza-lockup-light.svg",
        ROOT / "svg" / "yuza-lockup-dark.svg",
        ROOT / "svg" / "yuza-favicon-tile.svg",
        ROOT / ".nojekyll",
        ROOT / "robots.txt",
        ROOT / "sitemap.xml",
        ROOT / ".github" / "workflows" / "pages.yml",
    ]
    expected.extend(ROOT / rel for rel in GUIDE_CAMPAIGNS)
    expected.extend(ROOT / rel for rel in FORGE_PAGES[1:])
    for slug in slugs:
        expected.append(ROOT / slug / "index.html")
        expected.append(ROOT / slug / "privacy" / "index.html")
        expected.append(ROOT / slug / "support" / "index.html")
    pages = []
    for path in expected:
        if not path.exists():
            fail(f"missing {path.relative_to(ROOT)}")
        elif path.suffix == ".html":
            pages.append(path)
    return pages


def check_html(pages: list[Path]) -> None:
    for page in pages:
        text = page.read_text(encoding="utf-8")
        rel = str(page.relative_to(ROOT))
        lowered = text.lower()
        if "<!doctype html>" not in lowered:
            fail(f"{rel} missing doctype")
        if 'charset="utf-8"' not in lowered:
            fail(f"{rel} missing charset")
        if 'name="viewport"' not in lowered:
            fail(f"{rel} missing viewport")
        if re.search(r"\bclam\b", text, re.IGNORECASE):
            fail(f"{rel} still mentions Clam")
        if "clam.app" in lowered or "clamstudio" in lowered:
            fail(f"{rel} still uses the old brand contact")
        if re.search(
            r"gtag|google-analytics|googletagmanager|facebook\.net|cookieconsent|document\.cookie",
            lowered,
        ):
            fail(f"{rel} includes a tracker")
        parser = PageParser()
        parser.feed(text)
        if not parser.lang:
            fail(f"{rel} missing lang=en")
        if parser.h1 != 1:
            fail(f"{rel} has {parser.h1} h1 elements")
        if not parser.main:
            fail(f"{rel} missing main")
        if not parser.skip:
            fail(f"{rel} missing skip link")
        if parser.iframes:
            fail(f"{rel} has an iframe")
        ext_scripts = [s for s in parser.script_srcs if s is not None]
        inline_count = len(parser.inline_scripts)
        if rel in GUIDE_CAMPAIGNS:
            check_guide(rel, text, parser)
        elif rel in FLAGSHIP:
            check_flagship_schema(rel, text, parser)
        elif parser.schemas:
            fail(f"{rel} unexpected inline JSON-LD")
        legacy = rel.startswith("receiptly/")
        expected_js = ["js/site.js" if legacy else "js/studio.js"]
        if rel in FLAGSHIP:
            expected_js = ["js/flagship.js"] + (["js/v3-instruments.js"] if rel in INSTRUMENTED else [])
            if rel == "pocketslip/index.html":
                expected_js.append("js/pocketslip-hub.js")
            if rel == "swirlbud/index.html":
                expected_js.append("js/swirlbud.js")
        if len(ext_scripts) != len(expected_js) or not all(s.split("?", 1)[0].endswith(e) for s, e in zip(ext_scripts, expected_js)):
            fail(f"{rel} must load only {expected_js}, found {parser.script_srcs}")
        else:
            for src in ext_scripts:
                if src.startswith(("http://", "https://", "//")):
                    fail(f"{rel} loads a remote script")
                    continue
                script_target = resolve_href(page, src, ROOT)
                if script_target is None or not script_target.exists():
                    fail(f"{rel} missing local script {src}")
                elif not legacy:
                    m_ver = re.search(r"\?v=([0-9a-f]{8})$", src)
                    expected_hash = hashlib.sha256(script_target.read_bytes()).hexdigest()[:8]
                    if not m_ver or m_ver.group(1) != expected_hash:
                        fail(f"{rel} local script {src} missing matching ?v={expected_hash}")
        if rel == "receiptly/index.html":
            if inline_count != 1 or len(parser.inline_scripts) != 1:
                fail(f"{rel} must have exactly one inline ct/banner script, found {inline_count}")
            else:
                inline_js = parser.inline_scripts[0]
                for need in (
                    "URLSearchParams",
                    "/^[a-z0-9-]{2,40}$/",
                    "id6820168505?pt=119193405&ct=",
                    "data-app-store-link",
                    ".install-banner-close",
                ):
                    if need not in inline_js:
                        fail(f"{rel} inline script missing {need}")
                for banned in (
                    "document.cookie",
                    "localStorage",
                    "sessionStorage",
                    "indexedDB",
                    "sendBeacon",
                    "fetch(",
                    "XMLHttpRequest",
                    "fbq",
                    "gtag",
                    "location.replace",
                    "location.assign",
                    "location.href",
                    "window.open",
                ):
                    if banned in inline_js:
                        fail(f"{rel} inline script contains banned API {banned}")
        elif inline_count:
            fail(f"{rel} must not contain inline scripts, found {inline_count}")
        if parser.imgs_missing_alt:
            fail(f"{rel} images missing alt")
        for img in parser.imgs:
            src = img.get("src") or ""
            if src.startswith(("http://", "https://", "//")):
                fail(f"{rel} remote image {src}")
            if not img.get("width") or not img.get("height"):
                fail(f"{rel} image missing width or height: {src}")
            target = resolve_href(page, src, ROOT)
            if target is not None and not target.exists():
                fail(f"{rel} missing image {src}")
            elif not legacy and target is not None:
                m_ver = re.search(r"\?v=([0-9a-f]{8})$", src)
                expected_hash = hashlib.sha256(target.read_bytes()).hexdigest()[:8]
                if not m_ver or m_ver.group(1) != expected_hash:
                    fail(f"{rel} local image {src} missing matching ?v={expected_hash}")
            src_path = src.split("?", 1)[0]
            if "/icons/" not in src_path and "download-on-the-app-store" not in src_path and "yuza-lockup" not in src_path and src_path and src_path not in ("/assets/studio/pocketslip.webp", "../assets/studio/pocketslip.webp"):
                alt = (img.get("alt") or "").strip()
                if len(alt) < 12:
                    fail(f"{rel} screenshot alt is too short: {src}")
        if not legacy:
            support = "https://yuzastudios.com/support/" if rel in FLAGSHIP else "/support/"
            wordmark = "wordmark-paper" if rel == "swirlbud/index.html" else "wordmark"
            theme = FLAGSHIP[rel][2] if rel in FLAGSHIP else "#0B101B"
            def _ver(prefix: str, asset_rel: str) -> str:
                digest = hashlib.sha256((ROOT / asset_rel).read_bytes()).hexdigest()[:8]
                return f"{prefix}{asset_rel}?v={digest}"
            styles = [_ver("/", "css/tokens.css"), _ver("/", "css/studio.css")]
            if rel in FLAGSHIP:
                prefix = "./" if rel == "index.html" else "../" * rel.count("/")
                styles = [_ver(prefix, "css/flagship.css")] + ([_ver(prefix, "css/v3-instruments.css")] if rel in INSTRUMENTED else [])
                if rel == "pocketslip/index.html":
                    styles.append(_ver(prefix, "css/pocketslip-hub.css"))
                if rel == "swirlbud/index.html":
                    styles.append(_ver(prefix, "css/swirlbud.css"))
            for required in ("No tracking cookies, ad pixels, or cross-site trackers.",
                             "Cookieless site analytics via Cloudflare.",
                             "<div>© 2026 Yuza Studios.</div>",
                             f'href="{support}"', f'id="{wordmark}"', 'href="#main-content"',
                             f'name="theme-color" content="{theme}"'):
                if required not in text:
                    fail(f"{rel} missing {required}")
            if parser.css != styles or text.count('class="social-btn"') != 5:
                fail(f"{rel} shared assets or footer missing")
            for asset_ref in parser.css + parser.icon_links + parser.preload_assets + parser.data_art_urls:
                if asset_ref.startswith(("http://", "https://", "//")):
                    fail(f"{rel} remote asset {asset_ref}")
                    continue
                asset_target = resolve_href(page, asset_ref, ROOT)
                if asset_target is None or not asset_target.exists():
                    fail(f"{rel} missing local asset {asset_ref}")
                else:
                    m_ver = re.search(r"\?v=([0-9a-f]{8})$", asset_ref)
                    expected_hash = hashlib.sha256(asset_target.read_bytes()).hexdigest()[:8]
                    if not m_ver or m_ver.group(1) != expected_hash:
                        fail(f"{rel} local asset {asset_ref} missing matching ?v={expected_hash}")
            for svg in parser.svgs:
                sw, sh = svg.get("width") or "", svg.get("height") or ""
                if not re.fullmatch(r"\d+(?:\.\d+)?", sw) or not re.fullmatch(r"\d+(?:\.\d+)?", sh):
                    fail(f"{rel} inline <svg> missing explicit numeric width/height: {svg}")
            if re.search(r'YuZa Studio\b|\+1 587|proto-tab|data-nav-view|\{\{|Calgary|\bLLC\b|®', text):
                fail(f"{rel} stale brand, contact or prototype content")
            if LOCALE_BANNED.search(visible_text(text)):
                fail(f"{rel} non-global locale or legacy YuZa brand string")
            if "<!--" in text:
                fail(f"{rel} built HTML must not contain HTML comments")
            loc_check_text = text
            if rel in ("pocketslip/privacy/index.html", "cantotalk/privacy/index.html"):
                # Neutral global user-rights statute example ("Canada's PIPEDA"), not founder location.
                loc_check_text = re.sub(r"Canada['’]s PIPEDA", "", loc_check_text)
            if re.search(r"Alberta, Canada|\b(?:Alberta|Edmonton|Calgary|Canada|Canadian)\b", loc_check_text, re.I):
                fail(f"{rel} contains banned geographic location string")
            seller_allowed = rel in ("privacy/index.html", "pocketslip/privacy/index.html") or rel.endswith("support/index.html")
            if not seller_allowed and re.search(r"Clay Cavanagh|\bClay\b", text, re.I):
                fail(f"{rel} contains founder personal name outside permitted legal/support pages")
            if rel == "privacy/index.html" and "These policies are provided by Clay Cavanagh, operating as Yuza Studios (the developer listed on the App Store), who as owner is also in charge of protecting personal information." not in text:
                fail(f"{rel} missing trimmed App Store seller attribution line")
        og_path = {"pocketslip/index.html": "assets/apps/pocketslip/pocketslip-share.png",
                   "swirlbud/index.html": "assets/swirlbud/swirlbud-share.png"}.get(rel, "og-image.png")
        og_hash = hashlib.sha256((ROOT / og_path).read_bytes()).hexdigest()[:8]
        expected_og = "https://yuzastudios.com/og-image.png" if legacy else f"https://yuzastudios.com/{og_path}?v={og_hash}"
        if rel == "pocketslip/index.html" and f'name="twitter:image" content="{expected_og}"' not in text:
            fail(f"{rel} missing twitter:image {expected_og}")
        if f'property="og:image" content="{expected_og}"' not in text:
            fail(f"{rel} missing og:image {expected_og}")
        if 'name="twitter:card" content="summary_large_image"' not in text:
            fail(f"{rel} missing twitter card")
        if "support@yuzastudios.com" not in text:
            fail(f"{rel} missing support email")
        for link in parser.hrefs:
            if link.lower().startswith("javascript:"):
                fail(f"{rel} has a javascript link")
            target = resolve_href(page, link, ROOT)
            if target is not None and not target.exists():
                fail(f"{rel} broken link {link} -> {target}")
        for link in parser.css:
            target = resolve_href(page, link, ROOT)
            if target is None or not target.exists():
                fail(f"{rel} missing stylesheet {link}")


def check_legal() -> None:
    forge = (ROOT / "forge" / "privacy" / "index.html").read_text(encoding="utf-8")
    canto = (ROOT / "cantotalk" / "privacy" / "index.html").read_text(encoding="utf-8")
    atlas = (ROOT / "littleatlas" / "privacy" / "index.html").read_text(encoding="utf-8")
    receipt = (ROOT / "receiptly" / "privacy" / "index.html").read_text(encoding="utf-8")
    pocketslip_priv = (ROOT / "pocketslip" / "privacy" / "index.html").read_text(encoding="utf-8")
    chroma = (ROOT / "chromaclear" / "privacy" / "index.html").read_text(encoding="utf-8")
    support = (ROOT / "support" / "index.html").read_text(encoding="utf-8")

    forge_bits = [
        "Effective date:</strong> 31 December 2026",
        "Workout plans, set logs, drafts, equipment preferences and weekly goals",
        "Optional JSON backups you export yourself (unencrypted — store them privately)",
        "sync plan <em>templates</em> only — not set logs or sensor readings",
        "auto-renewable subscriptions (Forge Plus Monthly, and Forge Plus Yearly with a 7-day free trial where available for eligible new subscribers)",
        "before the end of the current period or any free trial in Apple Account Settings",
        "Forge Plus Lifetime; Family Sharing is not included",
        "All purchases and subscriptions are processed and managed by Apple through the App Store.",
        "Apple’s StoreKit",
        "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/",
        "does not use advertising identifiers",
        "Forge is not directed at children under 13.",
        '<p>Where the law requires it, Forge Strength asks Apple for your age group, such as "under 13" or "18 or over". It does not get your birth date. Forge Strength does not store the answer or send it to us, and the app works the same for everyone.</p>',
        'See our <a href="/privacy/">Yuza Studios Privacy Policy</a> for how we handle support emails and your deletion rights.',
        "Apple Health records remain under your control",
        "Yuza Studios",
    ]
    canto_bits = [
        "Effective date:</strong> 30 October 2026",
        "practice everyday Hong Kong Cantonese",
        "AVSpeechSynthesizer",
        "AVAudioRecorder",
        "CantoTalk is not directed at children.",
        "Apple processes the payment.",
        "auto-renewing subscriptions",
        "CantoTalk subscriptions are not shared through Family Sharing.",
        "upload progress or recordings",
    ]
    receipt_bits = [
        # Pocketslip web privacy policy, 1 January 2027 (Google Workspace disclosures).
        "Effective date:</strong> 1 January 2027",
        "one-way code made from each email it saves or skips. For a saved receipt, the code is part of the receipt details, so it syncs with them if you turn on iCloud sync.",
        "Pocketslip then deletes that account's stored Keychain tokens from your iPhone and asks Google to revoke Pocketslip's access via <code>https://oauth2.googleapis.com/revoke</code>.",
        "Pocketslip also keeps the one-way codes in a list on your iPhone. Deleting a single receipt leaves its code there, so the same email isn't imported again. Disconnecting a Gmail account clears its codes from the list, and Settings › Delete all receipts clears the whole list. If Gmail is still connected, the next check can then import recent receipts again, so disconnect Gmail first if you don't want that.",
        '(see <a href="#deleting-your-data">Deleting your data</a>).</p><p>',
        '(see <a href="#deleting-your-data">Deleting your data</a>).</li>',
        '<h2 id="deleting-your-data" style="scroll-margin-top:',  # Keeps the heading below the fixed top bar.
        "Pocketslip (formerly called Receiptly) is published by YuZa Studio, the studio name of Clay Cavanagh (the App Store seller).",
        "Pocketslip reads your receipts <strong>on your iPhone</strong>.",
        "Pocketslip Pro subscriptions and Lifetime purchases are not shared through Family Sharing.",
        "Apart from optional iCloud sync and any optional on-device email account you choose to connect (Gmail or Outlook), described below, Pocketslip makes no network requests of its own.",
        "The use of raw or derived user data received from Workspace APIs will adhere to the Google API Services User Data Policy (<a href=\"https://developers.google.com/terms/api-services-user-data-policy\">https://developers.google.com/terms/api-services-user-data-policy</a>), including the Limited Use requirements.",
        "Raw, derived, or aggregated/anonymized Google user data is never used for targeted advertising, lending, or creditworthiness, is never transferred to any third-party AI or ML service, and is never used to develop, improve, or train generalized AI or ML models.",
        "receipt pictures made from emails stay out of iCloud sync and iCloud Backup.",
        "If you connect an optional Gmail or Outlook account, your iPhone communicates directly with Google or Microsoft under their respective privacy policies, with zero YuZa Studio servers in between.",
        "The Write a review link in Settings opens Pocketslip's page in the App Store",
        "reportaproblem.apple.com (<a href=\"https://reportaproblem.apple.com/\">https://reportaproblem.apple.com/</a>).",
    ]
    atlas_bits = [
        "Effective date:</strong> 7 October 2026",
        "nursing-room listings. Catalog data and photos ship inside the app.",
        "Core Location (while in use)",
        "Apple Maps or Google Maps",
        "The app is not designed to collect data from children.",
        "Always verify before visiting.",
    ]
    for label, text, bits in (
        ("forge", forge, forge_bits),
        ("cantotalk", canto, canto_bits),
        ("littleatlas", atlas, atlas_bits),
        ("receiptly", receipt, receipt_bits),
        ("pocketslip", pocketslip_priv, [b.replace("YuZa Studio", "Yuza Studios") for b in receipt_bits]),
    ):
        for bit in bits:
            if bit not in text:
                fail(f"{label} privacy missing ported text: {bit}")

    for label, spath in (
        ("receiptly", ROOT / "receiptly" / "support" / "index.html"),
        ("pocketslip", ROOT / "pocketslip" / "support" / "index.html"),
    ):
        rsupport = spath.read_text(encoding="utf-8")
        for bit in (
            "<h1>Pocketslip — Support</h1>",
            "Pocketslip was previously called Receiptly. It's the same app from the same studio.",
            "Support for Pocketslip (formerly Receiptly). Email support@yuzastudios.com.",
            '<a href="../privacy/">Pocketslip privacy</a>',
        ):
            if bit not in rsupport:
                fail(f"{label} support missing Pocketslip 1.1 text: {bit}")
    if "processed by Apple" in atlas or "in-app purchase" in atlas.lower():
        fail("Little Atlas privacy gained purchase language")
    seller_lines = ("Pocketslip (formerly called Receiptly) is published by YuZa Studio, the studio name of Clay Cavanagh (the App Store seller).",)
    for label, text in (("receiptly", receipt), ("pocketslip", pocketslip_priv), ("cantotalk", canto)):
        for line in seller_lines:
            text = text.split("<footer")[0].replace(line, "").replace(line.replace("YuZa Studio", "Yuza Studios"), "")
        for bad in ("has not been published", "14.99", "Clay Cavanagh", "clam.app", "[CONFIRM", "governing law", "+1 587"):
            if bad in text:
                fail(f"{label} privacy must not contain: {bad}")
    for label, text in (("chromaclear", chroma),):
        if "has not been published" not in text or "does not describe" not in text:
            fail(f"{label} privacy should say a policy has not been published")
        if "processed by Apple" in text or "we do not collect" in text.lower():
            fail(f"{label} privacy invents a data-practice claim")
    support_bits = [
        "support@yuzastudios.com",
        "This is the public support address for all Yuza Studios apps.",
        "Please name the app in the subject line so we can help faster.",
        "For privacy questions, email the address above and name the app in the subject line.",
        "Forge Strength privacy",
        "Little Atlas privacy",
        "CantoTalk privacy",
        "Pocketslip privacy",
        "ChromaClear privacy",
    ]
    for bit in support_bits:
        if bit not in support:
            fail(f"studio support missing: {bit}")


def check_privacy_words(module) -> None:
    """Contact, email and website words on the main and Swirlbud privacy pages, and what stays when Pocketslip is deleted."""
    pages = {slug: (ROOT / slug / "index.html").read_text(encoding="utf-8")
             for slug in ("privacy", "swirlbud/privacy", "pocketslip/privacy", "receiptly/privacy")}
    owner = re.search(r"These policies are provided by (\w+ \w+), operating as Yuza Studios \(the developer listed on the App Store\), "
                      r"who as owner is also in charge of protecting personal information\.</p>", pages["privacy"])
    if not owner:
        fail("privacy/index.html must name the owner and say who is in charge of personal information")
        return
    contact = ("Yuza Studios is responsible for this policy, and its owner is in charge of protecting personal "
               "information. The <a href=\"/privacy/#contact\">main privacy page</a> names the owner. For privacy questions or "
               "requests, email <a href=\"mailto:support@yuzastudios.com\">support@yuzastudios.com</a>.").replace("OWNER", owner[1])
    email = ("If you email us, we receive what you choose to send, such as your email address and your message.",
             ("We use it only to answer you, to fix what you tell us about and, if you write about working together, to "
              "follow up with you. Our legal reason is our legitimate interest in answering and working with people who "
              "write to us. You don't have to email us, but without your address we can't reply."),
             ("The companies that run our email, and the tools we use to sort, track and answer it, handle your message "
              "for us. They may store it outside your country, including in the United States."),
             ("At least once a year we go through old messages and our records of them, and delete what we no longer "
              "need for this."),
             ("You can ask to see, get a copy of, correct or delete what you sent us, or ask us to stop using it. Just "
              "email us. If you ask us to delete it, we delete your message and our records of it. Traces may stay "
              "longer in the history of the tools we use."),
             "You can also complain to the privacy authority where you live.")
    paragraphs = "\n".join(f"<p>{part}</p>" for part in email)
    child = "Please don't send photos of your child."
    children = ("If you think a child has sent us personal information, email us and we will delete the message and our "
                "records of it. \"Contacting us and your rights\" below says more.</p>")
    website = "We use these connection details only to show {}, keep it safe and see in total how it is used. That is our legitimate interest.</p>"
    deleting = ("<li><strong>Deleting the app</strong> "
                "removes its receipts, pictures and settings from your iPhone, but not any copy in your iCloud. iOS can "
                "keep the sign-in of a connected email account, so disconnect the account in Pocketslip before you delete "
                "the app. You can also remove Pocketslip's access in the settings of that email account.</li>")
    expected = {
        "privacy": ('<h2 id="contact" style="scroll-margin-top:6rem">Contact</h2>', f"<h2>If you email us</h2>\n{paragraphs}\n", website.format("the site")),
        "swirlbud/privacy": (f"<h2>Contacting us and your rights</h2>\n<p>{contact}</p>",
                             f"{paragraphs.replace(email[0], f'{email[0]} {child}')}\n<h2>", children, website.format("this page")),
        "pocketslip/privacy": (deleting,),
        "receiptly/privacy": (deleting,),
    }
    for slug, bits in expected.items():
        for bit in bits:
            if pages[slug].count(bit) != 1:
                fail(f"{slug}/ must hold once: {bit[:90]}")
        for old in ("removes all of its data", "We use it only to reply to you", "We keep it only as long as we need it",
                    "email us and we will delete it."):
            if old in pages[slug]:
                fail(f"{slug}/ holds an old sentence: {old}")
        # The date people read is the date in the site map.
        iso = module.PRIVACY_WORDS_DATE if slug in ("privacy", "swirlbud/privacy") else module.PS_PRIVACY_DATE
        day = f"{int(iso[8:])} {('January February March April May June July August September October November December').split()[int(iso[5:7]) - 1]} {iso[:4]}"
        if re.findall(r"Effective date:(?:</strong>)? ([^<]+)<", pages[slug]) != [day]:
            fail(f"{slug}/ must show one effective date, {day}")
        if f"<loc>{module.HOST}{slug}/</loc><lastmod>{iso}</lastmod>" not in (ROOT / "sitemap.xml").read_text(encoding="utf-8"):
            fail(f"sitemap.xml must give {slug}/ the day {iso}")
    # Pocketslip 1.3.2 words, 1 January 2027: each new sentence once on both addresses, no old one left.
    for slug in ("pocketslip/privacy", "receiptly/privacy"):
        for bit in (
            "version 1.3.2 or earlier can also show the email's sender",
            "For each receipt it saves from Outlook, Pocketslip keeps the receipt details and a receipt picture on your iPhone. If the same receipt is already in Pocketslip without a picture, for example because you pasted or shared it, Pocketslip adds a picture made from the matching Outlook email to that receipt.",
            "Pocketslip draws the picture from the text of the email, which can include personal details such as your name, home address, email address or the last digits of a card. It doesn't use PDFs or images attached to Outlook emails.",
            "and receipt pictures made from emails stay out of iCloud sync and iCloud Backup. One exception: the recent checks list, which can show Outlook subject lines, doesn't sync but can be part of a backup of your iPhone, including iCloud Backup.",
            "When you delete receipts, Pocketslip deletes its temporary CSV receipt lists, summary PDFs, single-receipt PDFs and Pocketslip files. Other temporary files, such as line-item lists, accountant packs and trip reports, can stay on your iPhone until iOS removes them.",
            "learned categories, your monthly budgets and your monthly free-scan count stay on each device.",
            "your saved receipts with their details (such as merchant, items, date, amounts, currency, category, payment method and last card digits, return and warranty dates and reminders, return barcodes, Apple Pay tap details, any notes you add, and the receipt text), their photos and extra pages, and the names, icons and notes of your trips and folders.",
            "if you set up a Shortcuts personal automation, Pocketslip gets the shop, amount, currency, card name and time of each Apple Pay tap. It saves them on your iPhone as a new receipt or with the matching receipt, so they sync with your receipts if you turn on iCloud sync. Pocketslip may also show local notifications on your device; no bank login is used.",
            "sends no email data to Yuza Studios servers or external AI services, and removes stored tokens when you disconnect. Each check reads the sender, subject, date and text of up to 100 of the newest emails in your inbox from the last 30 or 90 days, whatever they are about, and picks out the receipts on your iPhone.",
            "To avoid importing the same email twice, Pocketslip keeps a one-way code made from each email it saves or skips. For a saved receipt, the code is part of the receipt details, so it syncs with them if you turn on iCloud sync. Pocketslip also keeps these codes in a list on your iPhone. Deleting a single receipt leaves its code there. Disconnecting Outlook clears its codes from the list, and Settings › Delete all receipts clears the whole list. If Outlook is still connected, the next check can then import recent receipts again, so disconnect Outlook first if you don't want that.",
            "receipt details (shop, total, date, category, trip or folder name, and item names) may be indexed in iOS Spotlight on your iPhone so you can search from your Home Screen.",
            "using zero developer servers. The recent checks list on your iPhone can show the subject lines of these emails. If your free scans for the month are used up, Pocketslip keeps the text of a receipt email on your iPhone and tries again later. If you connect Outlook,",
            "delete the Pocketslip app from it to remove them. This can't be undone. Your settings, a saved Hide My Email alias, emails from Shortcuts that are still waiting, and connected email accounts stay as well. If an email account is still connected, the next check can import recent receipts again.",
            "available only with Pocketslip Pro (an active subscription or Lifetime).",
            "and your default return and exchange reminder times are stored locally in on-device preferences (UserDefaults). Reminder choices for a single receipt are saved with that receipt. You can clear learned categories or change the default reminder times at any time in Settings.",
            "widgets hide spend amounts.",
            "every saved receipt and image, the learned categories, your monthly budgets, and the temporary export files listed under Exports from this iPhone. Trips and folders, with their names and notes, stay until you delete them.",
        ):
            if pages[slug].replace("YuZa Studio", "Yuza Studios").count(bit) != 1:
                fail(f"{slug}/ must hold once: {bit[:90]}")
        for old in (
            "version 1.3.1 or earlier can also show the email's sender",
            "The picture comes from the attached PDF or image. If there isn't a usable one, Pocketslip draws a picture from the text of the email, which can include personal details such as your name, home address, email address or the last digits of a card.",
            "Pocketslip deletes its temporary export files when you delete receipts.",
            "the learned categories, and Pocketslip's temporary export files from this iPhone.",
            "and their photos and extra pages.",
            "the learned categories, and the temporary export files listed under Exports from this iPhone.",
            "learned categories and your monthly free-scan count stay on each device.",
            "your saved receipts (merchant, date, amounts, currency, category, any notes you add, and the receipt text) and their photos and extra pages, and the names, icons and notes of your trips and folders.",
            "if you set up a Shortcuts personal automation, Apple Pay tap events stay locally on your iPhone in the shared app group container and may schedule local notifications on your device; no bank login is used.",
            "parses receipt emails strictly on your device, sends no email data to Yuza Studios servers or external AI services, and removes stored tokens when you disconnect.",
            "To avoid importing the same email twice, Pocketslip keeps a one-way code made from the email.",
            "receipt titles may be indexed in iOS Spotlight on your iPhone so you can search from your Home Screen.",
            "using zero developer servers. If you connect Outlook,",
            "available only with an active Pocketslip Pro subscription.",
            "and your return or exchange reminder preferences are stored locally in on-device preferences (UserDefaults). You can clear learned categories or reset reminders at any time in Settings.",
            "widgets hide spend amounts until you unlock Pocketslip.",
        ):
            if old in pages[slug].replace("YuZa Studio", "Yuza Studios"):
                fail(f"{slug}/ holds an old sentence: {old[:90]}")


def check_deploy_files() -> None:
    cname = (ROOT / "CNAME").read_text(encoding="utf-8")
    if cname != "yuzastudios.com\n":
        fail(f"CNAME must be exactly yuzastudios.com, got {cname!r}")
    gsc_file = ROOT / "google94a97da9f76f3a51.html"
    if not gsc_file.exists():
        fail("missing Google Search Console verification file google94a97da9f76f3a51.html")
    elif gsc_file.read_text(encoding="utf-8").strip() != "google-site-verification: google94a97da9f76f3a51.html":
        fail("google94a97da9f76f3a51.html content mismatch")
    root_index = (ROOT / "index.html").read_text(encoding="utf-8")
    if '<meta name="google-site-verification" content="hkSEmheCsskOZkzci46e88JAhGOCTA2gwxCjX9pZquE" />' not in root_index:
        fail("root index.html missing Google Search Console meta tag")
    workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
    for bit in (
        'branches: ["main"]',
        "actions/upload-pages-artifact@v3",
        "actions/deploy-pages@v5",
        "github-pages",
    ):
        if bit not in workflow:
            fail(f"workflow missing {bit}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for bit in (
        "185.199.108.153",
        "185.199.109.153",
        "185.199.110.153",
        "185.199.111.153",
        "wzsgrmsz9g-png.github.io",
        "TODO",
        "Legal review",
        "support@yuzastudios.com",
        "yuzastudios.com",
    ):
        if bit not in readme:
            fail(f"README missing {bit}")
    css = (ROOT / "css" / "site.css").read_text(encoding="utf-8")
    for font in (
        "../fonts/newsreader-latin-500.woff2",
        "../fonts/newsreader-latin-600.woff2",
        "../fonts/atkinson-hyperlegible-latin-400.woff2",
        "../fonts/atkinson-hyperlegible-latin-700.woff2",
    ):
        if font not in css:
            fail(f"CSS missing {font}")
        if not (ROOT / "css" / font).resolve().exists():
            # resolve relative to css file
            pass
        font_path = (ROOT / "css" / font).resolve()
        if not font_path.exists():
            fail(f"missing font file {font}")
    if re.search(r"https?://", css):
        fail("CSS loads a remote URL")
    check_contrast(css)
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    if "> Yuza Studios builds private, on-device iOS apps.\n" not in llms:
        fail("llms.txt missing trimmed summary line")
    if re.search(r"Alberta, Canada|\b(?:Alberta|Edmonton|Calgary|Canada|Canadian|Clay|Cavanagh)\b", llms, re.I):
        fail("llms.txt contains banned founder name or geographic location")
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for path in (
        "https://yuzastudios.com/",
        "https://yuzastudios.com/forge/privacy/",
        "https://yuzastudios.com/cantotalk/support/",
        "https://yuzastudios.com/littleatlas/",
        "https://yuzastudios.com/pocketslip/",
        "https://yuzastudios.com/pocketslip/privacy/",
        "https://yuzastudios.com/pocketslip/support/",
        "https://yuzastudios.com/receiptly/",
        "https://yuzastudios.com/receiptly/privacy/",
        "https://yuzastudios.com/receiptly/support/",
        "https://yuzastudios.com/chromaclear/support/",
        "https://yuzastudios.com/privacy/",
        "https://yuzastudios.com/support/",
        "https://yuzastudios.com/swirlbud/privacy/",
        "https://yuzastudios.com/swirlbud/support/",
    ):
        if path not in sitemap:
            fail(f"sitemap missing {path}")


def check_flagship_schema(rel: str, text: str, parser: PageParser) -> None:
    kind, name, _ = FLAGSHIP[rel]
    canonical = "https://yuzastudios.com/" + rel[:-len("index.html")]
    if f'<link rel="canonical" href="{canonical}">' not in text:
        fail(f"{rel} incorrect canonical")
    try:
        [block] = parser.schemas
        schema = json.loads(block)
        if schema["@context"] != "https://schema.org":
            fail(f"{rel} JSON-LD context must be https://schema.org")
        nodes = schema["@graph"]
        types = [node["@type"] for node in nodes]
        [main] = [node for node in nodes if node["@type"] == kind]
        if (main["name"], main["url"]) != (name, canonical):
            fail(f"{rel} incorrect flagship metadata")
        if rel == "index.html":
            if "WebSite" not in types or main.get("email") != "support@yuzastudios.com":
                fail(f"{rel} needs Organization + WebSite JSON-LD")
        elif "FAQPage" not in types:
            fail(f"{rel} missing FAQPage JSON-LD")
        if kind == "SoftwareApplication":
            store = main["downloadUrl"]
            if not any(href.split("?")[0] == store for href in parser.hrefs):
                fail(f"{rel} download URL differs from store link")
        if rel in FORGE_PAGES:
            offers = main.get("offers")
            offer_list = offers if isinstance(offers, list) else ([offers] if isinstance(offers, dict) else [])
            if any(str(o.get("price", "")) != "0" for o in offer_list):
                fail(f"{rel} JSON-LD must only include Free Core price 0 offer")
        visible = visible_text(text)
        for node in nodes:
            if node["@type"] != "FAQPage":
                continue
            for item in node["mainEntity"]:
                if item["name"] not in visible or item["acceptedAnswer"]["text"] not in visible:
                    fail(f"{rel} FAQ JSON-LD not mirrored by visible text: {item['name']}")
    except (KeyError, TypeError, ValueError) as exc:
        fail(f"{rel} invalid JSON-LD: {exc}")


def check_guide(rel: str, text: str, parser: PageParser) -> None:
    canonical = "https://yuzastudios.com/" + rel[:-len("index.html")]
    store = f"https://apps.apple.com/app/apple-store/id6820168505?pt=119193405&ct={GUIDE_CAMPAIGNS[rel]}&mt=8"
    if f'<link rel="canonical" href="{canonical}">' not in text or parser.hrefs.count(store) != 4:
        fail(f"{rel} wrong canonical or campaign links")
    if len(parser.schemas) != 1:
        fail(f"{rel} expected one JSON-LD block")
    else:
        try:
            schema = json.loads(parser.schemas[0])
            app, faq = schema["@graph"]
            if (schema["@context"] != "https://schema.org" or app["@type"] != "MobileApplication"
                    or app["url"] != canonical or app["installUrl"] != store
                    or app["image"] != "https://yuzastudios.com/assets/studio/pocketslip.webp"
                    or faq["@type"] != "FAQPage" or not faq["mainEntity"]):
                fail(f"{rel} invalid app or FAQ metadata")
            visible = visible_text(text)
            for item in faq["mainEntity"]:
                if item["name"] not in visible or item["acceptedAnswer"]["text"] not in visible:
                    fail(f"{rel} FAQ JSON-LD not mirrored by visible text: {item['name']}")
        except (ValueError, KeyError, TypeError) as exc:
            fail(f"{rel} malformed JSON-LD: {exc}")
    if "holiday-return" in rel:
        caveat = ("work or school Microsoft 365 accounts may require IT admin approval; "
                  "direct 1-tap Gmail inbox sync is planned for a future update.")
        notice = ("Subscriptions auto-renew until canceled in Apple Account Settings at least 24 hours "
                  "before the current period or trial ends. Pocketslip is a personal records tool; "
                  "it does not guarantee store refunds or provide tax, legal, or financial advice.")
        if visible_text(text).count(caveat) != 2 or notice not in text:
            fail(f"{rel} required disclosures missing")
        if "does not hide prices" in visible_text(text) or "Share Gift PDF" not in visible_text(text):
            fail(f"{rel} missing 1.3.1 Share Gift PDF wording or retains outdated 1.3 PDF caveat")
    if "tax-receipt" in rel and ("Tax-Ready" in text or
            "<h1>Scan iPhone Receipts to Clean CSV and PDF Files for Tax Prep</h1>" not in text):
        fail(f"{rel} must use the approved tax prep heading")


# Frozen verification routes, their original styles/script and the reviewed guide data.
PINNED = {
    "receiptly/index.html": "226c5257efa9f9425fb170c163e1ad7f08e48bf0a9c3fb75783c283f34975c2d",
    "receiptly/privacy/index.html": "44a16d44fd991f959e5f77cd4ce69f79007bff3391753a0415d79a454eb80aef",
    "receiptly/support/index.html": "948d0c237ab03fea671b3d008338d1dd7238addbc04e586f5077858aa9c763d5",
    "google94a97da9f76f3a51.html": "1c9a7b0c7feade5d70564381f245772d42969864ce216391997d104058ff2073",
    "data/pocketslip-guides.json": "fc7bcee29ff5e628a4acea9f2feca1accf8116311ebaa08d5a9c487a508fc83e",
    "css/site.css": "5dc4130a461cce8f30e6d87070aa302beb02245d7001823fe2a454144ac06ebb",
    "js/site.js": "67115045daeb4100453852a4dd9c1f90555365824f8dc1d61733494ff910332b",
}


def check_studio(module, pages):
    check_privacy_words(module)
    for path, digest in PINNED.items():
        if hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != digest:
            fail(f"protected content changed: {path}")
    sitemap = (ROOT / "sitemap.xml").read_text()
    for page in pages:
        if page.name == "index.html":
            url = module.HOST + str(page.relative_to(ROOT))[:-len("index.html")]
            if sitemap.count(f"<loc>{url}</loc>") != 1:
                fail(f"sitemap expected exactly one {url}")
    tokens = css_variables((ROOT / "css/tokens.css").read_text())
    for bg in ("--bg-ground", "--bg-surface", "--bg-elevated"):
        for ink in ("--ink-primary", "--ink-secondary", "--ink-muted", "--gold"):
            if contrast(tokens[ink], tokens[bg]) < 4.5:
                fail(f"low contrast {ink} on {bg}")
    if contrast(tokens["--ink-on-gold"], tokens["--gold"]) < 4.5:
        fail("low contrast store button")
    for bundle in ("studio", "flagship", "v3-instruments"):
        js = (ROOT / f"js/{bundle}.js").read_text()
        css = (ROOT / f"css/{bundle}.css").read_text()
        if "prefers-reduced-motion" not in css or re.search(r'https?://|@import', css.replace("http://www.w3.org/2000/svg", "")):
            fail(f"{bundle}: motion fallback missing or remote CSS")
        if bundle != "v3-instruments":
            for token in ("IntersectionObserver", "URLSearchParams", "/^[a-z0-9-]{2,40}$/", "aria-pressed", "aria-selected"):
                if token not in js:
                    fail(f"{bundle}.js missing {token}")
        for token in ("document.cookie", "localStorage", "sessionStorage", "indexedDB", "sendBeacon", "fetch(", "XMLHttpRequest", "gtag", "https://", "http://"):
            if token in js.replace("http://www.w3.org/2000/svg", ""):
                fail(f"{bundle}.js contains {token}")
    for path in ("assets/apps/icons/new-game.webp", "assets/apps/forge/watch-active-set.webp",
                 "assets/apps/forge/watch-rest-ring.webp", "assets/apps/forge/watch-workout-done.webp",
                 "assets/apps/icons/receiptly.webp"):
        if not (ROOT / path).exists():
            fail(f"missing asset {path}")
    live = {slug for slug, app in module.APPS.items() if app["live"] and app["appleId"]}
    if live != {"swirlbud", "pocketslip", "forge"}:
        fail("unexpected live app list")
    for rel in [f"{slug}/index.html" for slug in module.LAB]:
        text = (ROOT / rel).read_text()
        if ("Coming soon" not in text or "apps.apple.com" in text or "$" in text
                or "download-on-the-app-store" in text or "data-app-store-link" in text):
            fail(f"{rel} is not a coming-soon page")
    for rel in FORGE_PAGES:
        text = (ROOT / rel).read_text()
        vis = visible_text(text)
        if "Coming soon" in vis or FORGE_STORE not in text:
            fail(f"{rel} must link {FORGE_STORE} and omit Coming soon")
        if "7-day free trial for" in vis or "(7-day trial)" in vis or "at launch." in vis:
            fail(f"{rel} still contains unqualified 7-day trial or pre-launch copy")
        if FORGE_BANNED.search(vis) or "General workout logging only; not medical advice." not in text:
            fail(f"{rel} Forge Strength 1.3.1 scope or banned term")
        if re.search(r"\bForge\b(?! Strength| Plus| servers)", vis):
            fail(f"{rel} uses bare Forge instead of Forge Strength")
    if CANTOTALK_BANNED.search(visible_text((ROOT / "cantotalk/index.html").read_text())):
        fail("cantotalk claim sheet banned term")
    for path in ["index.html", "pocketslip/index.html", *GUIDE_CAMPAIGNS]:
        page_text = visible_text((ROOT / path).read_text())
        # The homepage also lists Forge Strength's free Watch app, so "100% free" is scoped to Pocketslip pages.
        for bad in (b for b in POCKETSLIP_BANNED if not (path == "index.html" and b == "100% free")):
            if bad in page_text:
                fail(f"{path} Pocketslip 1.3.1 claim gate: {bad}")
        if path == "pocketslip/index.html":
            if "does not hide prices" in page_text or "Share Gift PDF" not in page_text:
                fail(f"{path} missing 1.3.1 Share Gift PDF wording or retains outdated 1.3 PDF caveat")
    home = (ROOT / "index.html").read_text()
    if "chroma-clear.webp" in home or "new-game.webp" not in home or "<h3>A new game</h3>" not in home or "An original game in development at Yuza Studios." not in home:
        fail("homepage lab ledger must show the new game teaser instead of ChromaClear")
    # Little Atlas is not out: name and "Coming soon" only, with no feature promise outside its privacy policy.
    for rel in ("index.html", "littleatlas/index.html", "littleatlas/support/index.html", "llms.txt"):
        if re.search(r"nursing|playground|family.friendly", (ROOT / rel).read_text(), re.I):
            fail(f"{rel} must show Little Atlas as name and coming soon only")
    kids = (ROOT / "swirlbud/index.html").read_text()
    kids_parser = PageParser()
    kids_parser.feed(kids)
    store_links = [h for h in kids_parser.hrefs if "apps.apple.com" in h]
    if ("data-app-store-link" in kids or "data-ct-hub" in kids or not store_links
            or any(h != SWIRLBUD_STORE for h in store_links)):
        fail("Swirlbud store links must stay bare with zero attribution hooks")
    parent = re.sub(r"<svg.*?</svg>", "", kids, flags=re.S)
    # Limited to the shipped icon, fictional cat artwork, four starter-photo app screens and the official Apple badge.
    expected_images = ["../assets/studio/swirlbud.webp"] + ["../assets/badges/download-on-the-app-store.svg"] + [
        f"../assets/swirlbud/{key}.webp"
        for key in ("photo", "ink", "pair-photo", "pair-page", "shot-home", "shot-color", "shot-grownup")
    ]
    parent_parser = PageParser()
    parent_parser.feed(parent)
    if sorted((img.get("src") or "").split("?", 1)[0] for img in parent_parser.imgs) != sorted(expected_images):
        fail("unexpected Swirlbud parent demo assets")
    # Swirlbud 1.1 claim sheet never-say list (HQ legal, CLAIM-SHEET-SWIRLBUD-1.1.md, section 6).
    if re.search(r'\b(?:Duo|AI|IAP|trial|COPPA|soundtrack)\b|1\.0\b|iCloud sync|<form|zero[- ]network|'
                 r'background music|music toggle|hand-?(?:painted|drawn|made)|100% free|no in-app purchases', parent, re.I):
        fail("Swirlbud parent hub scope")
    for path in ["pocketslip/index.html", *GUIDE_CAMPAIGNS]:
        text = (ROOT / path).read_text()
        privacy = "/pocketslip/privacy/"
        if path in FLAGSHIP:
            privacy = "https://yuzastudios.com" + privacy
        for bit in ('id="psHeroCtaRow"', 'id="mobileGetBar"', f'href="{privacy}"',
                    'For personal records only; not tax, legal, or financial advice.', 'check store rules',
                    "Work/school Microsoft 365 may require IT approval", "Share from Gmail &amp; Apple Mail today"):
            if bit not in text:
                fail(f"{path} missing {bit}")
    for path in ("privacy/index.html", "swirlbud/privacy/index.html"):
        if "Cloudflare may set a strictly necessary security cookie only if a security challenge is triggered." not in (ROOT / path).read_text():
            fail(f"{path} missing edge notice")


def main() -> int:
    module = load_builder()
    check_generated(module)
    pages = check_pages()
    check_html(pages)
    check_legal()
    check_deploy_files()
    check_studio(module, pages)
    if ERRORS:
        print(f"{len(ERRORS)} check(s) failed:")
        for message in ERRORS:
            print(f"- {message}")
        return 1
    print(f"ok ({len(pages)} html pages)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
