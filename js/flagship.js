'use strict';

(() => {
  const prefersReduced = () => window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- 1. Mobile Navigation Drawer ---------- */
  const menuBtn = document.getElementById('mobileMenuBtn');
  const drawer = document.getElementById('mobileDrawer');
  function setMenu(open) {
    if (!menuBtn || !drawer) return;
    drawer.classList.toggle('is-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  }
  if (menuBtn && drawer) {
    menuBtn.addEventListener('click', () => setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && menuBtn.getAttribute('aria-expanded') === 'true') {
        setMenu(false);
        menuBtn.focus();
      }
    });
    window.addEventListener('resize', () => {
      if (window.innerWidth > 820) setMenu(false);
    });
  }

  /* ---------- 2. Stateless First-Party ?ct= Attribution Forwarder ---------- */
  const ct = new URLSearchParams(window.location.search).get('ct');
  if (ct && /^[a-z0-9-]{2,40}$/.test(ct)) {
    document.querySelectorAll('a[data-app-store-link], a[data-ct-hub]').forEach((a) => {
      try {
        const url = new URL(a.href, window.location.href);
        const isHub = a.hasAttribute('data-ct-hub') && url.origin === window.location.origin;
        const isPocketslipStore =
          url.protocol === 'https:' &&
          url.host === 'apps.apple.com' &&
          url.pathname === '/app/apple-store/id6820168505' &&
          url.searchParams.get('pt') === '119193405';
        if (!isHub && !isPocketslipStore) return;
        url.searchParams.set('ct', ct);
        a.href = url.href;
      } catch (_) {}
    });
  }

  /* ---------- 3. Pointer-Reactive Specular Hairlines ---------- */
  if (window.matchMedia && window.matchMedia('(hover: hover)').matches && !prefersReduced()) {
    document.querySelectorAll('.surface-glow').forEach((card) => {
      card.addEventListener('pointermove', (e) => {
        const rect = card.getBoundingClientRect();
        card.style.setProperty('--mx', `${(e.clientX - rect.left).toFixed(1)}px`);
        card.style.setProperty('--my', `${(e.clientY - rect.top).toFixed(1)}px`);
      }, { passive: true });
    });
  }

  /* ---------- 4. Scroll Choreography (IntersectionObserver + Scroll Sweep + Instant Fallback) ---------- */
  const reveals = [...document.querySelectorAll('.reveal')];
  if (reveals.length) {
    if (prefersReduced() || !('IntersectionObserver' in window)) {
      reveals.forEach((el) => el.classList.add('is-visible'));
    } else {
      const revealInView = () => {
        const vh = window.innerHeight;
        const atBottom = window.scrollY + vh >= document.documentElement.scrollHeight - 140;
        reveals.forEach((el) => {
          if (el.classList.contains('is-visible')) return;
          const rect = el.getBoundingClientRect();
          if (atBottom || rect.top <= vh + 40) {
            el.classList.add('is-visible');
          }
        });
      };
      const io = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            io.unobserve(entry.target);
          }
        });
      }, { threshold: 0.01, rootMargin: '0px 0px 60px 0px' });
      reveals.forEach((el) => io.observe(el));
      window.addEventListener('scroll', revealInView, { passive: true });
      window.addEventListener('resize', revealInView, { passive: true });
      revealInView();
    }
  }

  /* ---------- 5. Signature Interactive Experience #1: Receipt X-Ray ---------- */
  const XRAY_DATA = {
    vellorin: {
      merchant: 'Vellorin Grocers',
      sub: '418 ALDERBROOK LANE · STORE #014 · REG\u00A003',
      dateLabel: 'Dec 10, 2026',
      dateIso: '2026-12-10',
      category: 'Groceries',
      subLabel: 'SUBTOTAL',
      subtotal: '$49.90',
      taxLabel: 'Tax (5%)',
      tax: '$2.50',
      totalLabel: 'TOTAL',
      total: '$52.40',
      statusText: 'LOCKED · APPLE VISION OCR',
      lines: [
        { name: '2% MILK 4L', price: '6.49', threshold: 20, flagged: true },
        { name: 'SOURDOUGH BOULE', price: '5.50', threshold: 30 },
        { name: 'FREE RANGE EGGS 12', price: '6.29', threshold: 40 },
        { name: 'HONEYCRISP APPLES', price: '7.15', threshold: 50 },
        { name: 'ROASTED COFFEE 340G', price: '13.99', threshold: 60 },
        { name: 'BABY SPINACH 142G', price: '4.99', threshold: 70 },
        { name: 'SALTED BUTTER 454G', price: '5.49', threshold: 79 }
      ],
      alertBadge: 'PRICE SHIFT DETECTED · LOCAL HISTORY',
      alertHeadline: '2% Milk 4L +18% ($5.49 → $6.49)',
      alertDetail: 'Compared automatically against your prior Vellorin Grocers receipts saved in SwiftData—zero cloud lookup.',
      csvHeader: 'date,merchant,subtotal,tax,total,note',
      csvRow: '"2026-12-10","Vellorin Grocers",49.90,2.50,52.40,"Milk +18%"'
    },
    kestrelby: {
      merchant: 'Kestrelby Hardware',
      sub: '210 CEDAR MILL RD · REGISTER 02',
      dateLabel: 'Dec 7, 2026',
      dateIso: '2026-12-07',
      category: 'Tools & Home',
      subLabel: 'SUBTOTAL',
      subtotal: '$122.86',
      taxLabel: 'Tax (5%)',
      tax: '$6.14',
      totalLabel: 'TOTAL',
      total: '$129.00',
      statusText: 'DEADLINE + WARRANTY DETECTED',
      lines: [
        { name: 'ORBITAL DETAIL SANDER', price: '112.00', threshold: 24, flagged: true },
        { name: '120-GRIT SANDING PADS', price: '10.86', threshold: 42 },
        { name: 'RETURN WINDOW: 14 DAYS', price: 'DEC 21', threshold: 60, flagged: true },
        { name: '1-YR MFR WARRANTY', price: 'DEC 2027', threshold: 76 }
      ],
      alertBadge: 'RETURN COUNTDOWN · 1 DAY LEFT',
      alertHeadline: 'Expires tomorrow · Counter Pass ready',
      alertDetail: 'Local 3-day & 1-day alerts plus 1-tap Counter Pass barcode view at the till. Return dates are estimates — check store rules.',
      csvHeader: 'date,merchant,subtotal,tax,total,return_by',
      csvRow: '"2026-12-07","Kestrelby Hardware",122.86,6.14,129.00,"Dec 21"'
    },
    montreal: {
      merchant: 'Montreal Trip (4 Receipts)',
      sub: 'DEC 8–10, 2026 · 4 TAX-INCLUSIVE RECEIPTS',
      dateLabel: 'Dec 8–10, 2026',
      dateIso: '2026-12-08',
      category: 'Travel Bundle',
      subLabel: 'PRE-TAX BASE',
      subtotal: '$391.20',
      taxLabel: 'TAX SHOWN INSIDE',
      tax: '$21.40',
      totalLabel: '4 RECEIPTS TOTAL',
      total: '$412.60',
      statusText: '4 RECEIPTS GROUPED · ZERO GPS',
      lines: [
        { name: 'ST. LAURENT RAIL (DEC 8)', price: '78.40', threshold: 22, flagged: true },
        { name: 'TAMSEL INN LODGING', price: '248.00', threshold: 40 },
        { name: 'TAMSEL BISTRO DINING', price: '62.80', threshold: 58 },
        { name: 'VELLUM CAFE (DEC 10)', price: '23.40', threshold: 74 }
      ],
      alertBadge: 'SMART TRIP BUNDLE · FREE CSV & PDF',
      alertHeadline: '4 travel receipts · $412.60 ($21.40 tax)',
      alertDetail: 'Grouped opt-in on your iPhone from receipt dates and merchant types with zero GPS tracking. Export clean CSV or summary PDF free.',
      csvHeader: 'trip,dates,receipts,subtotal,tax,total',
      csvRow: '"Montreal Trip","2026-12-08..10",4,391.20,21.40,412.60'
    }
  };

  const xrayRoot = document.getElementById('receiptXrayStage');
  if (xrayRoot) {
    const tabs = [...xrayRoot.querySelectorAll('.xray-tab')];
    const slider = document.getElementById('xraySlider');
    const pctReadout = document.getElementById('xrayPct');
    const rescanBtn = document.getElementById('xrayRescanBtn');
    const viewport = document.getElementById('xrayViewport');
    const beam = document.getElementById('xrayBeam');
    const lockPill = document.getElementById('xrayLockPill');

    const elPaperMerchant = document.getElementById('paperMerchant');
    const elPaperMeta = document.getElementById('paperMeta');
    const elPaperLines = document.getElementById('paperLines');
    const elPaperSubLabel = document.getElementById('paperSubLabel');
    const elPaperSub = document.getElementById('paperSub');
    const elPaperTaxLabel = document.getElementById('paperTaxLabel');
    const elPaperTax = document.getElementById('paperTax');
    const elPaperTotalLabel = document.getElementById('paperTotalLabel');
    const elPaperTotal = document.getElementById('paperTotal');
    const elPaperTotalsWrap = document.getElementById('paperTotals');

    const elOutMerchant = document.getElementById('outMerchant');
    const elOutSub = document.getElementById('outSub');
    const elOutTotal = document.getElementById('outTotal');
    const elOutTax = document.getElementById('outTax');
    const elOutDate = document.getElementById('outDate');
    const elOutCategory = document.getElementById('outCategory');
    const elAlertCard = document.getElementById('outAlertCard');
    const elAlertBadge = document.getElementById('outAlertBadge');
    const elAlertHead = document.getElementById('outAlertHeadline');
    const elAlertDetail = document.getElementById('outAlertDetail');
    const elCsvHeader = document.getElementById('outCsvHeader');
    const elCsvRow = document.getElementById('outCsvRow');
    const copyBtn = document.getElementById('xrayCopyCsvBtn');

    const defaultReceipt = xrayRoot.dataset.defaultReceipt && XRAY_DATA[xrayRoot.dataset.defaultReceipt]
      ? xrayRoot.dataset.defaultReceipt
      : 'vellorin';
    let activeKey = defaultReceipt;
    let scanPct = 100;
    let rafId = null;

    function updateBeamVisuals(pct) {
      scanPct = Math.max(0, Math.min(100, pct));
      if (slider) slider.value = String(Math.round(scanPct));
      if (pctReadout) pctReadout.textContent = `${Math.round(scanPct)}%`;
      if (beam) beam.style.setProperty('--scan-pct', String(scanPct));

      const data = XRAY_DATA[activeKey];
      const lineNodes = elPaperLines.querySelectorAll('.paper-line');
      lineNodes.forEach((node, idx) => {
        const item = data.lines[idx];
        node.classList.toggle('is-scanned', scanPct >= item.threshold);
      });

      const totalRows = elPaperTotalsWrap.querySelectorAll('.paper-total-row');
      totalRows.forEach((row) => row.classList.toggle('is-scanned', scanPct >= 86));

      const locked = scanPct >= 88;
      viewport.classList.toggle('is-locked', locked);
      if (lockPill) {
        lockPill.textContent = locked ? data.statusText : `SCANNING RECEIPT · ${Math.round(scanPct)}%`;
      }
      if (elAlertCard) {
        elAlertCard.classList.toggle('is-waiting', scanPct < 55);
      }
    }

    function animateScanPass() {
      if (rafId) cancelAnimationFrame(rafId);
      if (prefersReduced()) {
        updateBeamVisuals(100);
        return;
      }
      const start = performance.now();
      const duration = 680;
      function step(now) {
        const t = Math.min(1, (now - start) / duration);
        const eased = 1 - Math.pow(1 - t, 3);
        updateBeamVisuals(8 + eased * 92);
        if (t < 1) {
          rafId = requestAnimationFrame(step);
        } else {
          rafId = null;
        }
      }
      rafId = requestAnimationFrame(step);
    }

    function renderReceipt(key, runSweep) {
      activeKey = key;
      const data = XRAY_DATA[key];
      tabs.forEach((tab) => {
        const isCurrent = tab.dataset.receipt === key;
        tab.setAttribute('aria-selected', String(isCurrent));
        tab.tabIndex = isCurrent ? 0 : -1;
      });

      elPaperMerchant.textContent = data.merchant;
      elPaperMeta.textContent = data.sub;
      elPaperLines.innerHTML = data.lines
        .map(
          (l) =>
            `<div class="paper-line${l.flagged ? ' is-flagged' : ''}"><span>${l.name}</span><span>${l.price}</span></div>`
        )
        .join('');
      if (elPaperSubLabel) elPaperSubLabel.textContent = data.subLabel || 'SUBTOTAL';
      elPaperSub.textContent = data.subtotal;
      elPaperTaxLabel.textContent = data.taxLabel;
      elPaperTax.textContent = data.tax;
      if (elPaperTotalLabel) elPaperTotalLabel.textContent = data.totalLabel || 'TOTAL';
      elPaperTotal.textContent = data.total;

      elOutMerchant.textContent = data.merchant;
      elOutSub.textContent = data.sub;
      elOutTotal.textContent = data.total;
      elOutTax.textContent = data.tax;
      elOutDate.textContent = data.dateLabel;
      elOutCategory.textContent = data.category;
      elAlertBadge.textContent = data.alertBadge;
      elAlertHead.textContent = data.alertHeadline;
      elAlertDetail.textContent = data.alertDetail;
      elCsvHeader.textContent = data.csvHeader;
      elCsvRow.textContent = data.csvRow;

      if (copyBtn) copyBtn.textContent = 'Copy CSV';

      if (runSweep) {
        animateScanPass();
      } else {
        updateBeamVisuals(100);
      }
    }

    tabs.forEach((tab, idx) => {
      tab.addEventListener('click', () => renderReceipt(tab.dataset.receipt, true));
      tab.addEventListener('keydown', (e) => {
        const n = tabs.length;
        const nextMap = { ArrowRight: idx + 1, ArrowDown: idx + 1, ArrowLeft: idx - 1, ArrowUp: idx - 1, Home: 0, End: n - 1 };
        if (typeof nextMap[e.key] === 'number') {
          e.preventDefault();
          const target = tabs[(nextMap[e.key] + n) % n];
          target.focus();
          renderReceipt(target.dataset.receipt, true);
        }
      });
    });

    if (slider) {
      slider.addEventListener('input', () => {
        if (rafId) { cancelAnimationFrame(rafId); rafId = null; }
        updateBeamVisuals(Number(slider.value));
      });
    }

    if (viewport) {
      let dragging = false;
      const moveFromEvent = (e) => {
        const rect = viewport.getBoundingClientRect();
        const pct = ((e.clientY - rect.top) / rect.height) * 100;
        if (rafId) { cancelAnimationFrame(rafId); rafId = null; }
        updateBeamVisuals(pct);
      };
      viewport.addEventListener('pointerdown', (e) => {
        dragging = true;
        viewport.setPointerCapture(e.pointerId);
        moveFromEvent(e);
      });
      viewport.addEventListener('pointermove', (e) => {
        if (dragging) moveFromEvent(e);
      });
      viewport.addEventListener('pointerup', () => { dragging = false; });
      viewport.addEventListener('pointercancel', () => { dragging = false; });
    }

    if (rescanBtn) {
      rescanBtn.addEventListener('click', () => animateScanPass());
    }

    if (copyBtn) {
      copyBtn.addEventListener('click', () => {
        const data = XRAY_DATA[activeKey];
        const text = `${data.csvHeader}\n${data.csvRow}`;
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).catch(() => {});
        }
        copyBtn.textContent = 'Copied ✓';
        setTimeout(() => { copyBtn.textContent = 'Copy CSV'; }, 1800);
      });
    }

    renderReceipt(defaultReceipt, false);
  }

  /* ---------- 6. Pocketslip 4-Mode Real-App Walkthrough ---------- */
  const modeBtns = [...document.querySelectorAll('.mode-btn')];
  if (modeBtns.length) {
    const captionEl = document.getElementById('modeCaption');
    function selectMode(btn) {
      const key = btn.dataset.mode;
      modeBtns.forEach((b) => {
        const active = b === btn;
        b.setAttribute('aria-selected', String(active));
        b.tabIndex = active ? 0 : -1;
      });
      document.querySelectorAll('[data-mode-img]').forEach((img) => {
        img.classList.toggle('is-shown', img.dataset.modeImg === key);
      });
      if (captionEl && btn.dataset.caption) {
        captionEl.textContent = btn.dataset.caption;
      }
    }
    modeBtns.forEach((btn, idx) => {
      btn.addEventListener('click', () => selectMode(btn));
      btn.addEventListener('keydown', (e) => {
        const n = modeBtns.length;
        const map = { ArrowDown: idx + 1, ArrowRight: idx + 1, ArrowUp: idx - 1, ArrowLeft: idx - 1, Home: 0, End: n - 1 };
        if (typeof map[e.key] === 'number') {
          e.preventDefault();
          const target = modeBtns[(map[e.key] + n) % n];
          target.focus();
          selectMode(target);
        }
      });
    });
  }

  /* ---------- 7. Pocketslip Animated Pricing Toggle ---------- */
  const planBtns = [...document.querySelectorAll('[data-plan]')];
  if (planBtns.length) {
    const fig = document.getElementById('proPriceFigure');
    const sub = document.getElementById('proPriceSub');
    const cta = document.getElementById('proCta');
    planBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        planBtns.forEach((p) => p.setAttribute('aria-pressed', String(p === btn)));
        if (fig) {
          fig.classList.add('is-swapping');
          setTimeout(() => {
            fig.innerHTML = `${btn.dataset.price}<span class="price-unit">${btn.dataset.unit}</span>`;
            fig.classList.remove('is-swapping');
          }, prefersReduced() ? 0 : 110);
        }
        if (sub) sub.textContent = btn.dataset.terms;
        if (cta) {
          cta.textContent =
            btn.dataset.plan === 'annual'
              ? 'Start 7-Day Free Trial on the App Store'
              : 'Get Pocketslip on the App Store';
        }
      });
    });
  }

  /* ---------- 8. Pocketslip Sticky Mobile Bar ---------- */
  const heroCta = document.getElementById('psHeroCtaRow');
  const stickyBar = document.getElementById('mobileGetBar');
  if (heroCta && stickyBar) {
    const syncBar = () => {
      stickyBar.classList.toggle('is-visible', heroCta.getBoundingClientRect().bottom <= 74 && window.scrollY > 40);
    };
    window.addEventListener('scroll', syncBar, { passive: true });
    window.addEventListener('resize', syncBar);
    syncBar();
  }

  /* ---------- 9. Signature Interactive Experience #2: Swirlbud Photo -> Coloring Page Scrubber ---------- */
  const atelier = document.getElementById('swirlbudAtelier');
  if (atelier) {
    const PALETTE_NOTES = {
      sunlit: 'Terracotta Sun: drag the divider to compare a family photo with its calm, hand-inked coloring page.',
      meadow: 'Meadow Sage: soft sage linen and botanical washes over crisp archival ink outlines.',
      berry: 'Berry Picnic: gentle berry-blush crayon tones tailored for quiet coloring ages 5 and under.',
      coast: 'Ocean Chalk: cool sea-glass and driftwood washes over warm cotton paper with zero neon glare.',
      ink: 'Ink Outline: clean, uncluttered dark-charcoal line art on warm cotton paper ready for crayons.'
    };

    const stage = document.getElementById('atelierStage');
    const slider = document.getElementById('atelierSlider');
    const splitPctEl = document.getElementById('atelierSplitPct');
    const artTag = document.getElementById('atelierArtTag');
    const photoTag = document.getElementById('atelierPhotoTag');
    const noteEl = document.getElementById('atelierNote');
    const swatchBtns = [...atelier.querySelectorAll('.swatch-btn')];
    const modeWashBtn = document.getElementById('atelierWashBtn');
    const modeOutlineBtn = document.getElementById('atelierOutlineBtn');
    const artLayers = [...atelier.querySelectorAll('.atelier-layer-art')];

    let activePalette = 'sunlit';
    let activeMode = 'wash';

    function setSplit(pct) {
      const clamped = Math.max(8, Math.min(92, Math.round(pct)));
      if (stage) stage.style.setProperty('--split-pct', `${clamped}%`);
      if (slider) slider.value = String(clamped);
      if (splitPctEl) splitPctEl.textContent = `${clamped}%`;
      if (artTag) artTag.style.opacity = clamped < 26 ? '0' : '1';
      if (photoTag) photoTag.style.opacity = clamped > 72 ? '0' : '1';
    }

    function syncArtLayer() {
      const targetKey = activeMode === 'outline' ? 'ink' : activePalette;
      artLayers.forEach((img) => img.classList.toggle('is-active', img.dataset.artKey === targetKey));
      if (modeWashBtn) modeWashBtn.setAttribute('aria-pressed', String(activeMode === 'wash'));
      if (modeOutlineBtn) modeOutlineBtn.setAttribute('aria-pressed', String(activeMode === 'outline'));
      swatchBtns.forEach((b) => b.setAttribute('aria-pressed', String(activeMode === 'wash' && b.dataset.palette === activePalette)));
      if (artTag) artTag.textContent = activeMode === 'outline' ? 'Ink Outline' : 'Crayon Wash';
      if (noteEl) noteEl.textContent = PALETTE_NOTES[targetKey] || PALETTE_NOTES.sunlit;
    }

    swatchBtns.forEach((b) => {
      b.addEventListener('click', () => {
        activePalette = b.dataset.palette;
        activeMode = 'wash';
        syncArtLayer();
      });
    });

    if (modeWashBtn) {
      modeWashBtn.addEventListener('click', () => {
        activeMode = 'wash';
        syncArtLayer();
      });
    }
    if (modeOutlineBtn) {
      modeOutlineBtn.addEventListener('click', () => {
        activeMode = 'outline';
        syncArtLayer();
      });
    }

    if (slider) {
      slider.addEventListener('input', () => setSplit(Number(slider.value)));
    }

    if (stage) {
      let dragging = false;
      const moveFromPointer = (e) => {
        const rect = stage.getBoundingClientRect();
        const pct = ((e.clientX - rect.left) / rect.width) * 100;
        setSplit(pct);
      };
      stage.addEventListener('pointerdown', (e) => {
        dragging = true;
        stage.setPointerCapture(e.pointerId);
        moveFromPointer(e);
      });
      stage.addEventListener('pointermove', (e) => {
        if (dragging) moveFromPointer(e);
      });
      stage.addEventListener('pointerup', () => { dragging = false; });
      stage.addEventListener('pointercancel', () => { dragging = false; });
    }

    setSplit(52);
    syncArtLayer();
  }
})();