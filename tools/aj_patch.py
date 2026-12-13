p='portfolio.html'; s=open(p).read()
def rep(a,b):
    global s; c=s.count(a); assert c==1,(a[:60],c); s=s.replace(a,b)
html = r'''          <p class="af-k">Learn one journey, and the other two already feel familiar.</p>
          <div class="aj">${[['zVdtF5W6zco', 3, 19, 'yt-doctor', 'Doctor at home', 'Consult a doctor from anywhere, online', '--sticky-y', -2.2], ['GIxwxX-4tRQ', 3, 20, 'yt-pharmacy', 'Pharmacy at home', 'Buy medicines online, get them at your door', '--sticky-g', 1.8]].map(([id, a, b, img, t, c, sc, r]) => `<figure class="aj-n" style="--sc:var(${sc});--r:${r}deg">
            <div class="aj-st"><span class="aj-tape" aria-hidden="true"></span><span class="aj-tag">Use case</span>
              <div class="aj-v" data-yt="${id}" data-s="${a}" data-e="${b}"><img src="${AP}${img}.jpg" alt="" loading="lazy"><button type="button" aria-label="Play ${t}, 0:${String(a).padStart(2, '0')} to 0:${b}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><span>0:${String(a).padStart(2, '0')}–0:${b}</span></button></div>
            </div>
            <svg class="aj-arr" viewBox="0 0 60 56" aria-hidden="true"><path pathLength="1" d="M14 4 C 4 20, 10 38, 36 46"/><path pathLength="1" d="M26 37 L37 46 L25 53"/></svg>
            <figcaption><b>${t}</b>${c}</figcaption>
          </figure>`).join('')}</div>'''
rep('          <p class="af-k">Learn one journey, and the other two already feel familiar.</p>', html)
css = r'''/* Apollo: use-case videos on sticky notes */
.aj { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 2.4rem; margin-top: 1.6rem; padding: 0 .4rem; }
.aj-n { margin: 0; display: grid; grid-template-columns: auto minmax(0, 1fr); align-items: start; gap: 0 .2rem; }
.aj-st { position: relative; grid-column: 1 / -1; padding: 1.9rem .8rem .8rem; background: var(--sc); border-radius: 3px 3px 14px 3px; box-shadow: 0 1px 0 rgba(0,0,0,.06), 0 18px 26px -18px rgba(0,0,0,.45); transform: rotate(var(--r)); transition: transform .4s cubic-bezier(.3,1.4,.5,1); }
.aj-n:hover .aj-st { transform: rotate(0deg) translateY(-3px); }
.aj-tape { position: absolute; left: 50%; top: -.65rem; width: 4.6rem; height: 1.3rem; translate: -50% 0; rotate: calc(var(--r) * -1.5); background: color-mix(in srgb, #fff 55%, transparent); box-shadow: 0 1px 2px rgba(0,0,0,.08); }
.aj-tag { position: absolute; left: .85rem; top: .7rem; font: 600 1.05rem/1 var(--f-hand); color: #3a3214; }
.aj-v { position: relative; aspect-ratio: 16 / 9; border-radius: 8px; overflow: hidden; background: #fff; box-shadow: 0 0 0 1.5px rgba(30,25,10,.75); }
.aj-v img, .aj-v iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; object-fit: cover; }
.aj-v button { position: absolute; inset: 0; display: grid; place-content: center; justify-items: center; gap: .4rem; border: 0; background: rgba(20,20,20,.12); cursor: pointer; color: #1d1a10; font: 600 .72rem/1 var(--f-mono); transition: background .25s; }
.aj-v button svg { width: 3rem; height: 3rem; padding: .7rem; border-radius: 50%; fill: #fff; background: var(--fc); box-shadow: 0 8px 18px -8px rgba(0,0,0,.5); transition: transform .3s cubic-bezier(.3,1.6,.5,1); }
.aj-v button span { padding: .25rem .5rem; border-radius: 999px; background: #fff; }
.aj-v button:hover { background: rgba(20,20,20,.04); } .aj-v button:hover svg { transform: scale(1.1); }
.aj-arr { width: 3.2rem; height: 3rem; margin: .2rem 0 0 1rem; fill: none; stroke: var(--fc); stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.aj-arr path { stroke-dasharray: 1; stroke-dashoffset: 1; transition: stroke-dashoffset .8s ease .2s; } .aj-arr path + path { transition-delay: .9s; }
.aj.on .aj-arr path { stroke-dashoffset: 0; }
.aj-n figcaption { align-self: end; padding-bottom: .1rem; font: 600 1.2rem/1.2 var(--f-hand); color: var(--muted); }
.aj-n figcaption b { display: block; font: 600 1rem/1.2 var(--f-display); color: var(--ink); margin-bottom: .15rem; }
@media (prefers-reduced-motion: reduce) { .aj-arr path { stroke-dashoffset: 0; transition: none; } }
@media (max-width: 760px) { .aj { grid-template-columns: minmax(0, 1fr); gap: 1.8rem; } }
/* Apollo: teal folder, orange highlights */'''
rep('/* Apollo: teal folder, orange highlights */', css)
js = r'''clearInterval(root._qd); clearInterval(root._qs); clearInterval(root._af);
    root.querySelectorAll('.aj-v').forEach(v => v.querySelector('button').addEventListener('click', () => {
      const { yt, s: a, e: b } = v.dataset;
      if (!/^https?:/.test(location.protocol)) { window.open(`https://www.youtube.com/watch?v=${yt}&t=${a}s`, '_blank', 'noopener'); return; }
      v.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${yt}?start=${a}&end=${b}&autoplay=1&rel=0&playsinline=1&modestbranding=1" title="Apollo 24|7 video" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>`;
    }));'''
rep('clearInterval(root._qd); clearInterval(root._qs); clearInterval(root._af);', js)
rep("root.querySelectorAll('.qd, .qf, .ae').forEach(x => qio.observe(x)); } else root.querySelectorAll('.qd, .qf, .ae').forEach(x => x.classList.add('on'));", "root.querySelectorAll('.qd, .qf, .ae, .aj').forEach(x => qio.observe(x)); } else root.querySelectorAll('.qd, .qf, .ae, .aj').forEach(x => x.classList.add('on'));")
open(p,'w').write(s); print('ok')
