import re
p='portfolio.html'; s=open(p).read()
def r(a,b,count=1):
    global s; assert s.count(a)==count,(s.count(a),a[:80]); s=s.replace(a,b)

# 0 · the calm case-study look becomes a class any flat case can use
s = s.replace('#cs-root:has(.xo-hero)', '#cs-root.calm')
r("    let secN = 0; root.querySelectorAll('.cs-paper .cs-label i')", "    root.classList.toggle('calm', !!d.flat);\n    let secN = 0; root.querySelectorAll('.cs-paper .cs-label i')")

# 1 · the Work folder card
a0 = s.index('<div class="cursor viewer" aria-hidden="true"><svg viewBox="0 0 18 18"><path d="M2 1.5 15.5 8 9 9.4 6.4 16z"/></svg><span>Design engineer</span></div>')
a1 = s.index('</a>', a0)
card = '''<div class="cursor viewer" aria-hidden="true" style="--c: var(--purple)"><svg viewBox="0 0 18 18"><path d="M2 1.5 15.5 8 9 9.4 6.4 16z"/></svg><span>Fintech</span></div>
            <div class="thumb qp-thumb" style="--tint: color-mix(in srgb, var(--purple) 12%, var(--panel));"><div class="qp-t" aria-hidden="true">
              <img class="t1" src="assets/qapita/transactions.webp" alt="" loading="lazy">
              <img class="t2" src="assets/qapita/award-plan.png" alt="" loading="lazy">
              <img class="t3" src="assets/qapita/exercise.png" alt="" loading="lazy">
            </div></div>
            <div class="card-body">
              <div class="meta mono"><span>Qapita</span><span class="sep">|</span><span class="status shipped">Shipped</span><span class="sep">|</span><span>—</span></div>
              <h3>ESOP management, from the first token to soft launch</h3>
              <p>A design system, the core flows, an admin dashboard and the forms that run equity for listed and unlisted companies.</p>
              <div class="card-foot"><div class="metric"><b>0 → 1</b><span>design system to soft launch</span></div><span class="btn read">Read case study <svg class="ico"><use href="#i-arrow"/></svg></span></div>
            </div>
          '''
s = s[:a0] + card + s[a1:]
r("'Ledgerly': ['Fintech', 'B2B', 'Web app']", "'Qapita': ['Fintech', 'B2B SaaS', 'Web app']")

