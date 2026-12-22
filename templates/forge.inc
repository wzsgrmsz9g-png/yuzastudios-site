<!-- ANODIZED IRON HERO · Forge Strength 1.3 (COMING SOON: no store badge, no apps.apple.com links) -->
<section class="hero" aria-labelledby="forgeHeading">
  <div class="container hero-grid">
    <div class="hero-copy">
      <div class="app-strip">
        <div class="app-icon app-icon--sm"><img src="{{root}}assets/apps/icons/forge.webp" width="48" height="48" fetchpriority="high" alt="Forge Strength app icon"></div>
        <div class="app-meta">
          <strong>Forge Strength 1.3</strong>
          <span class="app-url">yuzastudios.com/forge · iPhone &amp; Apple Watch</span>
        </div>
      </div>
      <h1 class="h1" id="forgeHeading">Offline barbell and dumbbell logging, <em>built for real gyms.</em></h1>
      <p class="lead">Track working sets, weights, reps, and countdown rest timers on iPhone with a 100% free Apple Watch companion. No account, no ads, and Data Not Collected.</p>
      <div class="hero-cta">
        <span class="pill pill-status">Coming soon to the App Store</span>
        <!-- LAUNCH-DAY SWAP: <a class="btn btn-primary" data-app-store-link href="https://apps.apple.com/app/apple-store/id6816285160?pt=119193405&amp;ct=forge-ny-web&amp;mt=8">Download Forge Strength Free on the App Store</a> -->
        <a class="btn btn-secondary" href="#forge-demo">Try the Offline Set &amp; Timer Demo <span aria-hidden="true">↓</span></a>
      </div>
      <div class="hero-links">
        <a class="text-link" href="privacy/">Forge Strength Privacy Policy <span aria-hidden="true">→</span></a>
        <a class="text-link" href="support/">Support <span aria-hidden="true">→</span></a>
      </div>
    </div>
    <div class="forge-duo">
      <figure class="specimen">
        <img src="{{root}}assets/apps/forge/01-log-every-set.webp" width="640" height="1391" fetchpriority="high" alt="Forge Strength 1.3 iPhone workout screen logging fictional barbell sets with weight and reps">
      </figure>
      <figure class="specimen specimen--watch">
        <img src="{{root}}assets/apps/forge/watch-active-set.webp" width="416" height="496" alt="Forge Strength 1.3 Apple Watch active set screen logging a fictional working set">
      </figure>
    </div>
  </div>
</section>

<!-- ANSWER-FIRST GEO BLOCK -->
<section class="section--tight" aria-labelledby="forgeGeoHeading">
  <div class="container">
    <div class="geo-card" data-v3-reveal>
      <h2 class="h3" id="forgeGeoHeading">What is Forge Strength by Yuza Studios?</h2>
      <p>Forge Strength by Yuza Studios is an offline-first strength training logbook for iPhone and Apple Watch. Lifters log sets, weights, reps, and rest timers without an account, ads, or third-party servers, backed by Apple's Data Not Collected privacy label. Core logging and the Apple Watch companion are free, with optional Forge Plus monthly, yearly, or one-time Lifetime.</p>
    </div>
  </div>
</section>

