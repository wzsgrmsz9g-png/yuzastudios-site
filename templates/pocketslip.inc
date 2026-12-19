<section class="hero-stage">
  <div class="hero-bg-plate" aria-hidden="true"></div>
  <div class="hero-bg-scrim" aria-hidden="true"></div>
  <div class="container hero-grid">
    <div class="hero-copy">
      <div class="ps-hero-top-row">
        <div class="app-icon-tile" style="width:48px;height:48px;border-radius:12px;">
          <img src="/assets/studio/pocketslip.webp" width="48" height="48" alt="Pocketslip app icon">
        </div>
        <span class="badge badge-live"><span class="live-dot"></span> Pocketslip 1.3</span>
        <a class="ps-privacy-quick" href="/pocketslip/privacy/">Privacy Policy →</a>
      </div>

      <h1 class="h1-editorial">Paper receipts, neatly organized on your iPhone.</h1>
      <p class="lead-copy">Scan paper slips, import PDFs or connect Outlook in one tap. Track returns, warranties and trips without a bank login.</p>

      <div class="hero-cta-row" id="psHeroCtaRow">
        <a class="btn btn-primary" data-app-store-link href="{{store}}">Download Free on the App Store</a>
        <a class="btn btn-secondary" href="#ps-pricing">See Free vs. Pro</a>
      </div>

      <div class="trust-chips">
        <span class="trust-chip">
          <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
          Data Not Collected
        </span>
        <span class="trust-chip">
          <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
          Zero Yuza Studios Servers
        </span>
        <span class="trust-chip">
          <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg>
          5 Free Scans/Mo + Free CSV &amp; PDF
        </span>
      </div>
    </div>

    <div class="hero-visual">
      <div class="ui-showcase-frame scan-frame">
        <div class="ui-showcase-inner">
          <img src="/assets/studio/scan.webp" width="740" height="1252" alt="Receipt X-Ray reads the total and tax on a fictional Vellorin Grocers receipt">
        </div>
      </div>
      <div class="ui-caption-pill">
        <span class="live-dot"></span>
        <span><strong>No Pocketslip account, no bank login</strong> · Local SwiftData storage</span>
      </div>
    </div>
  </div>
</section>

