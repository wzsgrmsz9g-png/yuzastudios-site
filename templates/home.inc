<!-- BAND 1 · HERO STAGE -->
<section class="hero" aria-labelledby="heroHeading">
  <div class="container hero-grid">
    <div class="hero-copy">
      <p class="kicker"><span class="live-dot" aria-hidden="true"></span><span>Live on <span class="as-typed">iOS</span>: <span class="nowrap">Pocketslip 1.3.1,</span> <span class="nowrap">Swirlbud 1.1</span> <span class="nowrap">&amp; Forge Strength</span></span></p>
      <h1 class="h1" id="heroHeading">Private iOS tools, <em>built to stay on your device.</em></h1>
      <p class="lead">Scan paper receipts and track returns in Pocketslip 1.3.1, or turn a photo your child loves into a coloring page in Swirlbud 1.1, without cloud accounts.</p>
      <div class="hero-cta">
        <a class="btn btn-primary" data-app-store-link href="{{ps_store}}">Get Pocketslip on the App Store</a>
        <a class="btn btn-secondary" href="#receipt-xray">Try Receipt X-Ray <span aria-hidden="true">↓</span></a>
      </div>
      <ul class="truth-strip" aria-label="Privacy and pricing summary">
        <li><svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>Data Not Collected</li>
        <li><svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>Zero accounts, zero bank login</li>
        <li><svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><polyline points="20 6 9 17 4 12"/></svg>5 free scans/mo + free CSV &amp; PDF</li>
      </ul>
    </div>

    <div class="specimen-duo">
      <figure class="specimen">
        <img src="{{root}}assets/studio/scan.webp" width="740" height="1252" fetchpriority="high" alt="Pocketslip 1.3.1 Receipt X-Ray reading a fictional Vellorin Grocers receipt for $52.40 and $2.50 tax on device">
      </figure>
      <div class="specimen-side">
        <div class="telemetry-card">
          <span class="tag">APPLE VISION OCR</span>
          <span class="val val-split"><span>Vellorin Grocers</span><span class="nowrap">$52.40</span></span>
          <span class="sub sub-stack"><span>2% Milk 4L +18%</span><span>Local history</span></span>
        </div>
        <figure class="specimen">
          <img src="{{root}}assets/studio/counter.webp" width="780" height="735" alt="Pocketslip 1.3.1 Returns card showing Kestrelby Hardware $129.00 expiring tomorrow with 1-tap Counter Pass">
        </figure>
      </div>
    </div>
  </div>
</section>

<!-- BAND 2 · SIGNATURE CENTERPIECE #1 · RECEIPT X-RAY 2.0 (instrument: js/v3-instruments.js) -->
<section class="section section--rule" id="receipt-xray" aria-labelledby="xrayHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker"><span class="live-dot" aria-hidden="true"></span><span>Interactive Demo · Runs Locally in Your Browser</span></p>
        <h2 class="h2" id="xrayHeading">Test <span class="nowrap">Receipt X-Ray</span> <em>in three seconds.</em></h2>
      </div>
      <p class="lead">Switch fictional receipts or drag the optical scan line to watch on-device parsing lock totals, spot price jumps, flag return windows, and output a clean CSV row.</p>
    </div>
    <div id="receiptXrayStage" class="v3-mount" data-v3-mount="receipt-xray" data-default-receipt="vellorin" data-v3-reveal>
      {{xray:vellorin}}
    </div>
    <p class="demo-note">Fictional demo receipts shown. Inside <span class="nowrap">Pocketslip 1.3.1</span> on iPhone, Apple Vision OCR and SwiftData run entirely on your device.</p>
  </div>
</section>

