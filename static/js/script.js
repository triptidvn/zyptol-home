/* Zyptol Home: menu, active link and launch countdown. Every link works without this file. */
(() => {
  'use strict';

  /* Mobile menu */
  const burger = document.querySelector('.burger');
  const menu = document.getElementById('menu');
  const setMenu = (open) => {
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.documentElement.classList.toggle('menu-open', open);
  };
  burger.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && burger.getAttribute('aria-expanded') === 'true') { setMenu(false); burger.focus(); }
  });
  matchMedia('(min-width: 1181px)').addEventListener('change', () => setMenu(false));

  /* Highlight the section being read */
  const links = new Map([...menu.querySelectorAll('li a')].map((a) => [a.hash.slice(1), a]));
  const watcher = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      links.forEach((a) => a.removeAttribute('aria-current'));
      links.get(entry.target.id)?.setAttribute('aria-current', 'true');
    }
  }, { rootMargin: '-45% 0px -54% 0px' });
  links.forEach((_, id) => { const s = document.getElementById(id); if (s) watcher.observe(s); });

  /* Launch countdown. The timestamp carries +05:30, so it is the same instant in every time zone. */
  const timers = [...document.querySelectorAll('[data-countdown]')];
  if (!timers.length) return;
  const launch = Date.parse(timers[0].dataset.countdown);

  const draw = () => {
    const left = Math.max(0, launch - Date.now());
    const s = Math.ceil(left / 1000);
    const parts = {
      days: Math.floor(s / 86400),
      hours: Math.floor(s / 3600) % 24,
      minutes: Math.floor(s / 60) % 60,
      seconds: s % 60,
    };
    for (const el of timers) {
      el.querySelector('dl').hidden = left === 0;
      if (left === 0) {
        el.classList.add('is-live');
        el.querySelector('.count-label').textContent = "We're Live!";
        continue;
      }
      for (const [unit, value] of Object.entries(parts)) {
        el.querySelector(`[data-unit="${unit}"]`).textContent = String(value).padStart(2, '0');
      }
    }
    if (left > 0) setTimeout(draw, left % 1000 || 1000); // re-aligns to the true second each time
  };
  draw();
})();
