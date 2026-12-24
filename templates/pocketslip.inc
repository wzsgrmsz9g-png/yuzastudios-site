<!-- HERO STAGE · Pocketslip 1.3.1 (live 1.3.1 including Share Gift PDF) -->
<section class="hero" aria-labelledby="psHeading">
  <div class="container hero-grid">
    <div class="hero-copy">
      <div class="app-strip">
        <div class="app-icon app-icon--sm"><img src="{{root}}assets/studio/pocketslip.webp" width="48" height="48" fetchpriority="high" alt="Pocketslip app icon"></div>
        <div class="app-meta">
          <strong>Pocketslip 1.3.1</strong>
          <span class="app-url">yuzastudios.com/pocketslip · iPhone</span>
        </div>
        <a class="chip" href="https://yuzastudios.com/pocketslip/privacy/">Privacy Policy <span aria-hidden="true">→</span></a>
      </div>
      <h1 class="h1" id="psHeading">Keep every receipt <em>organized on your iPhone.</em></h1>
      <p class="lead">Scan paper slips, stitch up to 10 photos, connect personal Outlook directly on device, share price-hidden Gift PDFs or .pocketslip gift receipts, and export clean CSV or summary PDF files free.</p>
      <div class="hero-cta" id="psHeroCtaRow">
        <a class="btn btn-primary" data-app-store-link href="{{ps_store}}">Download Free on the App Store</a>
        <a class="store-badge" data-app-store-link href="{{ps_store}}"><img src="{{root}}assets/badges/download-on-the-app-store.svg" width="120" height="40" alt="Download on the App Store"></a>
        <a class="btn btn-secondary" href="#ps-pricing">Compare Free vs. Pro</a>
      </div>
      <ul class="truth-strip" aria-label="Pocketslip core specifications">
        <li><svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>Zero Yuza Studios servers</li>
        <li><svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><polyline points="20 6 9 17 4 12"/></svg>5 free scans/mo + free CSV &amp; PDF</li>
        <li><svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>Data Not Collected</li>
      </ul>
    </div>
    <div class="specimen-solo">
      <figure class="specimen">
        <img src="{{root}}assets/studio/scan.webp" width="740" height="1252" fetchpriority="high" alt="Pocketslip Receipt X-Ray reading a fictional Vellorin Grocers receipt total of $52.40 with $2.50 tax on device">
      </figure>
      <div class="telemetry-card">
        <span class="tag">APPLE VISION OCR · ON DEVICE</span>
        <span class="val">2% Milk 4L +18% ($5.49 → $6.49)</span>
        <span class="sub">Local SwiftData price history · zero cloud lookup</span>
      </div>
    </div>
  </div>
</section>

<!-- ANSWER-FIRST GEO BLOCK -->
<section class="section--tight" aria-labelledby="psGeoHeading">
  <div class="container">
    <div class="geo-card" data-v3-reveal>
      <h2 class="h3" id="psGeoHeading">What is Pocketslip 1.3.1?</h2>
      <p>Pocketslip 1.3.1 by Yuza Studios is a private iPhone receipt scanner and return tracker that runs Apple Vision OCR and SwiftData storage locally with zero Yuza Studios servers. It requires no account and no bank login, includes 5 free scans per month plus free CSV, summary PDF, and price-hidden Gift PDF sharing, and declares Data Not Collected.</p>
    </div>
  </div>
</section>