<!-- BAND 3 · LIVE PORTFOLIO (app name + direct URL first) -->
<section class="section" aria-labelledby="portfolioHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker">Available on the App Store</p>
        <h2 class="h2" id="portfolioHeading">Three live apps. <em>Built for different rooms.</em></h2>
      </div>
      <p class="lead">A dark-room receipt instrument for your iPhone, a warm daylight paper studio for family coloring pages, and an offline strength training log with a 100% free Apple Watch companion.</p>
    </div>

    <div class="bento">
      <article class="card" data-v3-reveal aria-labelledby="cardPocketslip">
        <div class="card-body">
          <div class="app-head">
            <div class="app-icon"><img src="{{root}}assets/studio/pocketslip.webp" width="64" height="64" loading="lazy" alt="Pocketslip app icon"></div>
            <div>
              <h3 id="cardPocketslip">Pocketslip 1.3.1</h3>
              <span class="app-url">yuzastudios.com/<wbr>pocketslip</span>
            </div>
          </div>
          <p class="app-status"><span class="live-dot" aria-hidden="true"></span>Live on iPhone · Data Not Collected&nbsp;· By&nbsp;Yuza&nbsp;Studios</p>
          <p>Scan paper slips, stitch up to 10 photos, connect personal Outlook on device via PKCE, share price-hidden .pocketslip gift receipts, and track returns, 1-year warranties, and trips without a bank login.</p>
          <div class="slice-pair">
            <figure class="slice">
              <div class="slice-media"><img src="{{root}}assets/studio/trips.webp" width="720" height="637" loading="lazy" alt="Pocketslip 1.3.1 Trips screen grouping fictional Montreal Trip receipts totaling $412.60"></div>
              <figcaption><span>Smart Trips</span><span>Free CSV &amp; PDF</span></figcaption>
            </figure>
            <figure class="slice">
              <div class="slice-media"><img src="{{root}}assets/studio/outlook.webp" width="740" height="1252" loading="lazy" alt="Pocketslip 1.3.1 Email Capture screen showing on-device Outlook and Share from Gmail and Apple Mail"></div>
              <figcaption><span>Email Capture</span><span>Outlook + Share</span></figcaption>
            </figure>
          </div>
          <p class="fine">Free forever tier: <strong>5 scans or imports/mo</strong> + free CSV &amp; summary PDF. Optional Pro from <strong>US$4.99/mo</strong>, <strong>US$29.99/yr</strong> (7-day trial), or <strong>US$49.99 Lifetime</strong> (single account). App Store shows local currency.</p>
        </div>
        <div class="card-actions">
          <a class="btn btn-primary btn-sm" data-app-store-link href="{{ps_store}}">Get Pocketslip on the App Store</a>
          <a class="store-badge" data-app-store-link href="{{ps_store}}"><img src="{{root}}assets/badges/download-on-the-app-store.svg" width="120" height="40" loading="lazy" alt="Download on the App Store"></a>
          <a class="text-link" href="{{root}}pocketslip/" data-ct-hub>Explore Pocketslip <span aria-hidden="true">→</span></a>
          <a class="text-link text-link--muted" href="https://yuzastudios.com/pocketslip/privacy/">Privacy Policy</a>
        </div>
      </article>

      <article class="card card--paper" id="swirlbud-spotlight" data-v3-reveal aria-labelledby="cardSwirlbud">
        <div class="card-body">
          <div class="app-head">
            <div class="app-icon"><img src="{{root}}assets/studio/swirlbud.webp" width="64" height="64" loading="lazy" alt="Swirlbud app icon"></div>
            <div>
              <h3 id="cardSwirlbud">Swirlbud 1.1</h3>
              <span class="app-url">yuzastudios.com/<wbr>swirlbud</span>
            </div>
          </div>
          <p class="app-status"><span class="live-dot" aria-hidden="true"></span>For parents · iPhone &amp; iPad · Ages 5 and under</p>
          <p class="swirl-headline">Turn a photo your child loves into a coloring page.</p>
          <p>Your child sweeps a finger or Apple Pencil across the page and the photo's own colors come back.</p>
          <div class="swatch-ribbon">
            <div class="swatch-tray">
              <div class="swatch-pans" aria-hidden="true">
                <i class="swatch-pan swatch-pan--terracotta"></i>
                <i class="swatch-pan swatch-pan--marigold"></i>
                <i class="swatch-pan swatch-pan--sage"></i>
                <i class="swatch-pan swatch-pan--berry"></i>
                <i class="swatch-pan swatch-pan--ocean"></i>
              </div>
              <span class="swatch-caption"><span><span class="nowrap">No ads ·</span> <span class="nowrap">No accounts ·</span> <span class="nowrap">No tracking</span></span></span>
            </div>
          </div>
          <dl class="parent-dl">
            <div><dt>Free to start</dt><dd>Bundled sample pages and your first 3 own photos are free. Keep finished pages in the Album.</dd></div>
            <div><dt>Optional one-time unlock</dt><dd>Unlock Swirlbud is US$4.99 once behind a parent check. No subscription, Family Sharing included, Data Not Collected.</dd></div>
          </dl>
        </div>
        <div class="card-actions">
          <a class="btn btn-primary btn-sm" href="{{root}}swirlbud/">Explore Parent Guide <span aria-hidden="true">→</span></a>
          <a class="btn btn-secondary btn-sm" href="{{sb_store}}">View on the App Store</a>
          <a class="text-link text-link--muted" href="https://yuzastudios.com/swirlbud/privacy/">Privacy</a>
          <a class="text-link text-link--muted" href="https://yuzastudios.com/swirlbud/support/">Support</a>
        </div>
      </article>

      <article class="card" style="grid-column: 1 / -1; --accent: #C7F559; --accent-2: #B4E443; --accent-ink: #090B0A; --accent-text: #C7F559; --signal: #C7F559; --focus: #C7F559; --bg-surface: #151916; --bg: #090B0A" data-v3-reveal aria-labelledby="cardForge">
        <div class="tiers" style="align-items: center; column-gap: clamp(24px, 4vw, 56px)">
        <div class="card-body">
          <div class="app-head">
            <div class="app-icon"><img src="{{root}}assets/apps/icons/forge.webp" width="64" height="64" loading="lazy" alt="Forge Strength app icon"></div>
            <div>
              <h3 id="cardForge">Forge Strength</h3>
              <span class="app-url">yuzastudios.com/<wbr>forge</span>
            </div>
          </div>
          <p class="app-status"><span class="live-dot" aria-hidden="true"></span>Live on iPhone &amp; Apple&nbsp;Watch · Data Not Collected&nbsp;· By&nbsp;Yuza&nbsp;Studios</p>
          <p>Track working sets, weights, reps, and countdown rest timers on iPhone with a 100% free Apple Watch companion. No account, no ads, and Data Not Collected.</p>
          <p class="fine">Core logging and the Apple Watch companion are free, with optional Forge Plus monthly, yearly, or one-time Lifetime. App Store shows local currency and final price before confirmation. General workout logging only; not medical advice.</p>
        </div>
          <div class="slice-pair">
            <figure class="slice">
              <div class="slice-media"><img src="{{root}}assets/apps/forge/04-strength-trend.webp" width="640" height="1391" loading="lazy" style="object-position: center 37%" alt="Forge Strength Progress screen on iPhone with fictional weekly totals"></div>
              <figcaption><span>Weekly totals</span><span>iPhone</span></figcaption>
            </figure>
            <figure class="slice">
              <div class="slice-media" style="background: #000"><img src="{{root}}assets/apps/forge/watch-rest-ring.webp" width="416" height="496" loading="lazy" style="object-fit: contain" alt="Forge Strength Apple Watch countdown rest timer ring"></div>
              <figcaption><span>Rest ring</span><span>Apple Watch</span></figcaption>
            </figure>
          </div>
        </div>
        <div class="card-actions">
          <a class="btn btn-primary btn-sm" href="{{fg_store}}">Download on the App Store</a>
          <a class="text-link" href="{{root}}forge/">Explore Forge Strength <span aria-hidden="true">→</span></a>
          <a class="text-link text-link--muted" href="https://yuzastudios.com/forge/privacy/">Privacy Policy</a>
        </div>
      </article>
    </div>
  </div>
