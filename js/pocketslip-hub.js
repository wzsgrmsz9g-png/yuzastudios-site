'use strict';

(() => {
  const bar = document.getElementById('mobileGetBar');
  const root = document.documentElement;
  const nav = document.querySelector('.site-nav');

  // Keep space for the final bar position even while it slides into view.
  const measureBar = () => root.style.setProperty('--get-height', bar.offsetHeight + 'px');
  measureBar();
  if ('ResizeObserver' in window) new ResizeObserver(measureBar).observe(bar);

  // Native focus scrolling may consider a control behind a fixed bar visible.
  document.addEventListener('focusin', ({ target }) => {
    if (!target.matches('main :focus-visible, footer :focus-visible') || bar.contains(target)) return;
    const rect = target.getBoundingClientRect();
    const top = nav.getBoundingClientRect().bottom + 12;
    const bottom = root.clientHeight - (parseFloat(getComputedStyle(root).scrollPaddingBottom) || 12);
    const delta = rect.top < top ? rect.top - top : Math.max(0, rect.bottom - bottom);
    if (delta) window.scrollBy({ top: delta, behavior: 'instant' });
  });
})();