<!-- SIGNATURE CENTERPIECE #1 · RECEIPT X-RAY 2.0 (instrument: js/v3-instruments.js) -->
<section class="section section--rule" id="receipt-xray" aria-labelledby="psXrayHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker"><span class="live-dot" aria-hidden="true"></span><span>Live Browser Simulator · Fictional Receipts</span></p>
        <h2 class="h2" id="psXrayHeading">Test <span class="nowrap">Receipt X-Ray</span> <em>on three sample slips.</em></h2>
      </div>
      <p class="lead">Switch receipts or drag the scan beam to watch deterministic on-device parsing capture totals, return deadlines, price changes, and free CSV output.</p>
    </div>
    <div id="receiptXrayStage" class="v3-mount" data-v3-mount="receipt-xray" data-default-receipt="kestrelby" data-v3-reveal>
      {{xray:kestrelby}}
    </div>
    <p class="demo-note">Fictional demo receipts shown. Inside Pocketslip 1.3.1 on iPhone, Apple Vision OCR and SwiftData run entirely on your device.</p>
  </div>
</section>

<!-- 4-MODE REAL-APP WALKTHROUGH -->
<section class="section" aria-labelledby="walkHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker">Real App Walkthrough</p>
        <h2 class="h2" id="walkHeading">Four everyday receipt jobs, <em>handled on device.</em></h2>
      </div>
      <p class="lead">Captured directly from Pocketslip on iPhone using fictional demo receipts.</p>
    </div>
    <div class="walk" data-v3-reveal>
      <div class="walk-tabs" role="tablist" aria-label="Pocketslip workflows" aria-orientation="vertical">
        <button type="button" class="walk-tab" role="tab" id="walkTabScan" aria-controls="walkPanel" data-walk="scan" aria-selected="true" tabindex="0" data-caption="Pocketslip Receipt X-Ray scanning a fictional Vellorin Grocers receipt ($52.40 total, $2.50 tax shown).">
          <span class="walk-num">01 · SCAN &amp; STITCH</span>
          <span class="walk-title">Scan and stitch up to 10 photos</span>
          <span class="walk-desc">Deterministic on-device Apple Vision OCR reads merchants, totals, tax shown, and local price shifts before you tap, with long-receipt stitching and Camera Roll Receipt Rescue.</span>
        </button>
        <button type="button" class="walk-tab" role="tab" id="walkTabEmail" aria-controls="walkPanel" data-walk="outlook" aria-selected="false" tabindex="-1" data-caption="Pocketslip Email Capture showing personal Outlook sync plus Share from Gmail and Apple Mail.">
          <span class="walk-num">02 · EMAIL CAPTURE</span>
          <span class="walk-title">Direct Outlook sync + Share from Gmail &amp; Mail</span>
          <span class="walk-desc">Connect personal Outlook, Hotmail, or Live.com directly from your iPhone via PKCE and iOS Keychain (Work/school Microsoft 365 may require IT approval). Share from Gmail &amp; Apple Mail today; direct 1-tap Gmail sync is planned for a future update.</span>
        </button>
        <button type="button" class="walk-tab" role="tab" id="walkTabReturns" aria-controls="walkPanel" data-walk="returns" aria-selected="false" tabindex="-1" data-caption="Pocketslip Returns and Warranties view tracking fictional return deadlines with a 1-tap Counter Pass.">
          <span class="walk-num">03 · RETURNS &amp; WARRANTIES</span>
          <span class="walk-title">Return and 1-year warranty alerts + Counter Pass</span>
          <span class="walk-desc">Track return, exchange, store-credit, and 1-year warranty deadlines with local 3-day and 1-day alerts plus a bright Counter Pass view at the checkout desk. Return and warranty dates are estimates — check store rules.</span>
        </button>
        <button type="button" class="walk-tab" role="tab" id="walkTabExport" aria-controls="walkPanel" data-walk="export" aria-selected="false" tabindex="-1" data-caption="Pocketslip Trips view grouping a fictional Montreal Trip ($412.60 across 4 receipts) with CSV and PDF export.">
          <span class="walk-num">04 · TRIPS &amp; FREE EXPORT</span>
          <span class="walk-title">Smart Trips + free CSV and summary PDF export</span>
          <span class="walk-desc">Group travel receipts opt-in on device with zero GPS tracking and export date-range CSV, line-items CSV, and summary PDF files with tax totals by type (sales tax, VAT, or GST/HST) free.</span>
        </button>
      </div>
      <div class="walk-stage" id="walkPanel" role="tabpanel" aria-labelledby="walkTabScan">
        <div class="walk-screen">
          <img class="is-shown" data-walk-img="scan" src="{{root}}assets/studio/scan.webp" width="740" height="1252" loading="lazy" alt="Pocketslip Receipt X-Ray scanning a fictional Vellorin Grocers receipt for $52.40">
          <img data-walk-img="outlook" src="{{root}}assets/studio/outlook.webp" width="740" height="1252" loading="lazy" alt="Pocketslip Email Capture showing personal Outlook, Apple Mail, and Share from Gmail">
          <img data-walk-img="returns" src="{{root}}assets/studio/returns.webp" width="740" height="1252" loading="lazy" alt="Pocketslip Returns and Warranties tracking fictional Meadowbrook Kids and Vellorin Grocers deadlines">
          <img data-walk-img="export" src="{{root}}assets/studio/export.webp" width="740" height="1252" loading="lazy" alt="Pocketslip Trips view grouping fictional Montreal Trip receipts with Export CSV and PDF">
        </div>
        <p class="walk-caption" id="walkCaption" aria-live="polite">Pocketslip Receipt X-Ray scanning a fictional Vellorin Grocers receipt ($52.40 total, $2.50 tax shown).</p>
      </div>
    </div>
  </div>