</section>

<!-- BAND 4 · STUDIO MANIFESTO LEDGER -->
<section class="section manifesto" aria-labelledby="manifestoHeading">
  <div class="container">
    <div class="manifesto-intro" data-v3-reveal>
      <div>
        <p class="kicker">Yuza Studios Standard</p>
        <h2 class="statement" id="manifestoHeading">Personal software <em>that stays on your device.</em></h2>
      </div>
      <dl class="telemetry" aria-label="Studio architecture">
        <div><dt>0</dt><dd>Yuza Studios servers</dd></div>
        <div><dt>0</dt><dd>Ad trackers or logins</dd></div>
        <div><dt>On-device</dt><dd>Native iOS craft</dd></div>
      </dl>
    </div>
    <ol class="principles">
      <li class="principle" data-v3-reveal>
        <span class="idx">01</span>
        <h3>Local-first architecture</h3>
        <p>Your receipts and family photos stay on your iPhone or iPad. Pocketslip runs deterministic Apple Vision OCR and local SwiftData storage with zero Yuza Studios servers, plus optional private Apple iCloud Sync on Pro and direct Outlook PKCE.</p>
      </li>
      <li class="principle" data-v3-reveal>
        <span class="idx">02</span>
        <h3>Portable exports and honest pricing</h3>
        <p>Many receipt apps gate CSV exports behind recurring logins. Pocketslip includes free CSV and summary PDF export from day one, plus a single-account Lifetime option. Swirlbud includes sample pages and your first 3 photos free, with one optional US$4.99 unlock behind a parent check, with Family Sharing included.</p>
      </li>
      <li class="principle" data-v3-reveal>
        <span class="idx">03</span>
        <h3>Zero clutter, zero ad tracking</h3>
        <p>Open any app and begin immediately with no account sign-up, no ad networks, and no tracking cookies on this site.</p>
      </li>
    </ol>
  </div>