<!-- INTERACTIVE 4-TAB FEATURE SWITCHER -->
<section class="section">
  <div class="container">
    <div class="section-head">
      <div>
        <p class="kicker">Interactive Walkthrough</p>
        <h2 class="h2-editorial">See how Pocketslip works on your iPhone</h2>
      </div>
      <p class="lead-copy section-summary">Explore four everyday tasks with fictional receipts from Pocketslip 1.3.</p>
    </div>

    <div class="switcher-shell">
      <div class="switcher-tabs" id="switcherTabs" role="tablist" aria-label="Pocketslip features" aria-orientation="vertical">
        <button class="feat-tab" id="feat-tab-scan" role="tab" data-feat="scan" aria-controls="feat-panel" aria-selected="false" aria-label="01 Scan and Stitch" tabindex="-1">
          <span class="feat-tab-short"><span class="feat-tab-num">01</span>Scan</span>
          <span class="feat-tab-kicker">01 · Receipt X-Ray &amp; Stitch</span>
          <span class="feat-tab-title">Scan &amp; Stitch up to 10 photos</span>
          <span class="feat-tab-desc">See totals, tax shown, and price shifts before you snap with deterministic on-device Apple Vision OCR, long-receipt stitching, and Camera Roll Receipt Rescue.</span>
        </button>

        <button class="feat-tab" id="feat-tab-outlook" role="tab" data-feat="outlook" aria-controls="feat-panel" aria-selected="true" aria-label="02 Outlook Sync and Email Capture" tabindex="0">
          <span class="feat-tab-short"><span class="feat-tab-num">02</span>Email</span>
          <span class="feat-tab-kicker">02 · Direct Email Capture</span>
          <span class="feat-tab-title">1-Tap Outlook Sync + Share from Gmail &amp; Mail</span>
          <span class="feat-tab-desc">Connect personal Outlook, Hotmail, or Live.com on device via PKCE + Keychain (Work/school Microsoft 365 may require IT approval). Share from Gmail &amp; Apple Mail today; direct 1-tap Gmail sync is planned for a future update.</span>
        </button>

        <button class="feat-tab" id="feat-tab-returns" role="tab" data-feat="returns" aria-controls="feat-panel" aria-selected="false" aria-label="03 Returns and 1-Year Warranties" tabindex="-1">
          <span class="feat-tab-short"><span class="feat-tab-num">03</span>Returns</span>
          <span class="feat-tab-kicker">03 · Deadlines &amp; Counter Pass</span>
          <span class="feat-tab-title">Return &amp; 1-Year Warranty Alerts</span>
          <span class="feat-tab-desc">Track return, exchange, store-credit, and 1-year warranty deadlines with 3-day and 1-day local alerts plus 1-tap Counter Pass at the till. Hints are estimates — check store rules.</span>
        </button>

        <button class="feat-tab" id="feat-tab-export" role="tab" data-feat="export" aria-controls="feat-panel" aria-selected="false" aria-label="04 Free CSV and PDF Export" tabindex="-1">
          <span class="feat-tab-short"><span class="feat-tab-num">04</span>Export</span>
          <span class="feat-tab-kicker">04 · Trips &amp; Tax Prep</span>
          <span class="feat-tab-title">Free CSV &amp; Summary PDF Export</span>
          <span class="feat-tab-desc">Group travel receipts opt-in on device with zero GPS and export clean date-range CSV and summary PDF files with tax totals anytime — included free.</span>
        </button>
      </div>

      <div class="switcher-stage" tabindex="0" id="feat-panel" role="tabpanel" aria-labelledby="feat-tab-outlook">
        <div class="switcher-frame">
          <div class="switcher-screen" id="switcherScreen" data-screen-theme="dark">
            <img data-feat-img="scan" src="/assets/studio/scan.webp" width="740" height="1252" alt="Pocketslip Receipt X-Ray scanning Vellorin Grocers receipt for $52.40 with $2.50 tax shown">
            <img class="is-shown" data-feat-img="outlook" src="/assets/studio/outlook.webp" width="740" height="1252" alt="Pocketslip Auto-Email Capture showing Outlook 1-Tap Auto-Save, Apple Mail, Share from Gmail, and Any Email App">
            <img data-feat-img="returns" src="/assets/studio/returns.webp" width="740" height="1252" alt="Pocketslip Returns and Warranties view showing Meadowbrook Kids 5-day return window ($64.00) and Vellorin Grocers 21-day return window ($184.60) with 1-tap Counter Pass buttons">
            <img data-feat-img="export" src="/assets/studio/export.webp" width="740" height="1252" alt="Pocketslip Trips screen showing Montreal Trip with 4 receipts totaling $412.60 and $21.40 tax shown">
          </div>
        </div>
        <p class="switcher-note" id="featCaption" aria-live="polite">{{notes}}</p>
      </div>
    </div>
  </div>
</section>