# 2 · the case-study data
n0 = s.index("    'ledgerly':"); n1 = s.index('\n', n0) + 1
QP = r"""    'qapita': {
      flat: true, fc: '--purple',
      tldr: [['The brief', 'Design ESOP management from a blank file: one place to run plans, grants, vesting, exercise and reports.'], ['What I designed', 'The design system, the core user flows, an admin dashboard, and the forms for both listed and unlisted companies.'], ['Outcome', 'Took the product from its very first stage to a soft launch, as the only designer in an agile team.']],
      drop: ['people told', 'journey', 'how i thought', 'every screen'],
      reqLead: 'Qapita was building ESOP management from the ground up, and I joined as its only product designer at the very first stage. The product had to:',
      chapters: [
        { id: 'brief', t: 'The brief', p: 'A new product, not a redesign: equity admin for companies of every stage.', secs: [['overview', 'Context'], ['ouch', 'The requirement', 'What the product had to do']] },
        { id: 'learn', t: 'Understanding', p: 'User interviews and market research before the first screen.', secs: [['research', 'Research']] },
        { id: 'approach', t: 'The approach', p: 'Foundations first, then the flows every role would walk through.', secs: [['design system', 'Design system'], ['user flows', 'User flows']] },
        { id: 'solution', t: 'The solution', p: 'A dashboard that answers the first question, and forms that break the long ones down.', secs: [['dashboard', 'Dashboard'], ['screen', 'Screen, decoded', 'A long form, one step at a time'], ['flows &', 'Flows & forms'], ['listed', 'Listed vs unlisted'], ['reports', 'Reports & access']] },
        { id: 'outcome', t: 'The outcome', p: 'From a blank file to a soft launch.', secs: [['what changed', 'Soft launch']] },
        { id: 'reflect', t: 'Reflection', p: 'What I’d keep, and what I’d change next time.', secs: [['future me', 'Notes to future me']] },
      ],
      company: 'Qapita · ESOP management', co: 'Q', role: 'Product Designer', timeline: '—',
      teamList: ['4–5 backend devs', '2 frontend devs', '2 QA', '1 product owner', '1 designer (me)'],
      tools: ['Figma', 'FigJam'],
      hero: `<div class="qp-hero">
        <img class="h1" src="${QA}transactions.webp" alt="">
        <img class="h2" src="${QA}award-plan.png" alt="">
        <img class="h3" src="${QA}exercise.png" alt="">
        <span class="qp-chip c1"><i></i>Unlisted</span><span class="qp-chip c2"><i></i>Listed</span>
      </div>`,
      overview: 'Qapita’s ESOP management lets a company run its whole equity lifecycle in one place: plans, grants, approvals, vesting, exercise, valuations and reports. I joined when the product was at its very first stage, and worked in an agile team as its only product designer.',
      roles: ['Research', 'Design system', 'User flows', 'Dashboard design', 'Forms', 'Soft launch'],
      impact: [['Product designer on the team', '1'], ['Company types, one product', '2'], ['Where I started', 'Day 0']],
      ouch: [['Whole lifecycle', 'Cover plans, grants, approvals, vesting, exercise and reports in one product'], ['Two kinds of company', 'Work for unlisted startups and listed companies, whose prices and rules differ'], ['Clear at a glance', 'Let an admin see where the pool stands without opening a spreadsheet']],
      hmw: '…make equity admin as clear as a bank statement, for a startup and a listed company alike?',
      shot: QA + 'award-plan.png', shotRatio: '1812 / 1317',
      pins: [[19, 40, 'Step list', 'Six steps, each one ticks itself off'], [62, 33, 'One field at a time', 'Required fields marked, nothing hidden'], [62, 52, 'Award types', 'Options, shares, SARs and SAR-EQ in one list'], [57, 86, 'Pool toggle', 'Surrendered options go back to the pool']],
      blocks: [
        { label: 'Research', h: 'Four roles, one cap table', html: `<div class="qr">
          <p class="qr-lead">Through user interviews and market research, four roles kept coming up. Each one opens the product with a different question.</p>
          <div class="qr-m"><span>User interviews</span><span>Market research</span></div>
          <ul class="qr-p">
            <li><span class="qr-a">F</span><b>Founder · CFO</b><p>“Who owns what after this round, and how much of the pool is left?”</p></li>
            <li><span class="qr-a">HR</span><b>HR admin</b><p>“Grant, chase approvals, send letters, without a spreadsheet.”</p></li>
            <li><span class="qr-a">E</span><b>Employee</b><p>“What are my options worth, and when can I exercise?”</p></li>
            <li><span class="qr-a">CS</span><b>Company secretary · legal</b><p>“Are the board consents and registers ready for an audit?”</p></li>
          </ul>
          <span class="xo-cap qr-cap">the jobs each role came with, in my words</span>
        </div>` },
        { label: 'Design system', h: 'Foundations before features', html: `<div class="qds">
          <div class="qds-card">
            <h4>Colour</h4>
            <div class="qds-sw"><span style="--c:#5B2BD0"><i></i>Primary<code>#5B2BD0</code></span><span style="--c:#F6D04D"><i></i>Highlight<code>#F6D04D</code></span><span style="--c:#2E9E5B"><i></i>Success<code>#2E9E5B</code></span><span style="--c:#E0A21B"><i></i>Pending<code>#E0A21B</code></span><span style="--c:#D9443B"><i></i>Error<code>#D9443B</code></span><span style="--c:#1E1B2E"><i></i>Ink<code>#1E1B2E</code></span></div>
            <h4>Type</h4>
            <div class="qds-type"><span class="t1">Grant summary</span><span class="t2">Vesting schedule</span><span class="t3">Body · 14 / 20</span><span class="t4">LABEL · 11 / 16</span></div>
          </div>
          <div class="qds-card">
            <h4>Components</h4>
            <div class="qds-c">
              <span class="qb p">Create grant</span><span class="qb s">Save draft</span>
              <label class="qi"><small>Name of award plan *</small><span>ESOP 2024 · Pool A</span></label>
              <label class="qi"><small>Type of award</small><span class="dd">Option awards</span></label>
              <div class="qch"><span class="ok">Approved</span><span class="pe">Pending</span><span class="no">Rejected</span><span class="nw">New</span></div>
              <div class="qst"><i class="d"></i><i class="d"></i><i class="a"></i><i></i><i></i></div>
              <span class="qtg"><i></i>Add back to pool</span>
            </div>
          </div>
          <span class="xo-cap qds-cap">recreated for this page, in today’s Qapita colours</span>
        </div>` },
        { label: 'User flows', h: 'One lifecycle, two kinds of company', html: `<div class="qf">
          <ol class="qf-steps">${[['Plan', 'Pool, award type, vesting rules'], ['Grant', 'Who gets how many'], ['Approve', 'Board or maker-checker sign-off'], ['Accept', 'Employee e-signs the letter'], ['Vest', 'Schedules tick over'], ['Exercise', 'Pay, tax, allot shares'], ['Report', 'Registers and audit trail']].map(([t, d], i) => `<li style="--i:${i}"><span>${i + 1}</span><b>${t}</b><small>${d}</small></li>`).join('')}</ol>
          <div class="qf-fork">
            <p class="qf-k">At valuation and exercise, the flow splits</p>
            <div class="qf-b u"><span class="qf-tag">Unlisted</span><b>Price comes from a valuation</b><p>The fair market value in the latest valuation report sets the exercise price and the tax.</p></div>
            <div class="qf-b l"><span class="qf-tag">Listed</span><b>Price follows the market</b><p>The exchange price moves daily, and trading windows and insider rules gate every exercise.</p></div>
          </div>
        </div>` },
        { label: 'Dashboard', h: 'Where does our pool stand?', html: `<div class="qd" data-co="u">
          <div class="qd-sw" role="group" aria-label="Company type"><button type="button" data-co="u" aria-pressed="true">Unlisted company</button><button type="button" data-co="l" aria-pressed="false">Listed company</button></div>
          <div class="qd-app">
            <aside class="qd-nav" aria-hidden="true"><span class="qd-logo"></span><i class="on"></i><i></i><i></i><i></i><i></i></aside>
            <div class="qd-main">
              <div class="qd-head"><div><small>ESOP dashboard</small><b>Acme Technologies <span class="qd-tag"><span class="u">Private</span><span class="l">NSE listed</span></span></b></div><span class="qd-btn">+ New grant</span></div>
              <div class="qd-kpis">
                <div><small>Pool size</small><b>1,00,000</b><span>options</span></div>
                <div><small>Granted</small><b>62,400</b><span>to 148 people</span></div>
                <div><small>Vested</small><b>28,900</b><span>46% of granted</span></div>
                <div class="qd-price"><small><span class="u">Fair market value</span><span class="l">NSE closing price</span></small><b><span class="u">₹120</span><span class="l">₹186.18</span></b><span><span class="u">last valuation report</span><span class="l">updated every trading day</span></span></div>
              </div>
              <div class="qd-row">
                <div class="qd-card"><h4>Pool at a glance</h4><div class="qd-donut"><svg viewBox="0 0 42 42"><circle class="bg" cx="21" cy="21" r="15.9"/><circle class="s1" cx="21" cy="21" r="15.9" pathLength="100"/><circle class="s2" cx="21" cy="21" r="15.9" pathLength="100"/></svg><div><b>38%</b><small>available</small></div></div><ul class="qd-lg"><li><i class="s1"></i>Vested 29%</li><li><i class="s2"></i>Unvested 33%</li><li><i></i>Available 38%</li></ul></div>
                <div class="qd-card"><h4>Vesting, next 6 months</h4><div class="qd-bars">${[38, 62, 45, 80, 52, 70].map((h, i) => `<i style="--h:${h}%;--i:${i}"><b>${['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'][i]}</b></i>`).join('')}</div></div>
                <div class="qd-card"><h4>Needs your action</h4><ul class="qd-todo"><li><span>3 grants awaiting approval</span><em class="pe">Pending</em></li><li><span>2 exercise requests</span><em class="nw">New</em></li><li><span class="u">Valuation report due in 18 days</span><span class="l">Trading window closes Friday</span><em class="wa">Soon</em></li></ul></div>
              </div>
            </div>
          </div>
          <span class="xo-cap qd-cap">recreated with sample numbers · switch the company type</span>
        </div>` },
        { label: 'Flows & forms', h: 'Long forms, broken into decisions', html: `<div class="qs">
          <div class="qs-tabs" role="tablist" aria-label="Product screens">${[['Approvals', 'Record a grant, pick who signs off and how.'], ['Exercise', 'Five steps with a live summary of what the employee pays.'], ['Transactions', 'Every share issuance, searchable and exportable.']].map(([t, d], i) => `<button type="button" role="tab" aria-selected="${i ? 'false' : 'true'}" data-i="${i}"><b>${t}</b><small>${d}</small><i></i></button>`).join('')}</div>
          <div class="qs-view">${['approvals.png', 'exercise.png', 'transactions.webp'].map((f, i) => `<img src="${QA}${f}" alt=""${i ? '' : ' class="on"'} loading="lazy">`).join('')}</div>
        </div>` },
        { label: 'Listed vs unlisted', h: 'Same grant, a different price', html: `<div class="ql">
          <figure class="ql-img"><img src="${QA}fmv.png" alt="Two price cards: fair market value of INR 120 from a valuation, and an NSE closing market price of INR 186.18." loading="lazy"></figure>
          <div class="ql-notes">
            <div><span class="qf-tag">Unlisted</span><p>Exercise price and tax come from the fair market value in the latest valuation report.</p></div>
            <div><span class="qf-tag l">Listed</span><p>The closing market price replaces the valuation, so the same screens show a live number.</p></div>
            <p class="ql-k">One component, two data sources. The forms and flows stay the same for both.</p>
          </div>
        </div>` },
        { label: 'Reports & access', h: 'The audit-ready bits', html: `<div class="qa">
          <figure><img src="${QA}reports.png" alt="A list of reports, each with Customise and Generate buttons." loading="lazy"><figcaption>Statutory registers and reports, one click each</figcaption></figure>
          <figure><img src="${QA}data-room.webp" alt="A Configure Access form for a data room, with roles and permissions." loading="lazy"><figcaption>Data rooms with role-based access for investors and staff</figcaption></figure>
        </div>` },
      ],
    },
"""
s = s[:n0] + QP + s[n1:]
# QA path constant next to XO
m = re.search(r"\n(\s*)const XO = [^\n]*\n", s); assert m
s = s[:m.end()] + m.group(1) + "const QA = 'assets/qapita/';\n" + s[m.end():]

