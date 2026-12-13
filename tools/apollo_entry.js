    'apollo-24-7': {
      flat: true,
      tldr: [['The brief', 'Apollo 24|7 wanted one better customer experience across many touchpoints: medicines, doctors and lab tests.'], ['What I designed', 'User flows, UI and micro-interactions, with one other designer at Think Design.'], ['Outcome', 'A connected healthcare ecosystem where online pharmacy, doctor consults and home lab tests share one journey.']],
      drop: ['people told', 'journey', 'how i thought', 'every screen', 'screen', 'future me'],
      reqLead: 'Apollo 24|7 came to Think Design with a vision, not a single broken flow: a better experience across every customer touchpoint. The ecosystem had to:',
      chapters: [
        { id: 'brief', t: 'The brief', p: 'One healthcare app for a whole country, built from three services.', secs: [['overview', 'Context'], ['ouch', 'The requirement', 'What the ecosystem had to do']] },
        { id: 'learn', t: 'Understanding', p: 'Three services, one person on the other end.', secs: [['ecosystem', 'The ecosystem']] },
        { id: 'approach', t: 'The approach', p: 'Map each journey, then share every step that can be shared.', secs: [['user flows', 'User flows']] },
        { id: 'solution', t: 'The solution', p: 'Clear UI, and small motions that say “done” at every wait.', secs: [['micro', 'Micro-interactions'], ['app today', 'The app today']] },
        { id: 'outcome', t: 'The outcome', p: 'Three services that feel like one app.', secs: [['what changed', 'Outcome']] },
      ],
      titleMark: 'one connected app',
      company: 'Apollo 24|7 · Think Design client', co: 'A', role: 'Product Designer', timeline: '3 months',
      teamList: ['2 designers (incl. me)', '1 developer', '2 client stakeholders'],
      tools: ['Figma', 'Miro'],
      hero: `<div class="ap-hero">
        <img class="h1" src="${AP}pharmacy-1.webp" alt="">
        <img class="h2" src="${AP}consult.webp" alt="">
        <img class="h3" src="${AP}labtests.webp" alt="">
        <span class="ap-chip c1"><i>✓</i>Medicines on the way</span>
        <span class="ap-chip c2"><i>●</i>Doctor · 4:30 pm</span>
        <span class="ap-chip c3"><i>✓</i>Sample collected</span>
      </div>`,
      overview: 'Apollo 24|7 is the digital healthcare venture of Apollo, one of India’s largest hospital groups. It wanted a better customer experience across many touchpoints, so Think Design partnered with them on a connected digital ecosystem: online pharmacy, online doctor consultations and diagnostic lab tests at home. The platform had to meet the diverse healthcare needs of people across India, and make everyday care accessible and seamless.',
      roles: ['User flows', 'Visual design', 'Micro-interactions'],
      impact: [['Services in one connected experience', '3'], ['Months from brief to design', '3'], ['Designers on the project', '2']],
      ouch: [['One ecosystem', 'Pharmacy, doctor consults and lab tests should feel like one app, not three'], ['For all of India', 'Work for every kind of user, from a first-time smartphone user to a caregiver ordering for parents'], ['Reassure at every wait', 'A delivery, a doctor or a report: always show what’s happening and what’s next']],
      hmw: '…make getting medicines, a doctor and a lab test feel like one seamless journey, for anyone in India?',
      blocks: [
        { label: 'Ecosystem', h: 'Three services, one person', html: `<div class="ae">
          <div class="ae-nodes">
            <div class="ae-n"><svg viewBox="0 0 24 24"><rect x="2.5" y="8.5" width="19" height="7" rx="3.5" transform="rotate(-45 12 12)"/><path d="M9.5 9.5l5 5"/></svg><b>Online pharmacy</b><p>Search, or upload a prescription, and get medicines delivered.</p></div>
            <div class="ae-n"><svg viewBox="0 0 24 24"><path d="M6 3v6a4 4 0 0 0 8 0V3"/><path d="M10 13v3a4 4 0 0 0 8 0v-2"/><circle cx="18" cy="12" r="2"/></svg><b>Doctor consultations</b><p>Pick a speciality, a doctor and a slot, then consult online.</p></div>
            <div class="ae-n"><svg viewBox="0 0 24 24"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/><path d="M7.5 15h9"/></svg><b>Lab tests at home</b><p>Book a test, get a sample collected at home, read the report.</p></div>
          </div>
          <ul class="ae-h">${[['Consult', 'Pharmacy', 'A prescription from the consult turns into a cart, no retyping.'], ['Consult', 'Lab test', 'Tests the doctor suggests can be booked in a tap.'], ['Lab test', 'Consult', 'The report goes back to a doctor for the next step.']].map(([a, b, t], i) => `<li style="--i:${i}"><span class="pair"><span>${a}</span><em>→</em><span>${b}</span></span><p>${t}</p></li>`).join('')}</ul>
          <div class="ae-base"><small>Shared by all three</small><span>One login</span><span>Family profiles</span><span>Addresses</span><span>Payments</span><span>Orders &amp; tracking</span><span>Health records</span></div>
          <span class="xo-cap">how the pieces connect, in my words</span>
        </div>` },
        { label: 'User flows', h: 'Three journeys, one rhythm', html: `<div class="af">
          <div class="af-sw" role="group" aria-label="Journey">${['Pharmacy', 'Doctor consult', 'Lab test'].map((t, i) => `<button type="button" aria-pressed="${i ? 'false' : 'true'}">${t}</button>`).join('')}</div>
          ${[
            [['Find', 'Search or upload a prescription'], ['Cart', 'Quantities, substitutes, offers'], ['Address & slot', 'Saved addresses, delivery time', 1], ['Pay', 'One checkout', 1], ['Track', 'Live order status', 1]],
            [['Speciality', 'Or describe a symptom'], ['Doctor & slot', 'Experience, fee, next free time'], ['Patient', 'Me or a family member', 1], ['Pay', 'One checkout', 1], ['Consult', 'Video, then the prescription']],
            [['Test or package', 'Search or doctor-suggested'], ['Patient', 'Me or a family member', 1], ['Address & slot', 'Home collection time', 1], ['Pay', 'One checkout', 1], ['Report', 'In the app, shareable']],
          ].map((f, k) => `<ol class="af-flow${k ? '' : ' on'}">${f.map(([t, d, sh], i) => `<li style="--i:${i}"${sh ? ' class="sh"' : ''}><span>${String(i + 1).padStart(2, '0')}</span><b>${t}</b><small>${d}</small></li>`).join('')}</ol>`).join('')}
          <p class="af-k">Learn one journey, and the other two already feel familiar.</p>
        </div>` },
        { label: 'Micro-interactions', h: 'Small motions that say “done”', html: `<div class="am">
          <div class="am-t"><div class="am-s"><div class="am-cart"><span class="add">Add to cart</span><span class="step"><span>−</span>1<span>+</span></span></div><span class="am-bag"><i>1</i></span></div><div><b>Add to cart</b><p>The button turns into a stepper, and the bag counts up.</p></div></div>
          <div class="am-t"><div class="am-s"><div class="am-slots"><span>7–8 am</span><span>8–9 am</span><span>9–10 am</span><span>10–11</span><span>11–12</span><span>4–5 pm</span></div></div><div><b>Pick a slot</b><p>A clear pressed state, so the choice is never in doubt.</p></div></div>
          <div class="am-t"><div class="am-s"><div class="am-up"><svg viewBox="0 0 40 40"><circle class="bg" cx="20" cy="20" r="15.9"/><circle class="fg" cx="20" cy="20" r="15.9" pathLength="100"/></svg><span class="doc">Rx</span><span class="ok"><i>✓</i></span></div></div><div><b>Upload a prescription</b><p>Progress you can see, then a tick when it’s safely in.</p></div></div>
          <div class="am-t"><div class="am-s"><div class="am-tr"><span class="fill"></span>${['Placed', 'Packed', 'On the way', 'Delivered'].map((t, i) => `<span class="st" style="left:${i * 33.33}%;--i:${i}"><small>${t}</small></span>`).join('')}</div></div><div><b>Track it</b><p>Every wait shows where things are and what comes next.</p></div></div>
        </div><span class="xo-cap">recreated for this page; the originals are under NDA</span>` },
        { label: 'The app today', h: 'Apollo 24|7, live', html: `<div class="at">
          <div class="at-strip">${[['pharmacy-1', 'Medicines, delivered fast'], ['pharmacy-2', 'Browse by category'], ['pharmacy-3', 'Brands and offers'], ['consult', 'Find a doctor by speciality'], ['labtests', 'Lab tests and health checks']].map(([f, c]) => `<figure><img src="${AP}${f}.webp" alt="Apollo 24|7 app: ${c}" loading="lazy"><figcaption>${c}</figcaption></figure>`).join('')}</div>
          <div class="at-gif"><img src="${AP}consult-cta.gif" alt="Animated Consult a doctor banner from apollo247.com" loading="lazy"><p>Motion is still part of the product: the consult call-to-action on apollo247.com today.</p></div>
          <span class="xo-cap">current screens from the App Store and apollo247.com</span>
        </div>` },
      ],
    },
