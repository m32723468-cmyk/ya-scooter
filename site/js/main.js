(() => {
  const { scooters, reasons, gallery, contact } = window.YA;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion:reduce)');
  const ease = 'cubic-bezier(.16,.84,.3,1)';
  const byId = id => scooters.find(s => s.id === id);

  /* ---------- Components ---------- */
  const specs = s => `<dl class="specs">${s.specs.map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join('')}</dl>`;
  const photo = (s, sizes) => `<img src="assets/${s.id}-800.webp" srcset="assets/${s.id}-800.webp ${Math.round(800 * s.w / s.h)}w, assets/${s.id}-1500.webp ${Math.round(1500 * s.w / s.h)}w" sizes="${sizes}" width="${s.w}" height="${s.h}" loading="lazy" alt="${s.name}, ${s.type.toLowerCase()}">`;

  $('#cards').innerHTML = scooters.map(s => `
    <article class="card ${s.id} ${s.ground}" data-open="${s.id}" data-cursor="Open">
      <div class="pic">${photo(s, '(max-width:760px) 90vw, 50vw')}</div>
      <div class="txt">
        <h3><small>${s.type}</small>${s.name}</h3>
        <p>${s.line}</p>
        ${specs(s)}
        <p class="ph">Placeholder figures</p>
        <button class="btn" aria-label="Discover more about ${s.name}">Discover more</button>
      </div>
    </article>`).join('');

  $('#road').innerHTML = scooters.map((s, i) =>
    `<button data-id="${s.id}" aria-pressed="${!i}"><b>${s.name}</b><span>${s.type}</span></button>`).join('');

  $('#reasons').innerHTML = reasons.map((r, i) => `
    <div class="reason${i ? '' : ' on'}">
      <button aria-expanded="${!i}" aria-controls="r-${r.id}"><h3>${r.title}</h3></button>
      <div id="r-${r.id}"><p>${r.text}</p></div>
    </div>`).join('');

  $('#strip').innerHTML = gallery.map((g, i) => `
    <button class="shot" data-shot="${i}" data-cursor="View" aria-label="View picture: ${g.alt}">
      <span style="--r:${(g.w / g.h).toFixed(3)}"><img src="assets/${g.src}.webp"${g.one ? '' : ` srcset="assets/${g.src}-s.webp 900w, assets/${g.src}.webp ${g.w}w" sizes="(max-width:760px) 120vw, 60vw"`} width="${g.w}" height="${g.h}" loading="lazy" alt=""></span>
      <em>${g.cap}</em>
    </button>`).join('');

  $('#details').innerHTML = [
    ['WhatsApp', contact.whatsappLabel, !contact.whatsapp],
    ['Email', contact.email, contact.email.endsWith('example.com')],
    ['Address', contact.address, contact.address === 'Street, city, country'],
    ['Instagram', `<a href="${contact.instagram}" target="_blank" rel="noopener">@ya.scooter</a>`, false]
  ].map(([k, v, ph]) => `<div><dt>${k}</dt><dd>${v}${ph ? '<small>Placeholder</small>' : ''}</dd></div>`).join('');

  /* ---------- Links ---------- */
  const links = root => {
    $$('[data-wa]', root).forEach(a => {
      a.href = `https://wa.me/${contact.whatsapp}?text=${encodeURIComponent(a.dataset.wa)}`;
      a.target = '_blank'; a.rel = 'noopener';
    });
    $$('[data-ig]', root).forEach(a => { a.href = contact.instagram; a.target = '_blank'; a.rel = 'noopener'; });
  };
  links(document);
  $('#year').textContent = new Date().getFullYear();

  /* ---------- Navigation ---------- */
  const nav = $('#nav'), burger = $('#burger'), hero = $('#home'), ride = $('#ride');
  const menu = open => {
    nav.classList.toggle('open', open);
    document.body.classList.toggle('lock', open);
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  };
  burger.onclick = () => menu(!nav.classList.contains('open'));
  $('#menu').onclick = e => e.target.closest('a') && menu(false);
  addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('open')) { menu(false); burger.focus(); }
  });
  matchMedia('(min-width:1001px)').addEventListener('change', e => e.matches && menu(false));

  let last = scrollY, ticking = false;
  const onScroll = () => {
    ticking = false;
    const y = scrollY, h = hero.offsetHeight;
    nav.classList.toggle('solid', y > h - 80);
    if (Math.abs(y - last) > 6) {
      nav.classList.toggle('away', y > last && y > h * .5);
      last = y;
    }
    // the scooter rolls on, in the direction it faces, as the page leaves the hero
    if (!calm.matches && y < h) {
      const dir = byId(current).from === 'left' ? 1 : -1;
      ride.style.transform = `translateX(${(dir * y / h * 14).toFixed(2)}vw)`;
    }
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });

  const here = new IntersectionObserver(es => es.forEach(e => {
    const a = $(`#menu a[href="#${e.target.id}"]:not(.btn)`);
    if (a) e.isIntersecting ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current');
  }), { rootMargin: '-45% 0px -50% 0px' });
  ['home', 'scooters', 'about', 'contact'].forEach(id => here.observe(document.getElementById(id)));

  /* ---------- Hero: ride in, swap scooters ---------- */
  let current = 'blanc';
  const arrive = (img, s) => {
    if (calm.matches) return;
    const d = s.from === 'right' ? 1 : -1;
    // rolls in, brakes (nose dips), settles
    img.animate([
      { transform: `translateX(${d * 75}vw)`, easing: 'cubic-bezier(.12,.7,.25,1)' },
      { transform: 'translateX(0) rotate(0deg)', offset: .74, easing: 'ease-out' },
      { transform: `rotate(${-d * 1.3}deg)`, offset: .85, easing: 'ease-in-out' },
      { transform: 'none' }
    ], { duration: 1500, fill: 'backwards' });
  };
  const show = async id => {
    if (id === current) return;
    const s = byId(id), old = $('.on', ride), prev = byId(current);
    current = id;
    let img = $(`[data-id=${id}]`, ride);
    if (!img) {
      ride.insertAdjacentHTML('beforeend', photo(s, '(max-width:760px) 100vw, 55vw').replace('<img', `<img data-id="${id}"`).replace('loading="lazy"', ''));
      img = $(`[data-id=${id}]`, ride);
    }
    $$('#road button').forEach(b => b.setAttribute('aria-pressed', b.dataset.id === id));
    await img.decode().catch(() => {});
    if (current !== id) return;
    hero.dataset.ground = s.ground;
    nav.classList.toggle('light', s.ground === 'grey');
    $$('img', ride).forEach(i => { if (i !== old) i.classList.remove('on'); });
    img.classList.add('on');
    if (calm.matches) return old.classList.remove('on');
    old.animate([{ transform: 'none' }, { transform: `translateX(${prev.from === 'right' ? -110 : 110}vw)` }], { duration: 650, easing: 'cubic-bezier(.6,0,.9,.5)' })
      .finished.catch(() => {}).then(() => { if (old.dataset.id !== current) old.classList.remove('on'); });
    arrive(img, s);
  };
  $('#road').onclick = e => { const b = e.target.closest('button'); if (b) show(b.dataset.id); };
  if (!calm.matches) {
    $$('h1 b').forEach((b, i) => b.animate(
      [{ transform: 'translateY(105%) skewX(-14deg)' }, { transform: 'none' }],
      { duration: 900, delay: 80 + i * 90, easing: ease, fill: 'backwards' }));
    arrive($('.on', ride), byId('blanc'));
  }

  /* ---------- Image reveals ---------- */
  const reveal = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    reveal.unobserve(e.target);
    const img = $('img', e.target), go = () => e.target.classList.add('in');
    img.loading = 'eager'; // a clipped lazy image may never load by itself
    img.decode().then(go, go);
  }), { threshold: .15 });
  $$('.wipe').forEach(f => reveal.observe(f));

  /* ---------- Why: the photo moves to what the text is about ---------- */
  const stage = $('#stage'), pic = $('img', stage);
  let focus = 0;
  const frame = () => {
    const H = stage.clientHeight, full = stage.clientWidth, r = reasons[focus];
    // the panel's left edge leans at the stem angle, except when it fills a phone screen
    const lean = innerWidth > 760 ? H * Math.tan(14 * Math.PI / 180) : 0, W = full - lean * .55;
    stage.style.setProperty('--sl', lean + 'px');
    const iw = +pic.getAttribute('width'), ih = +pic.getAttribute('height');
    const fit = Math.min(W * .9 / iw, H * .9 / ih), k = fit * r.z;
    pic.style.width = iw + 'px';
    pic.style.transform = `translate(${full - W / 2 - r.x * iw * k}px,${H / 2 - r.y * ih * k}px) scale(${k})`;
  };
  $('#reasons').onclick = e => {
    const b = e.target.closest('button');
    if (!b) return;
    focus = $$('#reasons button').indexOf(b);
    $$('.reason').forEach((r, i) => {
      r.classList.toggle('on', i === focus);
      $('button', r).setAttribute('aria-expanded', i === focus);
    });
    frame();
  };
  const sized = new ResizeObserver(frame);
  sized.observe(stage);

  /* ---------- Gallery ---------- */
  const strip = $('#strip'), prev = $('#prev'), next = $('#next');
  const step = d => {
    const shots = $$('.shot', strip), pad = parseFloat(getComputedStyle(strip).paddingLeft), x = strip.scrollLeft + pad;
    const t = d > 0 ? shots.find(s => s.offsetLeft - strip.offsetLeft > x + 8) : shots.reverse().find(s => s.offsetLeft - strip.offsetLeft < x - 8);
    if (t) strip.scrollTo({ left: t.offsetLeft - strip.offsetLeft - pad, behavior: calm.matches ? 'auto' : 'smooth' });
  };
  const ends = () => {
    prev.disabled = strip.scrollLeft < 8;
    next.disabled = strip.scrollLeft > strip.scrollWidth - strip.clientWidth - 8;
  };
  prev.onclick = () => step(-1);
  next.onclick = () => step(1);
  strip.addEventListener('scroll', ends, { passive: true });
  strip.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); step(e.key === 'ArrowRight' ? 1 : -1); }
  });
  const stripSize = new ResizeObserver(ends);
  stripSize.observe(strip);

  /* ---------- Dialog: scooter details and full pictures ---------- */
  const dlg = $('#dlg');
  const close = `<button class="x" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5 5 19"/></svg></button>`;
  const open = (html, cls) => {
    dlg.className = cls;
    dlg.innerHTML = close + html;
    links(dlg);
    if (!dlg.open) dlg.showModal();
    dlg.scrollTop = 0;
    document.body.classList.add('lock');
    $('.x', dlg).focus({ focusVisible: false });
  };
  const openScooter = id => {
    const s = byId(id);
    open(`<div class="d">
      <div class="d-pic">${photo(s, '(max-width:760px) 100vw, 560px')}<img src="${s.detail.src}" alt="${s.detail.alt}"></div>
      <div class="d-txt">
        <h2 id="dlg-t">${s.name}</h2>
        <p>${s.long}</p>
        <h3>On the scooter</h3>
        <ul>${s.seen.map(f => `<li>${f}</li>`).join('')}</ul>
        <h3>Figures</h3>
        ${specs(s)}
        <p class="ph">Placeholder figures, to be replaced with the real specification.</p>
        <div class="row"><a class="btn" data-wa="Hello ya.scooter, I would like to know more about ${s.name}.">Ask about ${s.name}</a></div>
      </div></div>`, s.id);
  };
  const openShot = i => {
    const g = gallery[i];
    open(`<div class="view"><img src="assets/${g.src}.webp" alt="${g.alt}"><div><span id="dlg-t">${g.cap}</span><button data-open="${g.scooter}">See ${byId(g.scooter).name}</button></div></div>`, 'photo');
  };
  document.addEventListener('click', e => {
    const o = e.target.closest('[data-open]'), g = e.target.closest('[data-shot]');
    if (o) openScooter(o.dataset.open);
    else if (g) openShot(+g.dataset.shot);
    else if (e.target.closest('.x') || e.target === dlg) dlg.close();
  });
  dlg.addEventListener('close', () => document.body.classList.remove('lock'));

  /* ---------- Pointer label ---------- */
  if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
    const cur = $('#cursor');
    addEventListener('pointermove', e => {
      const t = e.target.closest?.('[data-cursor]');
      const on = t && !dlg.open && !e.target.closest('.btn');
      cur.classList.toggle('on', !!on);
      if (on) { cur.textContent = t.dataset.cursor; cur.style.transform = `translate(${e.clientX + 16}px,${e.clientY + 18}px)`; }
    }, { passive: true });
    document.documentElement.addEventListener('pointerleave', () => cur.classList.remove('on'));
  }
})();