<!-- FREE VS. PRO PRICING -->
<section class="section-tight" id="ps-pricing" style="border-top:1px solid var(--border-subtle);background:rgba(13,19,34,0.5);">
  <div class="container">
    <div class="section-head">
      <div>
        <p class="kicker">Transparent Pricing</p>
        <h2 class="h2-editorial">Start free. Upgrade only if you need more.</h2>
      </div>
      <p class="lead-copy section-summary">Many receipt apps lock exports behind monthly accounts. Pocketslip includes free CSV and summary PDF export right from day one.</p>
    </div>

    <div class="pricing-grid">
      <article class="price-card">
        <div style="display:grid;gap:14px;">
          <div>
            <span class="badge badge-soon">Free Forever Tier</span>
            <div class="price-figure">US$0</div>
            <p class="price-sub">No Pocketslip account, no bank login, no credit card required.</p>
          </div>
          <ul class="check-list">
            <li>5 receipt scans or imports each month</li>
            <li>Free CSV &amp; summary PDF export anytime</li>
            <li>2 active return &amp; warranty reminders</li>
            <li>1 active trip + 1 category budget</li>
            <li>4 starter Ask prompts on your saved receipts</li>
            <li>On-device Apple Vision OCR + local SwiftData storage</li>
          </ul>
        </div>
        <a class="btn btn-secondary" data-app-store-link href="{{store}}">Download Free on the App Store</a>
      </article>

      <article class="price-card price-card-pro">
        <div style="display:grid;gap:16px;">
          <div>
            <span class="badge badge-gold">Optional Pro Upgrade</span>
            <div class="price-figure" id="proPriceFigure" aria-live="polite">US$29.99<span style="font-size:0.5em;color:var(--ink-secondary);font-weight:500;">/yr</span></div>
            <p class="price-sub" id="proPriceSub">Includes a 7-day free trial for eligible new subscribers.</p>
          </div>

          <div class="pro-tier-pills" role="group" aria-label="Compare Pocketslip Pro plans">
            <button type="button" class="pro-tier-pill" data-plan="monthly" data-price="US$4.99" data-unit="/mo" data-terms="Monthly subscription. Cancel in Apple Account Settings." aria-pressed="false">
              <strong>US$4.99</strong>
              <span>Monthly</span>
            </button>
            <button type="button" class="pro-tier-pill" data-plan="annual" data-price="US$29.99" data-unit="/yr" data-terms="Includes a 7-day free trial for eligible new subscribers." aria-pressed="true">
              <strong>US$29.99/yr</strong>
              <span>7-day free trial</span>
            </button>
            <button type="button" class="pro-tier-pill" data-plan="lifetime" data-price="US$49.99" data-unit=" once" data-terms="Single-account purchase. No renewal. Family Sharing OFF." aria-pressed="false">
              <strong>US$49.99</strong>
              <span>Lifetime · 1 account</span>
            </button>
          </div>

          <ul class="check-list">
            <li>Unlimited paper scans, PDF imports, and email auto-capture</li>
            <li>Unlimited return &amp; 1-year warranty reminders + trips &amp; budgets</li>
            <li>Unlimited Ask prompts &amp; item price history across stores</li>
            <li>Optional private Apple iCloud Sync across your own devices</li>
            <li>Lifetime is a single-account one-time purchase (Family Sharing OFF)</li>
          </ul>
        </div>
        <a id="proCta" class="btn btn-primary" data-app-store-link href="{{store}}">Start 7-Day Free Trial on the App Store</a>
      </article>
    </div>

    <div class="legal-disclosure-box">
      <strong>Pricing, privacy &amp; scope:</strong> Subscriptions auto-renew until canceled in Apple Account Settings at least 24 hours before the current period or trial ends. See local pricing shown on the App Store (US$4.99/mo, US$29.99/yr with a 7-day free trial, or US$49.99 Lifetime single-account, Family Sharing OFF). Receipt parsing runs locally on your iPhone using deterministic Apple Vision OCR and SwiftData with zero Yuza Studios servers; optional Pro Apple iCloud Sync uses your private Apple iCloud, and Outlook/Hotmail/Live.com sync connects directly from your iPhone via PKCE (Work/school Microsoft 365 may require IT approval). Share from Gmail &amp; Apple Mail today. Return and warranty dates are estimates — check store rules. <strong>For personal records only; not tax, legal, or financial advice.</strong><div><a class="legal-privacy-link" href="/pocketslip/privacy/">Read the Pocketslip Privacy Policy →</a></div>
    </div>
  </div>
</section>

<!-- 3 LIVE SEO GUIDES -->
<section class="section">
  <div class="container">
    <div class="section-head">
      <div>
        <p class="kicker">Guides &amp; Workflows</p>
        <h2 class="h2-editorial">Deep-dive receipt guides</h2>
      </div>
      <p class="lead-copy section-summary">Practical iPhone guides for private scanning, holiday returns, and clean tax-prep exports.</p>
    </div>

    <div class="guides-grid">
      <a class="guide-card" href="/pocketslip/private-receipt-scanner/">
        <div style="display:grid;gap:10px;">
          <span class="badge badge-soon" style="width:fit-content;">Privacy Guide</span>
          <h3>Private iPhone Receipt Scanner (No Account)</h3>
          <p>How on-device Apple Vision OCR and direct Outlook sync keep receipts off Yuza Studios servers.</p>
        </div>
        <span class="guide-cta">Read guide →</span>
      </a>

      <a class="guide-card" href="/pocketslip/holiday-return-tracker/">
        <div style="display:grid;gap:10px;">
          <span class="badge badge-soon" style="width:fit-content;">Returns &amp; Warranties</span>
          <h3>iPhone Holiday Return &amp; Warranty Tracker</h3>
          <p>Catch gift return windows and 1-year warranties with 3-day and 1-day alerts plus Counter Pass.</p>
        </div>
        <span class="guide-cta">Read guide →</span>
      </a>

      <a class="guide-card" href="/pocketslip/tax-receipt-csv-export/">
        <div style="display:grid;gap:10px;">
          <span class="badge badge-soon" style="width:fit-content;">CSV &amp; PDF Export</span>
          <h3>Scan Receipts to CSV &amp; PDF for Tax Prep</h3>
          <p>Turn paper slips and email receipts into clean date-range CSV and summary PDF files free.</p>
        </div>
        <span class="guide-cta">Read guide →</span>
      </a>
    </div>
  </div>
</section>