<!-- SIGNATURE CENTERPIECE #3 · OFFLINE SET & REST-TIMER INSTRUMENT (instrument: js/v3-instruments.js) -->
<section class="section section--rule" id="forge-demo" aria-labelledby="forgeDemoHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker"><span class="live-dot" aria-hidden="true"></span><span>Interactive Demo · Runs Locally in Your Browser</span></p>
        <h2 class="h2" id="forgeDemoHeading">Feel a clean set log <em>and rest timer.</em></h2>
      </div>
      <p class="lead">Check off fictional sets from the free Home Gym Muscle Builder, test the countdown rest timer, and inspect a 4-week strength trend.</p>
    </div>
    <div id="forgeDemoStage" class="v3-mount" data-v3-mount="forge-demo" data-v3-reveal>
      <div class="v3-fallback fd-fallback" data-v3-fallback>
        <div class="fd-log">
          <div class="fd-session"><span>Home Gym Muscle Builder · Upper A (Fictional Demo)</span><span>OFFLINE · ON DEVICE</span></div>
          <div class="fd-ex">
            <h3>Barbell Bench Press</h3>
            <p class="meta">Target: 3 × 6–8 · Last session: 165 lb × 7, 7, 7</p>
            <table class="fd-sets">
              <caption class="sr-only">Barbell Bench Press sets</caption>
              <thead><tr><th scope="col">Set</th><th scope="col">Weight</th><th scope="col">Reps</th><th scope="col">Status</th></tr></thead>
              <tbody>
                <tr><td>1</td><td>165 lb</td><td>8</td><td>Logged</td></tr>
                <tr><td>2</td><td>165 lb</td><td>8</td><td>Logged</td></tr>
                <tr><td>3</td><td>165 lb</td><td>8</td><td>Logged</td></tr>
              </tbody>
            </table>
            <p class="fd-hint">Next session hint: all sets hit 8 reps. Consider adding 5 lb next workout.</p>
          </div>
          <div class="fd-ex">
            <h3>Dumbbell Row</h3>
            <p class="meta">Target: 3 × 8–10 · Last session: 60 lb × 9, 9, 8</p>
          </div>
        </div>
        <div class="fd-side">
          <div class="fd-timer">
            <svg width="120" height="120" viewBox="0 0 120 120" role="img" aria-label="Rest timer ring at 1:30">
              <circle cx="60" cy="60" r="50" fill="none" stroke="#232925" stroke-width="9"/>
              <circle cx="60" cy="60" r="50" fill="none" stroke="#C7F559" stroke-width="9" stroke-linecap="round" stroke-dasharray="314.16" stroke-dashoffset="0" transform="rotate(-90 60 60)"/>
            </svg>
            <div>
              <h3>Rest Timer</h3>
              <div class="fd-readout">1:30</div>
              <ul class="fd-presets" aria-label="Rest presets"><li>60s</li><li class="is-active">90s</li><li>120s</li></ul>
            </div>
          </div>
          <figure class="fd-trend">
            <h3>Last 4 weeks · Free tier</h3>
            <svg width="320" height="132" viewBox="0 0 320 132" role="img" aria-label="Fictional estimated strength trend: week 1 185 lb, week 2 190 lb, week 3 195 lb, week 4 202 lb">
              <line x1="16" y1="108" x2="304" y2="108" stroke="rgba(245,247,246,0.17)" stroke-width="1"/>
              <rect x="34" y="69" width="40" height="39" rx="6" fill="rgba(199,245,89,0.22)"/>
              <rect x="106" y="56" width="40" height="52" rx="6" fill="rgba(199,245,89,0.32)"/>
              <rect x="178" y="43" width="40" height="65" rx="6" fill="rgba(199,245,89,0.44)"/>
              <rect x="250" y="25" width="40" height="83" rx="6" fill="#C7F559"/>
              <polyline points="54,69 126,56 198,43 270,25" fill="none" stroke="#F5F7F6" stroke-width="1.5" stroke-dasharray="3 4"/>
              <g fill="#C2CAC6" font-family="JetBrains Mono, monospace" font-size="12" text-anchor="middle">
                <text x="54" y="62">185</text><text x="126" y="49">190</text><text x="198" y="36">195</text><text x="270" y="18" fill="#F5F7F6">202</text>
              </g>
              <g fill="#8F9A94" font-family="JetBrains Mono, monospace" font-size="12" text-anchor="middle">
                <text x="54" y="126">Wk 1</text><text x="126" y="126">Wk 2</text><text x="198" y="126">Wk 3</text><text x="270" y="126">Wk 4</text>
              </g>
            </svg>
            <figcaption>Weekly volume &amp; estimated strength trend (built strictly from sets you logged) · fictional demo figures in lb</figcaption>
          </figure>
        </div>
      </div>
    </div>
    <p class="demo-note">Fictional workout demo only. General workout logging only; not medical advice.</p>
  </div>
</section>

<!-- APPLE WATCH COMPANION SHOWCASE -->
<section class="section section--elevated" aria-labelledby="watchHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker">100% Free Apple Watch Companion · No Watch Paywall</p>
        <h2 class="h2" id="watchHeading">What you can do free on Apple Watch <em>in Forge Strength 1.3</em></h2>
      </div>
      <p class="lead">Every Apple Watch logging and rest-timer feature is included in the free tier with no subscription required.</p>
    </div>
    <ul class="watch-strip" data-v3-reveal>
      <li><figure><div class="specimen specimen--watch"><img src="{{root}}assets/apps/forge/watch-active-set.webp" width="416" height="496" loading="lazy" alt="Forge Strength 1.3 Apple Watch active set screen with fictional weight and reps"></div><figcaption>Active set</figcaption></figure></li>
      <li><figure><div class="specimen specimen--watch"><img src="{{root}}assets/apps/forge/watch-rest-ring.webp" width="416" height="496" loading="lazy" alt="Forge Strength 1.3 Apple Watch countdown rest timer ring"></div><figcaption>Rest ring</figcaption></figure></li>
      <li><figure><div class="specimen specimen--watch"><img src="{{root}}assets/apps/forge/watch-workout-done.webp" width="416" height="496" loading="lazy" alt="Forge Strength 1.3 Apple Watch workout complete summary with fictional totals"></div><figcaption>Workout done</figcaption></figure></li>
    </ul>
  </div>
