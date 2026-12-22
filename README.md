# Yuza Studios

Static pages for [yuzastudios.com](https://yuzastudios.com). Edit the source templates in `templates/`, the app release data in `data/apps.json`, and editorial metadata in `data/editorial.json`. The Pocketslip guides and their structured data share a reviewed source in `data/pocketslip-guides.json`. Use Python 3.10 or newer from the repository root.

```sh
python3 scripts/build_site.py
python3 scripts/check_site.py
python3 -m http.server 8123 --bind 127.0.0.1
```

Review at [localhost](http://127.0.0.1:8123/). Commit generated HTML and sitemap together with their sources. The root `llms.txt` is maintained directly.

- Pocketslip 1.3 and Swirlbud 1.0 are live. Forge Strength 1.3 (hub plus two guides) is a pre-launch flagship page: "Coming soon to the App Store", no store links, launch-day swap lines kept as HTML comments. CantoTalk, Little Atlas and ChromaClear use the coming-soon template.
- Flagship v3 pages (`/`, `/pocketslip/`, `/swirlbud/`, `/forge/*`) are assembled by `scripts/build_site.py` from `templates/*.inc` with the shared `css/flagship.css` and `js/flagship.js`. Their JSON-LD lives in `data/schema.json`; visible FAQs are rendered from the same source. Interactive instruments (Receipt X-Ray, Swirlbud paint studio, Forge demo) live in `js/v3-instruments.js` and `css/v3-instruments.css` and bind to `[data-v3-mount]` containers with static fallbacks.
- Editorial pages, guides and coming-soon stubs share local `css/tokens.css`, `css/studio.css` and `js/studio.js`. Both scripts only handle controls and stateless campaign forwarding. Use support@yuzastudios.com for customer contact.
- The three Receiptly routes, their original assets, and the Google verification file are frozen. The generator skips these routes. CI pins their bytes and the approved guide source.
- Use genuine Build 44 demo captures only. Apple 2.3.9 prohibits real personal data in public captures. Keep all four switcher exports at 740 × 1252 pixels.

## Porkbun DNS

At Porkbun, for `yuzastudios.com`, publish these records so the apex domain and `www` point at GitHub Pages:

| Type | Host | Answer |
| --- | --- | --- |
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| CNAME | `www` | `wzsgrmsz9g-png.github.io` |

The `www` answer is `wzsgrmsz9g-png.github.io` with no path and no `https://`. Remove other A, AAAA, ALIAS, or CNAME records on `@` and `www` so only this set answers.

The repository root `CNAME` file contains `yuzastudios.com`. GitHub Pages reads that file from the deployed site.

## GitHub Pages

`.github/workflows/pages.yml` deploys this repository to GitHub Pages on every push to `main` (and when the workflow is run manually). Pull requests run the site check and do not deploy.

Once, in the repository settings, set **Settings → Pages → Build and deployment → Source** to **GitHub Actions**. After the first successful deployment, confirm the custom domain `yuzastudios.com` and turn on **Enforce HTTPS** when the certificate is ready.

## TODO before release

Legal review of the diff, SEO review, independent visual and accessibility checks and final deploy approval remain separate from the local build. Cloudflare delivery wording assumes a coordinated cutover. Do not enable client-side analytics, email rewriting or third-party scripts.