</section>

<!-- BAND 5 · COMING SOON LAB LEDGER -->
<section class="section" aria-labelledby="labHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker">In the Lab</p>
        <h2 class="h2" id="labHeading">Coming soon from Yuza Studios</h2>
      </div>
      <p class="lead">Upcoming iPhone, iPad, and Apple Watch apps built to the same local-first bar.</p>
    </div>
    <ul class="ledger" data-v3-reveal>
      <li>
        <a class="ledger-row" href="{{root}}cantotalk/">
          <span class="app-icon app-icon--sm"><img src="{{root}}assets/apps/icons/cantotalk.webp" width="48" height="48" loading="lazy" alt="CantoTalk app icon"></span>
          <div class="ledger-info"><h3>CantoTalk</h3><span class="app-url">yuzastudios.com/cantotalk</span><p>Practice everyday Hong Kong Cantonese offline on iPhone and iPad. Planned for regions outside Mainland China.</p></div>
          <span class="ledger-end"><span class="pill">Coming soon</span><span class="ledger-arrow">Details <span aria-hidden="true">→</span></span></span>
        </a>
      </li>
      <li>
        <a class="ledger-row" href="{{root}}littleatlas/">
          <span class="app-icon app-icon--sm"><img src="{{root}}assets/apps/icons/little-atlas.webp" width="48" height="48" loading="lazy" alt="Little Atlas app icon"></span>
          <div class="ledger-info"><h3>Little Atlas</h3></div>
          <span class="ledger-end"><span class="pill">Coming soon</span><span class="ledger-arrow">Details <span aria-hidden="true">→</span></span></span>
        </a>
      </li>
      <li>
        <div class="ledger-row">
          <span class="app-icon app-icon--sm"><img src="{{root}}assets/apps/icons/new-game.webp" width="48" height="48" loading="lazy" alt="New game icon"></span>
          <div class="ledger-info"><h3>A new game</h3><p>An original game in development at Yuza Studios.</p></div>
          <span class="ledger-end"><span class="pill">Coming Soon</span></span>
        </div>
      </li>
    </ul>
  </div>
</section>
