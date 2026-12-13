import re,sys
p='portfolio.html'; s=open(p).read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:70],c); s=s.replace(a,b)
# tokens
rep("--em-y: #E89B00;", "--em-y: #E89B00; --apollo: #00A59E; --apollo-2: #F27B1D;")
rep("--em-y: #FFC247;", "--em-y: #FFC247; --apollo: #3FD1C8; --apollo-2: #FFA35C;", 2)
# css
css=open('tools/apollo.css').read()
rep("/* outcome + film, one section */", css+"\n/* outcome + film, one section */")
# card
i=s.index('<span>Kin Health</span>'); a=s.rindex('<a class="card"',0,i); b=s.index('</a>',i)+4
card='''<a class="card" href="#contact" data-tags="consumer">
            <span class="sel" aria-hidden="true"><i></i><i></i><i></i><i></i></span>
            <div class="cursor viewer" aria-hidden="true" style="--c: var(--teal)"><svg viewBox="0 0 18 18"><path d="M2 1.5 15.5 8 9 9.4 6.4 16z"/></svg><span>Healthtech</span></div>
            <div class="thumb ap-thumb" style="--tint: color-mix(in srgb, var(--apollo) 14%, var(--panel));"><div class="ap-t" aria-hidden="true">
              <img class="t1" src="assets/apollo/pharmacy-2.webp" alt="" loading="lazy">
              <img class="t2" src="assets/apollo/consult.webp" alt="" loading="lazy">
              <img class="t3" src="assets/apollo/labtests.webp" alt="" loading="lazy">
            </div></div>
            <div class="card-body">
              <div class="meta mono"><span>Apollo 24|7</span><span class="sep">|</span><span class="status shipped">Shipped</span><span class="sep">|</span><span>3 months</span></div>
              <h3>Pharmacy, doctors and lab tests, in one connected app</h3>
              <p>Flows, UI and micro-interactions for a healthcare ecosystem built for people across India, with Think Design.</p>
              <div class="card-foot"><div class="metric"><b>3 in 1</b><span>services, one experience</span></div><span class="btn read">Read case study <svg class="ico"><use href="#i-arrow"/></svg></span></div>
            </div>
          </a>'''
s=s[:a]+card+s[b:]
rep("const F_BRAND = { 'Xoxoday': '--empuls', 'Qapita': '--qapita' };", "const F_BRAND = { 'Xoxoday': '--empuls', 'Qapita': '--qapita', 'Apollo 24|7': '--apollo' };")
rep("'Kin Health': ['Healthtech', 'B2C', 'Mobile']", "'Apollo 24|7': ['Healthtech', 'B2C', 'Mobile app']")
rep("const QA = 'assets/qapita/';", "const QA = 'assets/qapita/';\n  const AP = 'assets/apollo/';")
ent=open('tools/apollo_entry.js').read()
rep("    'kin-health':    { company: 'Think Design · client project', co: 'TD', device: 'phone', role: 'Product Designer', team: 'PM, 3 engineers, researcher', timeline: '3 months' },\n", ent)
# role icon
rep("    'Dashboard design': ico(", "    'Micro-interactions': ico('<path d=\"M4 12h3l2-5 4 10 2-5h5\"/>'),\n    'Dashboard design': ico(")
# js
rep("clearInterval(root._qd); clearInterval(root._qs);", "clearInterval(root._qd); clearInterval(root._qs); clearInterval(root._af);\n    root.querySelectorAll('.af').forEach(af => { const bs = [...af.querySelectorAll('.af-sw button')], fl = [...af.querySelectorAll('.af-flow')]; let k = 0;\n      const set = (n) => { k = n; bs.forEach((b, j) => b.setAttribute('aria-pressed', String(j === n))); fl.forEach((f, j) => f.classList.toggle('on', j === n)); };\n      bs.forEach((b, j) => b.addEventListener('click', () => { clearInterval(root._af); set(j); }));\n      if (!matchMedia('(prefers-reduced-motion: reduce)').matches) root._af = setInterval(() => { if (!document.hidden) set((k + 1) % bs.length); }, 4800); });")
rep("root.querySelectorAll('.qd, .qf').forEach(x => qio.observe(x)); } else root.querySelectorAll('.qd, .qf').forEach(x => x.classList.add('on'));", "root.querySelectorAll('.qd, .qf, .ae').forEach(x => qio.observe(x)); } else root.querySelectorAll('.qd, .qf, .ae').forEach(x => x.classList.add('on'));")
open(p,'w').write(s); print('ok')
