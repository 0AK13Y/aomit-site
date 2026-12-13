// AOMIT interactions: reveal on scroll, nav hide, reading progress, TOC spy,
// word-by-word statement, carousel, tile glow/tilt, filters, copy buttons.
(() => {
  const d = document, root = d.documentElement;
  root.classList.remove('no-js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // reveal
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -10% 0px', threshold: 0.08 });
  d.querySelectorAll('.reveal').forEach(el => io.observe(el));

  // mobile menu
  const mb = d.querySelector('.menu-btn');
  mb && mb.addEventListener('click', () => {
    const open = d.body.classList.toggle('menu-open');
    mb.setAttribute('aria-expanded', open);
  });

  // nav hide/show, progress bar, statement words
  const nav = d.querySelector('header.nav'), bar = d.querySelector('.progress');
  const article = d.querySelector('.prose[data-article]');
  const words = [...d.querySelectorAll('.statement .w')];
  const stmt = d.querySelector('.statement');
  let lastY = scrollY, ticking = false;
  function frame() {
    const y = scrollY;
    if (nav && !d.body.classList.contains('menu-open')) nav.classList.toggle('hide', y > 120 && y > lastY);
    lastY = y;
    if (bar) {
      let p;
      if (article) {
        const r = article.getBoundingClientRect();
        p = Math.min(1, Math.max(0, (innerHeight * 0.4 - r.top) / r.height));
      } else p = y / Math.max(1, root.scrollHeight - innerHeight);
      bar.style.transform = `scaleX(${p})`;
    }
    if (stmt && words.length) {
      const r = stmt.getBoundingClientRect();
      const p = (innerHeight * 0.85 - r.top) / (r.height + innerHeight * 0.35);
      const n = Math.round(Math.min(1, Math.max(0, p)) * words.length);
      words.forEach((w, i) => w.classList.toggle('on', i < n));
    }
    ticking = false;
  }
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
  frame();

  // hero parallax on orbs
  const orbs = d.querySelectorAll('.hero .orb');
  if (orbs.length && !reduce) addEventListener('scroll', () => {
    const y = scrollY;
    orbs.forEach((o, i) => o.style.translate = `0 ${y * (0.15 + i * 0.08)}px`);
  }, { passive: true });

  // TOC scroll spy
  const toc = [...d.querySelectorAll('.toc a')];
  if (toc.length) {
    const map = new Map(toc.map(a => [decodeURIComponent(a.hash.slice(1)), a]));
    const spy = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { toc.forEach(a => a.classList.remove('on')); map.get(e.target.id)?.classList.add('on'); }
    }), { rootMargin: '-20% 0px -70% 0px' });
    map.forEach((_, id) => { const h = d.getElementById(id); h && spy.observe(h); });
  }

  // tile spotlight + subtle tilt
  d.querySelectorAll('.tile').forEach(t => {
    t.addEventListener('pointermove', e => {
      const r = t.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
      t.style.setProperty('--mx', x + 'px'); t.style.setProperty('--my', y + 'px');
      if (!reduce && e.pointerType === 'mouse')
        t.style.transform = `perspective(900px) rotateX(${(0.5 - y / r.height) * 4}deg) rotateY(${(x / r.width - 0.5) * 5}deg) translateY(-4px)`;
    });
    t.addEventListener('pointerleave', () => { t.style.transform = ''; });
  });

  // carousel
  d.querySelectorAll('[data-rail]').forEach(wrap => {
    const rail = wrap.querySelector('.rail'), [prev, next] = wrap.querySelectorAll('.rail-ctrl button');
    const step = () => (rail.querySelector('.tile')?.offsetWidth || 300) + 20;
    const upd = () => { prev.disabled = rail.scrollLeft < 8; next.disabled = rail.scrollLeft + rail.clientWidth > rail.scrollWidth - 8; };
    prev.onclick = () => rail.scrollBy({ left: -step() }); next.onclick = () => rail.scrollBy({ left: step() });
    rail.addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd();
  });

  // filters + search on index pages
  const grid = d.querySelector('[data-filter-grid]');
  if (grid) {
    const tiles = [...grid.querySelectorAll('.tile')], chips = [...d.querySelectorAll('.chip')];
    const q = d.querySelector('.search'), empty = d.querySelector('.empty');
    let topic = 'all';
    const apply = () => {
      const s = (q?.value || '').toLowerCase().trim(); let shown = 0;
      tiles.forEach(t => {
        const ok = (topic === 'all' || t.dataset.topic === topic) && (!s || t.textContent.toLowerCase().includes(s));
        t.classList.toggle('hidden', !ok); if (ok) shown++;
      });
      if (empty) empty.style.display = shown ? 'none' : 'block';
    };
    chips.forEach(c => c.addEventListener('click', () => {
      topic = c.dataset.topic; chips.forEach(x => x.setAttribute('aria-pressed', x === c)); apply();
    }));
    q && q.addEventListener('input', apply);
  }

  // copy buttons on code blocks
  d.querySelectorAll('.prose pre').forEach(pre => {
    const b = d.createElement('button'); b.className = 'copy'; b.type = 'button'; b.textContent = 'Copy';
    b.onclick = async () => {
      try { await navigator.clipboard.writeText(pre.querySelector('code')?.innerText || pre.innerText); b.textContent = 'Copied'; }
      catch { b.textContent = 'Press Ctrl+C'; }
      setTimeout(() => b.textContent = 'Copy', 1600);
    };
    pre.appendChild(b);
  });

  // count-up stats
  d.querySelectorAll('[data-count]').forEach(el => {
    const end = +el.dataset.count; if (reduce) { el.textContent = end; return; }
    const o = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return; o.disconnect();
      const t0 = performance.now();
      const tick = t => { const k = Math.min(1, (t - t0) / 1200); el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(tick); };
      requestAnimationFrame(tick);
    }); o.observe(el);
  });
})();
