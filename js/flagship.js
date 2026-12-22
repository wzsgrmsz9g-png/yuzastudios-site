'use strict';

/* Yuza Studios Flagship v3 shell script.
   Owns: mobile drawer, stateless ?ct= forwarding, Pocketslip walkthrough tabs,
   pricing toggle and sticky mobile get bar. The Receipt X-Ray, Swirlbud studio and
   Forge demo instruments plus scroll choreography live in js/v3-instruments.js.
   No storage, no cookies, no network calls. */
(() => {
  const reduced = () => window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const byId = (id) => document.getElementById(id);

  /* 1. Mobile navigation drawer */
  const menuBtn = byId('mobileMenuBtn');
  const drawer = byId('mobileDrawer');
  const setMenu = (open) => {
    if (!menuBtn || !drawer) return;
    drawer.classList.toggle('is-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  };
  if (menuBtn && drawer) {
    menuBtn.addEventListener('click', () => setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && menuBtn.getAttribute('aria-expanded') === 'true') {
        setMenu(false);
        menuBtn.focus();
      }
    });
    window.addEventListener('resize', () => { if (window.innerWidth > 900) setMenu(false); }, { passive: true });
  }

  /* 2. Stateless first-party attribution forwarding (zero cookies, zero storage).
        Only Pocketslip and Forge Strength store links and same-origin hub links carry ?ct=/?ppid=.
        Swirlbud (Kids Category, id6820383163) links never use these attributes and stay bare. */
  const params = new URLSearchParams(window.location.search);
  const ct = params.get('ct');
  const ppid = params.get('ppid');
  const validCt = ct && /^[a-z0-9-]{2,40}$/.test(ct);
  const validPpid = ppid && /^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$/i.test(ppid);
  if (validCt || validPpid) {
    document.querySelectorAll('a[data-app-store-link], a[data-ct-hub]').forEach((a) => {
      try {
        const url = new URL(a.href, window.location.href);
        const isHub = a.hasAttribute('data-ct-hub') && url.origin === window.location.origin;
        const isAllowedStore =
          url.protocol === 'https:' &&
          url.host === 'apps.apple.com' &&
          (url.pathname === '/app/apple-store/id6820168505' || url.pathname === '/app/apple-store/id6816285160') &&
          url.searchParams.get('pt') === '119193405';
        if (!isHub && !isAllowedStore) return;
        if (validCt) url.searchParams.set('ct', ct);
        if (validPpid) url.searchParams.set('ppid', ppid);
        a.href = url.href;
      } catch (_) { /* leave the default link untouched */ }
    });
  }

  /* 3. Pocketslip real-app walkthrough (roving tabindex tablist) */
  const tabs = [...document.querySelectorAll('.walk-tab')];
  if (tabs.length) {
    const caption = byId('walkCaption');
    const select = (tab, focus) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
      });
      document.querySelectorAll('[data-walk-img]').forEach((img) => {
        img.classList.toggle('is-shown', img.dataset.walkImg === tab.dataset.walk);
      });
      const panel = byId('walkPanel');
      if (panel) panel.setAttribute('aria-labelledby', tab.id);
      if (caption && tab.dataset.caption) caption.textContent = tab.dataset.caption;
      if (focus) tab.focus();
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener('click', () => select(tab, false));
      tab.addEventListener('keydown', (e) => {
        const n = tabs.length;
        const map = { ArrowDown: i + 1, ArrowRight: i + 1, ArrowUp: i - 1, ArrowLeft: i - 1, Home: 0, End: n - 1 };
        if (typeof map[e.key] === 'number') {
          e.preventDefault();
          select(tabs[(map[e.key] + n) % n], true);
        }
      });
    });
  }

  /* 4. Pocketslip Pro plan toggle (interruptible: last click always wins) */
  const plans = [...document.querySelectorAll('[data-plan]')];
  if (plans.length) {
    const fig = byId('proPriceFigure');
    const sub = byId('proPriceSub');
    const cta = byId('proCta');
    let swapTimer = 0;
    plans.forEach((btn) => {
      btn.addEventListener('click', () => {
        plans.forEach((p) => p.setAttribute('aria-pressed', String(p === btn)));
        if (fig) {
          window.clearTimeout(swapTimer);
          const apply = () => {
            fig.textContent = btn.dataset.price;
            const unit = document.createElement('span');
            unit.className = 'price-unit';
            unit.textContent = btn.dataset.unit;
            fig.appendChild(unit);
            fig.classList.remove('is-swapping');
          };
          if (reduced()) { apply(); } else { fig.classList.add('is-swapping'); swapTimer = window.setTimeout(apply, 110); }
        }
        if (sub) sub.textContent = btn.dataset.terms;
        if (cta) cta.textContent = btn.dataset.cta;
      });
    });
  }

  /* 5. Pocketslip sticky mobile get bar */
  const heroRow = byId('psHeroCtaRow');
  const bar = byId('mobileGetBar');
  if (heroRow && bar && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(([entry]) => {
      const passed = !entry.isIntersecting && entry.boundingClientRect.top < 0;
      bar.classList.toggle('is-visible', passed);
      bar.setAttribute('aria-hidden', String(!passed));
      bar.querySelectorAll('a').forEach((a) => { a.tabIndex = passed ? 0 : -1; });
    }, { rootMargin: '-72px 0px 0px 0px' });
    io.observe(heroRow);
  }
})();