</section>

<!-- LIVE 1.3.1 SPOTLIGHT · PRICE-HIDDEN GIFT PDF & .pocketslip SHARING -->
<section class="section section--elevated" id="gift-receipts" aria-labelledby="giftHeading">
  <div class="container gift">
    <div class="gift-copy" data-v3-reveal>
      <p class="kicker">New in Pocketslip 1.3.1 · iPhone Share Sheet</p>
      <h2 class="h2" id="giftHeading">Turn any receipt into a gift receipt <em>without showing the price.</em></h2>
      <p class="lead">Open any saved receipt on iPhone, tap <strong>Share Receipt</strong>, switch on <strong>Hide prices (gift receipt)</strong>, add an optional note, and tap <strong>Share Gift PDF</strong> via Apple's native iOS Share Sheet (AirDrop, Messages, or Mail — zero Yuza Studios servers, no cloud links). <strong>The Gift PDF opens on Android, iPhone, or any computer — no app needed.</strong> Sending to another iPhone user? Choose <strong>Share to Pocketslip</strong> (<code>.pocketslip</code>) so recipients can preview via Quick Look and save free without counting against their 5-scan monthly limit.</p>
      <table class="gift-matrix">
        <caption class="sr-only">Fields stripped and kept in a Share Gift PDF or .pocketslip gift receipt</caption>
        <thead><tr><th scope="col">Receipt field</th><th scope="col">Gift PDF &amp; .pocketslip (1.3.1)</th></tr></thead>
        <tbody>
          <tr><th scope="row">Totals, subtotal, line prices, tax &amp; tip</th><td><span class="state state--strip">STRIPPED</span>Stripped automatically</td></tr>
          <tr><th scope="row">Payment method &amp; card last 4</th><td><span class="state state--strip">STRIPPED</span>Stripped automatically</td></tr>
          <tr><th scope="row">Original receipt photo &amp; extra pages</th><td><span class="state state--strip">STRIPPED</span>Omitted so printed prices never leak</td></tr>
          <tr><th scope="row">Store, date, items &amp; quantities</th><td><span class="state state--keep">KEPT</span>Kept for exchanges and records</td></tr>
          <tr><th scope="row">Detected return barcode, deadlines &amp; your note</th><td><span class="state state--keep">KEPT</span>Kept for the return counter</td></tr>
        </tbody>
      </table>
    </div>
    <div class="gift-panel" data-v3-reveal>
      <div class="gift-file" role="img" aria-label="Illustration of a fictional Kestrelby Hardware price-hidden Gift PDF and .pocketslip gift receipt">
        <div class="gift-file-head">
          <span class="gift-file-glyph" aria-hidden="true"></span>
          <div>
            <div class="gift-file-name">Gift-Receipt-Kestrelby.pdf</div>
            <div class="gift-file-meta">Gift PDF opens on any phone or computer (no app needed) · .pocketslip for iPhone · Zero Yuza Studios servers</div>
          </div>
        </div>
        <dl>
          <div><dt>STORE</dt><dd>Kestrelby Hardware</dd></div>
          <div><dt>DATE</dt><dd>Dec 7, 2026</dd></div>
          <div><dt>ITEM</dt><dd>Orbital Detail Sander (Qty 1)</dd></div>
          <div><dt>RETURN BY</dt><dd>Dec 21</dd></div>
          <div><dt>TOTAL</dt><dd class="hidden-val">Hidden</dd></div>
          <div><dt>CARD</dt><dd class="hidden-val">Hidden</dd></div>
        </dl>
      </div>
      <p class="scope-note"><strong>Scope &amp; store rules:</strong> <strong>Hide prices (gift receipt)</strong> applies to single-receipt <strong>Share Gift PDF</strong> and <strong>Share to Pocketslip</strong> (<code>.pocketslip</code>) shares when the toggle is on. Regular photo shares and multi-receipt summary PDF exports still show prices. Store return rules still apply — some retailers require the original receipt or payment card.</p>
      <div><a class="text-link" href="send-gift-receipt-without-price/">How to send a gift receipt without showing the price <span aria-hidden="true">→</span></a></div>
    </div>
  </div>