</section>

<!-- FREE CORE vs OPTIONAL FORGE PLUS (pre-launch, no prices) -->
<section class="section" aria-labelledby="tiersHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker">Core 1.3 Capabilities</p>
        <h2 class="h2" id="tiersHeading">Free core logging and <em>a 100% free Apple Watch app.</em></h2>
      </div>
    </div>
    <div class="tiers" data-v3-reveal>
      <article class="tier" aria-labelledby="tierFree">
        <span class="tier-tag">Free in Forge Strength 1.3</span>
        <h3 id="tierFree">Free core</h3>
        <ul class="check-list">
          <li>Unlimited workout logging (your history is never deleted)</li>
          <li>100% free Apple Watch companion (log weight and reps, countdown rest timer with rest-end haptic, automatic iPhone sync, optional Apple Health workout, heart-rate, and Activity rings sync)</li>
          <li>122 built-in barbell, dumbbell, machine, and bodyweight exercises</li>
          <li>4-session Home Gym Muscle Builder (Upper/Lower A &amp; B), 3 starter plans, and up to 2 custom workouts</li>
          <li>Last-session reference, plain fixed-rule next-load hint, weekly totals, and your last 4 weeks of strength trend</li>
          <li>Optional private Apple iCloud sync for plan templates plus local JSON backup and restore</li>
        </ul>
      </article>
      <article class="tier tier--plus" aria-labelledby="tierPlus">
        <span class="tier-tag">Optional Forge Plus (1.3)</span>
        <h3 id="tierPlus">Forge Plus</h3>
        <ul class="check-list">
          <li>Unlimited custom workouts and training programs</li>
          <li>Full all-time chart history across every logged lift</li>
          <li>Paste-a-Session text import (1 session at a time)</li>
          <li>Rest-pause and drop sets plus a barbell plate calculator</li>
          <li>Available as Monthly, Yearly (with a 7-day free trial for eligible new subscribers), or one-time Lifetime (single Apple Account; Family Sharing not included; no subscription). Local pricing appears on the App Store at launch.</li>
        </ul>
        <!-- LAUNCH-DAY PRICING SWAP: Monthly: US$4.99/mo · Yearly: US$29.99/yr with 7-day free trial for eligible new subscribers · Lifetime: US$49.99 one-time purchase, single Apple Account, Family Sharing not included. -->
      </article>
    </div>
    <div class="disclosure">
      <p>Coming soon to the App Store. Subscriptions auto-renew unless canceled in Apple Account Settings at least 24 hours before the current period or trial ends. App Store shows local currency before confirmation. Apple's Standard EULA applies. General workout logging only; not medical advice.</p>
    </div>
  </div>
</section>

<!-- NEW YEAR'S SEO/GEO GUIDES -->
<section class="section--tight section--rule" aria-labelledby="forgeGuidesHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <p class="kicker">Guides</p>
        <h2 class="h2" id="forgeGuidesHeading">Forge Strength guides</h2>
      </div>
    </div>
    <ul class="ledger" data-v3-reveal>
      <li>
        <a class="ledger-row" href="offline-workout-tracker/">
          <span class="ledger-idx">01</span>
          <div class="ledger-info"><span class="ledger-tag">Offline Logging</span><h3>Offline Workout Tracker for iPhone (No Account, No Ads)</h3></div>
          <span class="ledger-end"><span class="ledger-arrow">Read guide <span aria-hidden="true">→</span></span></span>
        </a>
      </li>
      <li>
        <a class="ledger-row" href="free-apple-watch-workout-tracker/">
          <span class="ledger-idx">02</span>
          <div class="ledger-info"><span class="ledger-tag">Apple Watch</span><h3>Free Apple Watch Strength &amp; Barbell Tracker</h3></div>
          <span class="ledger-end"><span class="ledger-arrow">Read guide <span aria-hidden="true">→</span></span></span>
        </a>
      </li>
    </ul>
  </div>
</section>

<!-- VISIBLE HUB FAQ (rendered from FAQPage JSON-LD for exact parity) -->
<section class="section section--rule" aria-labelledby="forgeFaqHeading">
  <div class="container">
    <div class="section-head" data-v3-reveal>
      <div>
        <h2 class="h2" id="forgeFaqHeading">Frequently asked questions</h2>
      </div>
    </div>
    {{faq}}
  </div>
</section>