# 3 · behaviour: dashboard switch, screen tabs, reveal
r("    root.querySelectorAll('.wl').forEach(wl => {", """    clearInterval(root._qd); clearInterval(root._qs);
    root.querySelectorAll('.qd').forEach(qd => { const bs = [...qd.querySelectorAll('.qd-sw button')]; const set = (c) => { qd.dataset.co = c; bs.forEach(x => x.setAttribute('aria-pressed', x.dataset.co === c)); };
      bs.forEach(x => x.addEventListener('click', () => { clearInterval(root._qd); set(x.dataset.co); }));
      if (!matchMedia('(prefers-reduced-motion: reduce)').matches) root._qd = setInterval(() => set(qd.dataset.co === 'u' ? 'l' : 'u'), 4200); });
    root.querySelectorAll('.qs').forEach(qs => { const bs = [...qs.querySelectorAll('.qs-tabs button')], im = [...qs.querySelectorAll('.qs-view img')]; let k = 0;
      const set = (n) => { k = n; bs.forEach((b, j) => { b.setAttribute('aria-selected', String(j === n)); b.classList.remove('run'); }); im.forEach((x, j) => x.classList.toggle('on', j === n)); void bs[n].offsetWidth; bs[n].classList.add('run'); };
      bs.forEach(b => b.addEventListener('click', () => { set(+b.dataset.i); clearInterval(root._qs); }));
      set(0); if (!matchMedia('(prefers-reduced-motion: reduce)').matches) root._qs = setInterval(() => { if (!document.hidden) set((k + 1) % bs.length); }, 4000); });
    if ('IntersectionObserver' in window) { const qio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('on'); qio.unobserve(e.target); } }), { threshold: .3 }); root.querySelectorAll('.qd, .qf').forEach(x => qio.observe(x)); } else root.querySelectorAll('.qd, .qf').forEach(x => x.classList.add('on'));
    root.querySelectorAll('.wl').forEach(wl => {""")

# 4 · styles
CSS = open('tools/qapita.css').read()
i = s.index("/* outcome + film, one section */")
s = s[:i] + CSS + s[i:]
open(p,'w').write(s); print('ok', s.count('#cs-root.calm'))
