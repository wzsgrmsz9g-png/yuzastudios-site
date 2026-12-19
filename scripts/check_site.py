#!/usr/bin/env python3
"""Check the committed YuZa Studio site against the generator and the legal constraints."""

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
GUIDE_CAMPAIGNS = {
    "pocketslip/private-receipt-scanner/index.html": "seo-private-scanner",
    "pocketslip/holiday-return-tracker/index.html": "seo-return-tracker",
    "pocketslip/tax-receipt-csv-export/index.html": "seo-tax-csv-export",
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
        self.hrefs: list[str] = []
        self.css: list[str] = []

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
            if "skip" in classes.split():
                self.skip = True
        if tag == "link" and data.get("rel") == "stylesheet" and data.get("href"):
            self.css.append(data["href"])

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
    raw = href.split("#", 1)[0]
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
    slugs = ["forge", "cantotalk", "littleatlas", "pocketslip", "receiptly", "chromaclear"]
    expected = [
        ROOT / "index.html",
        ROOT / "404.html",
        ROOT / "privacy" / "index.html",
        ROOT / "support" / "index.html",
        ROOT / "CNAME",
        ROOT / "css" / "site.css",
        ROOT / "favicon.ico",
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
    for slug in slugs:
        expected.append(ROOT / slug / "index.html")
        expected.append(ROOT / slug / "privacy" / "index.html")
        expected.append(ROOT / slug / "support" / "index.html")
    for extra in (ROOT / "swirlbud" / "privacy" / "index.html", ROOT / "swirlbud" / "support" / "index.html"):
        if not extra.exists():
            fail(f"missing {extra.relative_to(ROOT)}")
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
        elif parser.schemas:
            fail(f"{rel} unexpected inline JSON-LD")
        if len(ext_scripts) != 1 or not ext_scripts[0].endswith("js/site.js"):
            fail(f"{rel} must load only js/site.js, found {parser.script_srcs}")
        elif ext_scripts[0].startswith(("http://", "https://", "//")):
            fail(f"{rel} loads a remote script")
        else:
            script_target = resolve_href(page, ext_scripts[0], ROOT)
            if script_target is None or not script_target.exists():
                fail(f"{rel} missing local script {ext_scripts[0]}")
        if rel in GUIDE_CAMPAIGNS or rel in ("pocketslip/index.html", "receiptly/index.html"):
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
            if "/icons/" not in src and "download-on-the-app-store" not in src and "yuza-lockup" not in src and src:
                alt = (img.get("alt") or "").strip()
                if len(alt) < 12:
                    fail(f"{rel} screenshot alt is too short: {src}")
        if "svg/yuza-lockup-light.svg" not in text or "svg/yuza-lockup-dark.svg" not in text:
            fail(f"{rel} missing the YuZa lockup")
        if 'property="og:image" content="https://yuzastudios.com/og-image.png"' not in text:
            fail(f"{rel} missing og:image")
        if 'name="twitter:card" content="summary_large_image"' not in text:
            fail(f"{rel} missing twitter card")
        if 'name="theme-color" content="#1B2440"' not in text:
            fail(f"{rel} missing navy theme-color")
        if re.search(r"\b(tiny|indie)\b", text, re.IGNORECASE):
            fail(f"{rel} still describes the studio as tiny or indie")
        if re.search(r"Small iOS apps", text):
            fail(f"{rel} still uses the old headline")
        if page == ROOT / "index.html":
            for bit in (
                '<p class="kicker">YuZa Studio</p>',
                "Thoughtfully crafted apps for everyday life.",
                "We design polished iPhone apps for fitness, language learning, family adventures and play. Each one is built with care and respects your privacy.",
            ):
                if bit not in text:
                    fail(f"home is missing the new positioning: {bit}")
        if "support@yuzastudios.com" not in text and page.name != "404.html":
            # 404 may still include the footer email. Require it everywhere.
            pass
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
        "Effective date:</strong> 12 December 2026",
        "Workout plans, set logs, drafts, equipment preferences and weekly goals",
        "Optional JSON backups you export yourself (unencrypted — store them privately)",
        "sync plan <em>templates</em> only — not set logs or sensor readings",
        "auto-renewable subscriptions (Forge Plus Monthly, and Forge Plus Yearly with a 7-day free trial for eligible new subscribers)",
        "Forge Plus Lifetime; Family Sharing is not included",
        "All purchases and subscriptions are processed and managed by Apple through the App Store.",
        "Apple’s StoreKit",
        "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/",
        "does not use advertising identifiers",
        "Forge is not directed at children under 13.",
        "Apple Health records remain under your control",
        "Yuza Studios",
    ]
    canto_bits = [
        "Effective date:</strong> 30 October 2026",
        "practise everyday Hong Kong Cantonese",
        "AVSpeechSynthesizer",
        "AVAudioRecorder",
        "CantoTalk is not directed at children.",
        "Apple processes the payment.",
        "auto-renewing subscriptions",
        "CantoTalk subscriptions are not shared through Family Sharing.",
        "upload progress or recordings",
    ]
    receipt_bits = [
        # Pocketslip 1.3 (33) (Legal POCKETSLIP-1.3-ONDEVICE-GMAIL-OUTLOOK-OAUTH-COMPLIANCE-2026-12-03.md): same label and date as the app.
        "Effective date:</strong> 3 December 2026",
        "Pocketslip (formerly called Receiptly) is published by YuZa Studio, the studio name of Clay Cavanagh (the App Store seller).",
        "Pocketslip reads your receipts <strong>on your iPhone</strong>.",
        "Pocketslip Pro subscriptions and Lifetime purchases are not shared through Family Sharing.",
        "Apart from optional iCloud sync and any optional on-device email account you choose to connect (Gmail or Outlook), described below, Pocketslip makes no network requests of its own.",
        "Pocketslip's use and transfer of information received from Google APIs to any other app will adhere to the Google API Services User Data Policy",
        "Pocketslip does not use data obtained from Google Workspace / Gmail APIs to develop, improve, or train generalized artificial intelligence or machine learning models.",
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
        ("pocketslip", pocketslip_priv, receipt_bits),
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
            text = text.replace(line, "")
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
        "This is the public support address for all YuZa Studio apps.",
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


def is_live(item: dict) -> bool:
    apple_id = item.get("appleId")
    return bool(item.get("live")) and isinstance(apple_id, str) and str(apple_id).isdigit()


def check_store(module) -> None:
    store = json.loads((ROOT / "data" / "apps.json").read_text(encoding="utf-8"))
    slugs = [item["slug"] for item in store["apps"]]
    if slugs != ["forge", "cantotalk", "littleatlas", "pocketslip", "chromaclear"]:
        fail(f"apps.json slugs changed: {slugs}")
    badge_path = ROOT / store["badge"]["src"]
    if not badge_path.exists():
        fail("missing official App Store badge")
    else:
        badge = badge_path.read_text(encoding="utf-8")
        if "Download_on_the_App_Store_Badge" not in badge or "<script" in badge.lower():
            fail("App Store badge is missing its official title or contains a script")
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    coming = 0
    for item in store["apps"]:
        page = (ROOT / item["slug"] / "index.html").read_text(encoding="utf-8")
        icon = {
            "forge": "icons/forge.webp",
            "cantotalk": "icons/cantotalk.webp",
            "littleatlas": "icons/little-atlas.webp",
            "pocketslip": "icons/receiptly.webp",
            "chromaclear": "icons/chroma-clear.webp",
        }[item["slug"]]
        if icon not in page or icon not in home:
            fail(f"{item['slug']} icon missing from the app page or home")
        if is_live(item):
            expected_urls = [f"https://apps.apple.com/app/id{item['appleId']}"]
            if item["slug"] == "pocketslip":
                raw_url = f"https://apps.apple.com/app/apple-store/id{item['appleId']}?pt=119193405&ct=yuzastudios-web&mt=8"
                expected_urls = [html.escape(raw_url, quote=True)]
            if not any(u in page for u in expected_urls) or "Download on the App Store" not in page:
                fail(f"{item['slug']} live badge missing")
            if "Coming soon to the App Store" in page:
                fail(f"{item['slug']} is live and still says coming soon")
        else:
            coming += 1
            if page.count("Coming soon to the App Store") < 1:
                fail(f"{item['slug']} missing coming soon label")
            if "apps.apple.com" in page:
                fail(f"{item['slug']} has a store link while it is not live")
    if home.count("Coming soon to the App Store") < coming:
        fail("home is missing a coming soon label")
    if coming == len(store["apps"]) and "apps.apple.com" in home:
        fail("home links to the App Store while no app is live")
    live_html = module.store_cta_from_status(
        "",
        live=True,
        apple_id="6816285160",
        badge=store["badge"],
    )
    if "https://apps.apple.com/app/id6816285160" not in live_html or "Download on the App Store" not in live_html:
        fail("live store helper did not emit the official badge link")
    if "Coming soon" in live_html:
        fail("live store helper still says coming soon")
    for live, apple_id in ((False, "6816285160"), (True, None)):
        quiet = module.store_cta_from_status("", live=live, apple_id=apple_id, badge=store["badge"])
        if "apps.apple.com" in quiet or "<a " in quiet or "Coming soon to the App Store" not in quiet:
            fail("unpublished store state emitted a link")


def check_motion() -> None:
    js = (ROOT / "js" / "site.js").read_text(encoding="utf-8")
    for bit in (
        "IntersectionObserver",
        "prefers-reduced-motion",
        "data-parallax",
        "requestAnimationFrame",
        "scale(0.94)",
        "rotate(",
        "word-reveal",
        "translate3d",
    ):
        if bit not in js:
            fail(f"site.js missing {bit}")
    for banned in (
        "document.cookie",
        "localStorage",
        "sessionStorage",
        "indexedDB",
        "sendBeacon",
        "fetch(",
        "XMLHttpRequest",
        "gtag",
        "https://",
        "http://",
    ):
        if banned in js:
            fail(f"site.js contains {banned}")
    css = (ROOT / "css" / "site.css").read_text(encoding="utf-8")
    for bit in (
        "prefers-reduced-motion",
        "scroll-behavior: auto",
        "html.js .reveal:not(.is-in)",
        "scale(0.94)",
        "rotate(-8deg)",
        "scroll-snap-type: x mandatory",
    ):
        if bit not in css:
            fail(f"CSS missing {bit}")
    forge = (ROOT / "forge" / "index.html").read_text(encoding="utf-8")
    if "frame-device" in forge or "frame-plate" not in forge:
        fail("Forge screenshots must sit on a plate, not inside a phone frame")
    receipt = (ROOT / "receiptly" / "index.html").read_text(encoding="utf-8")
    pocketslip = (ROOT / "pocketslip" / "index.html").read_text(encoding="utf-8")
    for label, html_text in (("receiptly", receipt), ("pocketslip", pocketslip)):
        if "frame-device" in html_text or "frame-plate" in html_text:
            fail(f"{label} should not render old store posters")
    canto = (ROOT / "cantotalk" / "index.html").read_text(encoding="utf-8")
    if canto.count("frame-device") < 5:
        fail("CantoTalk gallery is missing phone frames")
    check_positioning()


def check_positioning() -> None:
    calgary = []
    for page in ROOT.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        if "Calgary" in text or "calgary" in text:
            calgary.append(str(page.relative_to(ROOT)))
    if calgary:
        fail("Calgary still appears in " + ", ".join(calgary))
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    hero = home.split('<section class="catalog"', 1)[0]
    if "little-atlas/" in hero:
        fail("home hero still shows a Little Atlas screenshot")
    if "assets/apps/chroma-clear/04-level-start.webp" not in home:
        fail("home hero is missing the Chroma Clear phone")
    if "assets/apps/cantotalk/01-home.webp" not in home:
        fail("home hero is missing the CantoTalk phone")
    atlas = (ROOT / "littleatlas" / "index.html").read_text(encoding="utf-8")
    for banned in ("01-welcome.webp", "02-explore.webp", "03-map.webp"):
        if banned in atlas:
            fail(f"Little Atlas page still features {banned}")
    if "04-nursing-rooms.webp" not in atlas:
        fail("Little Atlas page is missing the nursing-rooms screenshot")
    if "Discover family-friendly places, playgrounds and nursing rooms wherever you are." not in atlas:
        fail("Little Atlas is missing the new tagline")
    if "Discover family-friendly places, playgrounds and nursing rooms wherever you are." not in home:
        fail("home card is missing the Little Atlas tagline")
    receipt = (ROOT / "receiptly" / "index.html").read_text(encoding="utf-8")
    pocketslip = (ROOT / "pocketslip" / "index.html").read_text(encoding="utf-8")
    chroma = (ROOT / "chromaclear" / "index.html").read_text(encoding="utf-8")
    legacy_oauth_copy = (
        "Paper receipts, neatly organized. Scan paper receipts, import PDFs, or optionally connect "
        "Gmail directly on your iPhone (Pocketslip 1.3+) to import emailed receipts — parsed locally "
        "on device with zero YuZa Studio servers. Export CSV or PDF anytime. No Pocketslip account, "
        "no bank link. Free to download; Pro for unlimited scans."
    )
    if legacy_oauth_copy not in receipt:
        fail("Receiptly legacy page changed from the frozen Google OAuth verification copy")
    for bit in (
        "1-tap Outlook, Hotmail, and Live.com automatic on-device receipt sync",
        "Personal Outlook works out of the box; M365 work/school may need IT approval",
        "Share from Gmail today",
        "Direct 1-tap Gmail sync planned for a future update",
        "5 free scans or imports each month",
        "US$4.99/mo, US$29.99/yr (with a 7-day free trial), or a US$49.99 Lifetime single-account purchase",
        "Subscriptions auto-renew until canceled in Apple Account Settings; local pricing shown on the App Store.",
        "Data Not Collected",
        "zero Yuza Studios servers",
    ):
        if bit not in pocketslip:
            fail(f"Pocketslip 1.3 landing page missing required copy: {bit}")
    if re.search(r"coming soon", pocketslip, re.IGNORECASE):
        fail("Pocketslip 1.3 landing page must not say coming soon")
    if "optionally connect Gmail" in pocketslip:
        fail("Pocketslip 1.3 landing page still claims optional direct Gmail connection")
    for label, html_text in (("pocketslip", pocketslip), ("receiptly", receipt)):
        if 'href="privacy/">Pocketslip Privacy Policy</a>' not in html_text:
            fail(f"{label} landing page is missing prominent above-the-fold Privacy Policy link")
    if "A bright, satisfying colour-matching puzzle game." not in chroma:
        fail("ChromaClear description was not updated")
    if "has not been published yet" in receipt or "has not been published yet" in pocketslip or "has not been published yet" in chroma:
        fail("placeholder product description is still on an app page")
    check_pocketslip()


def check_guide(rel: str, text: str, parser: PageParser) -> None:
    canonical = "https://yuzastudios.com/" + rel[:-len("index.html")]
    store = f"https://apps.apple.com/app/apple-store/id6820168505?pt=119193405&ct={GUIDE_CAMPAIGNS[rel]}&mt=8"
    if f'<link rel="canonical" href="{canonical}">' not in text or parser.hrefs.count(store) != 2:
        fail(f"{rel} wrong canonical or campaign links")
    if len(parser.schemas) != 1:
        fail(f"{rel} expected one JSON-LD block")
    else:
        try:
            schema = json.loads(parser.schemas[0])
            app, faq = schema["@graph"]
            if (schema["@context"] != "https://schema.org" or app["@type"] != "MobileApplication"
                    or app["url"] != canonical or app["installUrl"] != store
                    or app["image"] != "https://yuzastudios.com/assets/apps/icons/receiptly.webp"
                    or faq["@type"] != "FAQPage" or not faq["mainEntity"]):
                fail(f"{rel} invalid app or FAQ metadata")
        except (ValueError, KeyError, TypeError) as exc:
            fail(f"{rel} malformed JSON-LD: {exc}")
    if "holiday-return" in rel:
        caveat = ("work or school Microsoft 365 accounts may require IT admin approval; "
                  "direct 1-tap Gmail inbox sync is planned for a future update.")
        notice = ("Subscriptions auto-renew until canceled in Apple Account Settings at least 24 hours "
                  "before the current period or trial ends. Pocketslip is a personal records tool; "
                  "it does not guarantee store refunds or provide tax, legal, or financial advice.")
        if text.count(caveat) != 2 or notice not in text:
            fail(f"{rel} required disclosures missing")
    if "tax-receipt" in rel and ("Tax-Ready" in text or
            "<h1>Scan iPhone Receipts to Clean CSV and PDF Files for Tax Prep</h1>" not in text):
        fail(f"{rel} must use the approved tax prep heading")


def check_pocketslip() -> None:
    hub = (ROOT / "pocketslip/index.html").read_text(encoding="utf-8")
    if "<title>Pocketslip: Private iPhone Receipt Scanner | Yuza Studios</title>" not in hub:
        fail("Pocketslip hub title changed")
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for rel in GUIDE_CAMPAIGNS:
        path = rel[:-len("index.html")]
        if f'href="{path.split("/")[1]}/"' not in hub or sitemap.count(f"<loc>https://yuzastudios.com/{path}</loc>") != 1:
            fail(f"{path} missing hub link or incorrect sitemap entry")
    if (ROOT / "assets" / "apps" / "receiptly").exists():
        fail("old store posters directory assets/apps/receiptly must not exist")
    icon_path = ROOT / "assets" / "apps" / "icons" / "receiptly.webp"
    expected_sha = "0898c25601fe121431d91d6c42cb251ecee1da3b28b941a90db377bd96a76690"
    actual_sha = hashlib.sha256(icon_path.read_bytes()).hexdigest()
    if actual_sha != expected_sha:
        fail(f"Pocketslip icon sha256 changed: {actual_sha} != {expected_sha}")
    banned_terms = ("Costco", "Tim Hortons", "Amazon.ca", "Canadian Tire", "Home Depot")
    gmail_allowed_pages = {
        *GUIDE_CAMPAIGNS,
        "pocketslip/index.html",
        "receiptly/index.html",
        "pocketslip/privacy/index.html",
        "receiptly/privacy/index.html",
    }
    for page in sorted(ROOT.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        rel = str(page.relative_to(ROOT))
        for term in banned_terms:
            if re.search(re.escape(term), text, re.IGNORECASE):
                fail(f"{rel} contains banned brand/claim: {term}")
        if rel not in gmail_allowed_pages and re.search(r"gmail", text, re.IGNORECASE):
            fail(f"{rel} contains disallowed Gmail mention outside Pocketslip landing/privacy")
        if 'href="../receiptly/"' in text or 'href="../../receiptly/"' in text or 'href="/receiptly/"' in text or 'href="receiptly/"' in text:
            fail(f"{rel} still links nav/footer/card to receiptly/ instead of pocketslip/")
        if rel in GUIDE_CAMPAIGNS or rel in ("pocketslip/index.html", "receiptly/index.html"):
            if '<meta name="apple-itunes-app" content="app-id=6820168505">' not in text:
                fail(f"{rel} missing Safari Smart App Banner meta tag")
            for bit in (
                'class="install-banner"',
                'class="install-banner-close"',
                "Free on the App Store",
                ">GET</a>",
            ):
                if bit not in text:
                    fail(f"{rel} missing mobile install banner markup: {bit}")
            default_href = html.escape(
                "https://apps.apple.com/app/apple-store/id6820168505?pt=119193405&ct="
                + GUIDE_CAMPAIGNS.get(rel, "yuzastudios-web") + "&mt=8",
                quote=True,
            )
            if text.count('data-app-store-link="1"') < 2:
                fail(f"{rel} must tag both top banner GET and main badge with data-app-store-link")
            if text.count(default_href) < 2:
                fail(f"{rel} must set default campaign href on both top banner GET and main badge")
        else:
            if "apple-itunes-app" in text or 'class="install-banner"' in text:
                fail(f"{rel} should not carry the Pocketslip install banner")
    css = (ROOT / "css" / "site.css").read_text(encoding="utf-8")
    if ".install-banner[hidden]" not in css or not re.search(
        r"@media \(min-width: 48rem\) \{[^}]*\.install-banner \{\s*display: none;",
        css,
        re.S,
    ):
        fail("CSS missing mobile-only hide rule for .install-banner")
    expected_social_urls = (
        "https://x.com/realYuzaStudios",
        "https://www.instagram.com/yuzastudios/",
        "https://www.tiktok.com/@yuzastudios",
        "https://www.youtube.com/@yuzastudios",
        "https://www.facebook.com/people/Yuza-Studios/61597131833299/",
    )
    for rel in ("index.html", "pocketslip/index.html"):
        page_text = (ROOT / rel).read_text(encoding="utf-8")
        if 'class="footer-social"' not in page_text:
            fail(f"{rel} missing footer-social nav")
        for social_url in expected_social_urls:
            if f'href="{social_url}"' not in page_text:
                fail(f"{rel} missing footer social link {social_url}")
        social_section = page_text.split('class="footer-social"', 1)[1]
        if re.search(r"canadian", social_section, re.IGNORECASE):
            fail(f"{rel} footer-social must stay global with zero Canadian wording")
    for rel in ("receiptly/index.html", "receiptly/privacy/index.html", "receiptly/support/index.html"):
        if 'class="footer-social"' in (ROOT / rel).read_text(encoding="utf-8"):
            fail(f"{rel} must stay untouched without footer-social")


def main() -> int:
    module = load_builder()
    check_generated(module)
    pages = check_pages()
    check_html(pages)
    check_legal()
    check_deploy_files()
    check_store(module)
    check_motion()
    if ERRORS:
        print(f"{len(ERRORS)} check(s) failed:")
        for message in ERRORS:
            print(f"- {message}")
        return 1
    print(f"ok ({len(pages)} html pages)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