</section>

<!-- PRIVACY ARCHITECTURE SPLIT -->
<section class="section" aria-labelledby="psPrivacyHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker">Privacy Architecture</p>
        <h2 class="h2" id="psPrivacyHeading">Many receipt apps lock exports behind <em>cloud accounts and bank logins.</em></h2>
      </div>
      <p class="lead">Pocketslip runs Apple Vision OCR and local SwiftData storage directly on your iPhone with zero Yuza Studios servers.</p>
    </div>
    <div class="privacy-rows" data-v3-reveal>
      <div class="privacy-row">
        <span class="row-tag">LOCAL</span>
        <h3>On-device Apple Vision OCR + SwiftData</h3>
        <p>Scan, stitch, search, and export straight from your iPhone without creating a Pocketslip account or linking a bank card.</p>
      </div>
      <div class="privacy-row">
        <span class="row-tag">OPTIONAL</span>
        <h3>Direct Outlook PKCE &amp; private Apple iCloud Sync</h3>
        <p>Personal Outlook, Hotmail, and Live.com connect directly from your iPhone via PKCE (Work/school Microsoft 365 may require IT approval). Optional Pro Apple iCloud Sync stores copies solely in your own private iCloud container.</p>
      </div>
    </div>
  </div>
</section>

<!-- TRANSPARENT PRICING -->
<section class="section section--rule" id="ps-pricing" aria-labelledby="pricingHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker">Transparent Pricing</p>
        <h2 class="h2" id="pricingHeading">Start free. <em>Upgrade only if you need unlimited volume.</em></h2>
      </div>
      <p class="lead">CSV and summary PDF exports are included free from day one. App Store shows local currency.</p>
    </div>
    <div class="pricing" data-v3-reveal>
      <article class="price-card" aria-labelledby="freeTierHeading">
        <h3 id="freeTierHeading">Free Forever Tier</h3>
        <div class="price-figure">US$0</div>
        <ul class="check-list">
          <li>5 receipt scans or imports each month</li>
          <li>Free date-range CSV, line-items CSV &amp; summary PDF export</li>
          <li>2 active return and warranty reminders</li>
          <li>1 active trip + 1 category budget + 4 starter Ask prompts</li>
          <li>On-device Apple Vision OCR + local SwiftData storage</li>
          <li>Free Share Gift PDF &amp; .pocketslip gift receipts (saving a shared .pocketslip does not count toward monthly scans)</li>
        </ul>
        <a class="btn btn-secondary" data-app-store-link href="{{ps_store}}">Download Free on the App Store</a>
      </article>
      <article class="price-card price-card--pro" aria-labelledby="proTierHeading">
        <h3 id="proTierHeading">Optional Pocketslip Pro</h3>
        <div class="plan-toggle" role="group" aria-label="Pocketslip Pro billing">
          <button type="button" class="plan-btn" data-plan="monthly" data-price="US$4.99" data-unit="/mo" data-terms="Monthly subscription. Cancel anytime in Apple Account Settings." data-cta="Get Pocketslip on the App Store" aria-pressed="false"><strong>Monthly</strong><span>US$4.99/mo</span></button>
          <button type="button" class="plan-btn" data-plan="annual" data-price="US$29.99" data-unit="/yr" data-terms="Includes a 7-day free trial for eligible new subscribers." data-cta="Start 7-Day Free Trial on the App Store" aria-pressed="true"><strong>Annual</strong><span>US$29.99/yr</span></button>
          <button type="button" class="plan-btn" data-plan="lifetime" data-price="US$49.99" data-unit=" once" data-terms="One-time purchase for a single Apple Account. No renewal. Family Sharing OFF." data-cta="Get Pocketslip on the App Store" aria-pressed="false"><strong>Lifetime</strong><span>US$49.99 once</span></button>
        </div>
        <div class="price-figure" id="proPriceFigure" aria-live="polite">US$29.99<span class="price-unit">/yr</span></div>
        <p class="price-sub" id="proPriceSub">Includes a 7-day free trial for eligible new subscribers.</p>
        <ul class="check-list">
          <li>Unlimited paper scans, PDF imports, and Outlook email capture</li>
          <li>Unlimited trips and budgets, plus more return and warranty reminders</li>
          <li>Unlimited Ask prompts and local item price history across stores</li>
          <li>Accountant Pack (ZIP) bundles and optional private Apple iCloud Sync</li>
          <li>Lifetime is a single-account one-time purchase (Family Sharing OFF)</li>
        </ul>
        <a class="btn btn-primary" id="proCta" data-app-store-link href="{{ps_store}}">Start 7-Day Free Trial on the App Store</a>
      </article>
    </div>
    <div class="disclosure">
      <p><strong>Pricing, privacy &amp; scope:</strong> Subscriptions auto-renew until canceled in Apple Account Settings at least 24 hours before the current period or trial ends. App Store shows local currency (US$4.99/mo, US$29.99/yr with a 7-day free trial for eligible new subscribers, or US$49.99 Lifetime single-account, Family Sharing OFF). Apple's Standard EULA applies. Receipt parsing runs locally on your iPhone using deterministic Apple Vision OCR and SwiftData with zero Yuza Studios servers; optional Pro Apple iCloud Sync uses your private Apple iCloud, and personal Outlook, Hotmail, and Live.com sync connects directly from your iPhone via PKCE (Work/school Microsoft 365 may require IT approval). Share from Gmail &amp; Apple Mail today; direct 1-tap Gmail sync is planned for a future update. Return and warranty dates are estimates — check store rules. Store return rules still apply — some retailers require the original receipt or payment card. <strong>For personal records only; not tax, legal, or financial advice.</strong></p>
      <p class="disclosure-actions"><a class="disclosure-link" href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Read Apple’s Standard EULA <span aria-hidden="true">→</span></a></p>
      <p class="disclosure-actions"><a class="disclosure-link" href="https://yuzastudios.com/pocketslip/privacy/">Read the Pocketslip Privacy Policy <span aria-hidden="true">→</span></a></p>
    </div>
  </div>
