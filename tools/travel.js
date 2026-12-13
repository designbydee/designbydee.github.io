  /* ---- Playground · Travel map ---- */
  (() => {
    const map = document.getElementById('tv-map'); if (!map) return;
    // One entry per place: name, region (shown on the card; the last part counts as the country), when (optional),
    // at: [lat, lon], photos: paths like 'assets/travel/hanoi/1.jpg' (empty = placeholder slides).
    const PLACES = [
      { name: 'Maafushi', region: 'Maldives', at: [3.94, 73.49], photos: [] },
      { name: 'London', region: 'England, UK', at: [51.51, -0.13], photos: [] },
      { name: 'Manchester', region: 'England, UK', at: [53.48, -2.24], photos: [] },
      { name: 'Edinburgh', region: 'Scotland, UK', at: [55.95, -3.19], photos: [] },
      { name: 'Inverness', region: 'Scotland, UK', at: [57.48, -4.22], photos: [] },
      { name: 'Portree', region: 'Isle of Skye, Scotland, UK', at: [57.41, -6.19], photos: [] },
      { name: 'Hanoi', region: 'Vietnam', at: [21.03, 105.85], photos: [] },
      { name: 'Da Nang', region: 'Vietnam', at: [16.05, 108.22], photos: [] },
      { name: 'Hoi An', region: 'Vietnam', at: [15.88, 108.33], photos: [] },
      { name: 'Ho Chi Minh City', region: 'Vietnam', at: [10.82, 106.63], photos: [] },
      { name: 'Singapore', region: 'Singapore', at: [1.35, 103.82], photos: [] },
    ];
/*LAND*/
    const W = 1000, H = 668.1, LAT0 = 84, LAT1 = -58, merc = (la) => Math.log(Math.tan(Math.PI / 4 + la * Math.PI / 360));
    const xy = ([la, lo]) => [(lo + 180) / 360, (merc(LAT0) - merc(Math.max(Math.min(la, LAT0), LAT1))) / (merc(LAT0) - merc(LAT1))];
    const stage = map.querySelector('.tv-stage'), tip = map.querySelector('.tv-tip');
    map.querySelector('.tv-land').setAttribute('d', LAND);
    map.querySelector('.tv-grat').innerHTML = [-60, -30, 0, 30, 60].map(la => `<path d="M0 ${xy([la, 0])[1] * H}H${W}"/>`).join('') + [-120, -60, 0, 60, 120].map(lo => `<path d="M${(lo + 180) / 360 * W} 0V${H}"/>`).join('');
    const country = (p) => p.region.split(',').pop().trim(), countries = new Set(PLACES.map(country));
    map.querySelector('.tv-count span').textContent = `${PLACES.length} places · ${countries.size} countries`;
    PLACES.forEach(p => p.f = xy(p.at));
    const MAXZ = 8, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    // zoom + pan
    let z = 1, tx = 0, ty = 0, first = true; const zb = map.querySelectorAll('.tv-ctl button');
    const canPan = () => { const r = map.getBoundingClientRect(); return stage.offsetWidth * z > r.width + 1 || stage.offsetHeight * z > r.height + 1; };
    const clamp = () => { const r = map.getBoundingClientRect(); tx = Math.min(0, Math.max(r.width - stage.offsetWidth * z, tx)); ty = Math.min(0, Math.max(r.height - stage.offsetHeight * z, ty)); map.classList.toggle('pan', canPan()); };
    // markers: nearby places merge into a numbered cluster, like Google Maps
    let marks = [], zLast = 0;
    const cluster = () => {
      const sw = stage.offsetWidth * z, sh = stage.offsetHeight * z, groups = [];
      PLACES.forEach((p, i) => { const x = p.f[0] * sw, y = p.f[1] * sh, g = groups.find(g => Math.hypot(g.x - x, g.y - y) < 30);
        if (g) { g.ids.push(i); g.x = (g.x * (g.ids.length - 1) + x) / g.ids.length; g.y = (g.y * (g.ids.length - 1) + y) / g.ids.length; } else groups.push({ x, y, ids: [i] }); });
      marks.forEach(m => m.el.remove());
      marks = groups.map((g, n) => { const b = document.createElement('button'), many = g.ids.length > 1, f = many ? [g.x / sw, g.y / sh] : PLACES[g.ids[0]].f;
        b.type = 'button'; b.className = many ? 'tv-pin tv-cl' : 'tv-pin'; b.style.cssText = `left:${f[0] * 100}%;top:${f[1] * 100}%;--i:${n};scale:${1 / z}`;
        if (!first) b.style.animation = 'none';
        b.setAttribute('aria-label', many ? `${g.ids.length} places: ${g.ids.map(i => PLACES[i].name).join(', ')}` : `${PLACES[g.ids[0]].name}, ${PLACES[g.ids[0]].region}`);
        b.innerHTML = many ? `<i>${g.ids.length}</i>` : '<i></i>'; stage.appendChild(b); return { el: b, ids: g.ids, f }; });
      marks.forEach(m => { m.el.addEventListener('mouseenter', () => show(m)); m.el.addEventListener('mouseleave', later); m.el.addEventListener('focus', () => show(m));
        m.el.addEventListener('click', (e) => { e.stopPropagation(); if (m.ids.length > 1 && z < MAXZ) { hide(); const r = map.getBoundingClientRect(); zoomTo(Math.min(MAXZ, z * 2.5), m.f[0] * stage.offsetWidth * z + tx, m.f[1] * stage.offsetHeight * z + ty, true); } else show(m); }); });
      first = false; zLast = z;
    };
    const apply = () => { clamp(); stage.style.transform = `translate(${tx}px, ${ty}px) scale(${z})`; map.classList.toggle('zoomed', z > 1); zb[0].disabled = z >= MAXZ; zb[1].disabled = z <= 1;
      if (z !== zLast || !marks.length) cluster(); };
    const zoomTo = (nz, cx, cy, centre) => { const r = map.getBoundingClientRect(); cx ??= r.width / 2; cy ??= r.height / 2;
      if (centre) { tx = r.width / 2 - (cx - tx) * nz / z; ty = r.height / 2 - (cy - ty) * nz / z; } else { tx = cx - (cx - tx) * nz / z; ty = cy - (cy - ty) * nz / z; }
      z = nz; apply(); };
    zb.forEach(b => b.addEventListener('click', () => { hide(); zoomTo(Math.min(MAXZ, Math.max(1, +b.dataset.z > 0 ? z * 1.8 : z / 1.8))); }));
    let drag = null;
    stage.addEventListener('pointerdown', (e) => { if (!canPan() || e.target.closest('.tv-pin')) return; drag = { x: e.clientX - tx, y: e.clientY - ty }; map.classList.add('drag'); stage.setPointerCapture(e.pointerId); });
    stage.addEventListener('pointermove', (e) => { if (!drag) return; hide(); tx = e.clientX - drag.x; ty = e.clientY - drag.y; apply(); });
    stage.addEventListener('pointerup', () => { drag = null; map.classList.remove('drag'); });
    // card: photo carousel; a cluster card gets a row of place tabs
    let cur = null, pick = 0, k = 0, timer = 0, hideT = 0;
    const slides = (p) => (p.photos.length ? p.photos : Array(5).fill(null)).map((src, j) => src ? `<img src="${src}" alt="${p.name}, photo ${j + 1}"${j ? ' loading="lazy"' : ''}>` : `<span class="ph" style="--h:${(p.name.length * 37 + j * 47) % 360}">${p.name} · ${j + 1}</span>`);
    const go = (n) => { const ph = tip.querySelectorAll('.tv-ph > :not(button):not(.tv-dots)'), d = tip.querySelectorAll('.tv-dots i'); if (!ph.length) return; k = (n + ph.length) % ph.length; ph.forEach((x, j) => x.classList.toggle('on', j === k)); d.forEach((x, j) => x.classList.toggle('on', j === k)); };
    const fill = () => { const p = PLACES[cur.ids[pick]], sl = slides(p), many = cur.ids.length > 1;
      tip.innerHTML = `<div class="tv-ph">${sl.join('')}<button type="button" class="pv" aria-label="Previous photo">‹</button><button type="button" class="nx" aria-label="Next photo">›</button><div class="tv-dots">${sl.map(() => '<i></i>').join('')}</div></div><div class="tv-tip-b">${many ? `<div class="tv-tabs" role="tablist">${cur.ids.map((i, j) => `<button type="button" role="tab" aria-selected="${j === pick}" data-j="${j}">${PLACES[i].name}</button>`).join('')}</div>` : ''}<b>${p.name}</b><small>${p.region}${p.when ? ' · ' + p.when : ''}</small>${p.photos.length ? '' : '<span class="smp">photos coming soon</span>'}</div>`;
      go(0); tip.querySelector('.pv').onclick = () => { go(k - 1); restart(); }; tip.querySelector('.nx').onclick = () => { go(k + 1); restart(); };
      tip.querySelectorAll('.tv-tabs button').forEach(b => b.onclick = (e) => { e.stopPropagation(); pick = +b.dataset.j; fill(); }); restart(); };
    const show = (m) => { clearTimeout(hideT); if (cur === m) return; cur = m; pick = 0; fill();
      marks.forEach(x => x.el.classList.toggle('on', x === m));
      const r = map.getBoundingClientRect(), pr = m.el.getBoundingClientRect(), tw = tip.offsetWidth, th = tip.offsetHeight, px = pr.left - r.left + pr.width / 2, py = pr.top - r.top;
      let left = Math.min(r.width - tw - 8, Math.max(8, px - tw / 2)), top;
      if (py - th - 34 > 8) top = py - th - 34; else if (py + 14 + th < r.height - 8) top = py + 14;
      else { top = Math.min(r.height - th - 8, Math.max(8, py - th / 2 - 14)); left = px + 22 + tw < r.width - 8 ? px + 22 : px - tw - 22; }
      tip.style.left = left + 'px'; tip.style.top = top + 'px'; tip.classList.add('on'); };
    const restart = () => { clearInterval(timer); if (!reduce) timer = setInterval(() => go(k + 1), 2400); };
    const hide = () => { clearInterval(timer); tip.classList.remove('on'); cur = null; marks.forEach(x => x.el.classList.remove('on')); };
    const later = () => { clearTimeout(hideT); hideT = setTimeout(hide, 280); };
    tip.addEventListener('mouseenter', () => clearTimeout(hideT)); tip.addEventListener('mouseleave', later);
    map.addEventListener('click', (e) => { if (!e.target.closest('.tv-tip, .tv-pin, .tv-ctl')) hide(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') hide(); });
    if ('IntersectionObserver' in window) { const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { map.classList.add('on'); io.disconnect(); } }, { threshold: .3 }); io.observe(map); } else map.classList.add('on');
    addEventListener('resize', () => { hide(); zLast = 0; apply(); });
    map._fit = () => { z = 1; tx = (map.getBoundingClientRect().width - stage.offsetWidth) / 2; ty = 0; zLast = 0; apply(); };
    map._hide = hide;
    map._fit();
  })();

