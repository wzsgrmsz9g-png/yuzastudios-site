'use strict';
const byId = id => document.getElementById(id);
const menu = byId('mobileMenuBtn');
function toggleMenu(open) {
  byId('mobileDrawer').classList.toggle('is-open', open);
  menu.setAttribute('aria-expanded', String(open));
  menu.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
}
menu.onclick = () => toggleMenu(menu.getAttribute('aria-expanded') !== 'true');
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    toggleMenu(false);
    menu.focus();
  }
});
function resize() {
  if (innerWidth > 860) toggleMenu(false);
  byId('switcherTabs')?.setAttribute('aria-orientation', innerWidth > 980 ? 'vertical' : 'horizontal');
}
addEventListener('resize', resize);
resize();

const params = new URLSearchParams(location.search);
const ct = params.get('ct');
const ppid = params.get('ppid');
const validCt = ct && /^[a-z0-9-]{2,40}$/.test(ct);
const validPpid = ppid && /^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$/i.test(ppid);
if (validCt || validPpid) {
  for (const a of document.querySelectorAll('a[data-app-store-link], a[href="/pocketslip/"]')) {
    const url = new URL(a.href);
    const hub = url.origin === location.origin && url.pathname === '/pocketslip/';
    const pocketslip = url.protocol === 'https:' && url.host === 'apps.apple.com'
      && url.pathname === '/app/apple-store/id6820168505'
      && url.searchParams.get('pt') === '119193405';
    if (!hub && !pocketslip) continue;
    if (validCt) url.searchParams.set('ct', ct);
    if (validPpid) url.searchParams.set('ppid', ppid);
    a.href = url.href;
  }
}

const row = byId('psHeroCtaRow');
if (row) {
  const update = () => byId('mobileGetBar').classList.toggle('is-visible', row.getBoundingClientRect().bottom <= 76 && scrollY > 0);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(update, {rootMargin: '-76px 0px 0px 0px'}).observe(row);
  }
  addEventListener('scroll', update, {passive: true});
  addEventListener('resize', update);
  update();
}

const tabs = [...document.querySelectorAll('.feat-tab')];
tabs.forEach((tab, i) => {
  tab.onclick = () => {
    tabs.forEach(t => {
      t.tabIndex = t === tab ? 0 : -1;
      t.setAttribute('aria-selected', String(t === tab));
      const key = t.dataset.feat;
      document.querySelector('[data-feat-img="'+key+'"]').classList.toggle('is-shown', t === tab);
      byId('note-'+key).classList.toggle('active', t === tab);
    });
    byId('feat-panel').setAttribute('aria-labelledby', tab.id);
  };
  tab.onkeydown = e => {
    const n = tabs.length;
    const next = {Home:0, End:n-1, ArrowRight:i+1, ArrowDown:i+1, ArrowLeft:i-1, ArrowUp:i-1}[e.key];
    if (typeof next === 'number') {
      e.preventDefault();
      const target = tabs[(next+n)%n];
      target.focus();
      target.click();
    }
  };
});

const plans = document.querySelectorAll('[data-plan]');
for (const plan of plans) {
  plan.onclick = () => {
    plans.forEach(p => p.setAttribute('aria-pressed', String(p === plan)));
    byId('proPriceFigure').firstChild.data = plan.dataset.price;
    byId('proPriceFigure').lastChild.textContent = plan.dataset.unit;
    byId('proPriceSub').textContent = plan.dataset.terms;
    byId('proCta').textContent = plan.dataset.plan === 'annual'
      ? 'Start 7-Day Free Trial on the App\u00a0Store' : 'Get Pocketslip on the App\u00a0Store';
  };
}