</section>

<!-- VISIBLE FAQ (rendered from FAQPage JSON-LD for exact parity) -->
<section class="section section--rule" aria-labelledby="psFaqHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <h2 class="h2" id="psFaqHeading">Frequently asked questions</h2>
      </div>
    </div>
    {{faq}}
  </div>
</section>

<!-- PROTECTED GOOGLE-INDEXED GUIDES -->
<section class="section--tight section--rule" aria-labelledby="guidesHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker">Guides &amp; Workflows</p>
        <h2 class="h2" id="guidesHeading">Practical iPhone receipt guides</h2>
      </div>
    </div>
    <ul class="ledger" data-v3-reveal>
      <li>
        <a class="ledger-row" href="private-receipt-scanner/">
          <span class="ledger-idx">01</span>
          <div class="ledger-info"><span class="ledger-tag">Privacy Guide</span><h3>Private iPhone Receipt Scanner (No Account)</h3></div>
          <span class="ledger-end"><span class="ledger-arrow">Read guide <span aria-hidden="true">→</span></span></span>
        </a>
      </li>
      <li>
        <a class="ledger-row" href="holiday-return-tracker/">
          <span class="ledger-idx">02</span>
          <div class="ledger-info"><span class="ledger-tag">Returns &amp; Warranties</span><h3>iPhone Holiday Return &amp; Warranty Tracker</h3></div>
          <span class="ledger-end"><span class="ledger-arrow">Read guide <span aria-hidden="true">→</span></span></span>
        </a>
      </li>
      <li>
        <a class="ledger-row" href="tax-receipt-csv-export/">
          <span class="ledger-idx">03</span>
          <div class="ledger-info"><span class="ledger-tag">CSV &amp; PDF Export</span><h3>Scan Receipts to CSV &amp; PDF for Tax Prep</h3></div>
          <span class="ledger-end"><span class="ledger-arrow">Read guide <span aria-hidden="true">→</span></span></span>
        </a>
      </li>
      <li>
        <a class="ledger-row" href="offline-receipt-scanner-no-subscription/">
          <span class="ledger-idx">04</span>
          <div class="ledger-info"><span class="ledger-tag">Offline &amp; Lifetime</span><h3>Offline iPhone Receipt Scanner (No Subscription)</h3></div>
          <span class="ledger-end"><span class="ledger-arrow">Read guide <span aria-hidden="true">→</span></span></span>
        </a>
      </li>
      <li>
        <a class="ledger-row" href="expensify-dext-alternative-iphone/">
          <span class="ledger-idx">05</span>
          <div class="ledger-info"><span class="ledger-tag">Switcher Comparison</span><h3>Expensify &amp; Dext Alternative for Personal iPhone Receipts</h3></div>
          <span class="ledger-end"><span class="ledger-arrow">Read guide <span aria-hidden="true">→</span></span></span>
        </a>
      </li>
      <li>
        <a class="ledger-row" href="send-gift-receipt-without-price/">
          <span class="ledger-idx">06</span>
          <div class="ledger-info"><span class="ledger-tag">Gift Receipts</span><h3>Send a Gift Receipt Without Showing the Price</h3></div>
          <span class="ledger-end"><span class="ledger-arrow">Read guide <span aria-hidden="true">→</span></span></span>
        </a>
      </li>
    </ul>
  </div>
</section>

<div class="mobile-get-bar" id="mobileGetBar" role="region" aria-label="Download Pocketslip" aria-hidden="true">
  <div class="mobile-get-left">
    <span class="app-icon app-icon--xs"><img src="{{root}}assets/studio/pocketslip.webp" width="40" height="40" alt=""></span>
    <div class="mobile-get-meta">
      <strong>Pocketslip 1.3.1</strong>
      <span>Free · Data Not Collected</span>
    </div>
  </div>
  <a class="btn btn-primary btn-sm" data-app-store-link href="{{ps_store}}" tabindex="-1">GET</a>
</div>
