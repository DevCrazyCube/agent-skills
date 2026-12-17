// phone: find text that is clipped by a box or runs off the screen, on every page of the portfolio (served from ~/portfolio on :8817).
// usage: node phone-cut.cjs <prototype build> <width>. Adapt the URL and the page list for another site.
const { chromium } = require(process.env.HOME + '/.npm/_npx/705bc6b22212b352/node_modules/playwright-core');
const [build, W, out] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch({ headless: true, args: ['--enable-gpu', '--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport: { width: +W, height: 800 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, userAgent: 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36' });
  const p = await ctx.newPage(); await p.addInitScript(() => { let s = 7; Math.random = () => (s = (s * 16807) % 2147483647) / 2147483647; });
  const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto(`http://127.0.0.1:8817/prototypes/${build}/index.html`, { waitUntil: 'load' }); await p.waitForTimeout(3500);
  for (const pg of ['home', 'studysync', 'si']) {
    if (pg !== 'home') { await p.evaluate(h => { history.pushState({}, '', h); dispatchEvent(new PopStateEvent('popstate', {state: {}})); }, pg); await p.waitForTimeout(3000); }
    const H = await p.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < H; y += 300) { await p.evaluate(v => scrollTo(0, v), y); await p.waitForTimeout(60); }
    await p.waitForTimeout(1500);
    const r = await p.evaluate(() => {
      const VW = document.documentElement.clientWidth, res = [], seen = new Set();
      const page = document.querySelector('.page.on');
      const tw = document.createTreeWalker(page, NodeFilter.SHOW_TEXT);
      while (tw.nextNode()) {
        const n = tw.currentNode; if (!n.textContent.trim()) continue;
        const el = n.parentElement; if (seen.has(el)) continue; seen.add(el);
        if (el.closest('[aria-hidden="true"], .twin, svg, .scr-caps, .cs-strip .track, .sk-tabs, .tabs-x')) continue;
        const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
        if (!el.offsetParent && cs.position !== 'fixed') continue;
        const rg = document.createRange(); rg.selectNodeContents(n); const t = rg.getBoundingClientRect(); if (!t.width) continue;
        // a parent that clips
        let a = el, why = '';
        while ((a = a.parentElement) && a !== document.body) {
          const s = getComputedStyle(a); if (s.display === 'none') break;
          if (s.overflowX !== 'visible' || s.overflowY !== 'visible') {
            const ar = a.getBoundingClientRect();
            const scrolls = (s.overflowX === 'auto' || s.overflowX === 'scroll') && a.scrollWidth > a.clientWidth + 1;
            if (!scrolls && (t.right > ar.right + 1 || t.bottom > ar.bottom + 1 || t.left < ar.left - 1 || t.top < ar.top - 1)) { why = `clipped by ${a.tagName.toLowerCase()}.${[...a.classList].join('.')} (text ${Math.round(t.left)},${Math.round(t.top + scrollY)} ${Math.round(t.width)}x${Math.round(t.height)} box ${Math.round(ar.left)},${Math.round(ar.top + scrollY)} ${Math.round(ar.width)}x${Math.round(ar.height)})`; break; }
          }
        }
        if (!why && (t.right > VW + 1 || t.left < -1)) why = `off screen x ${Math.round(t.left)}..${Math.round(t.right)}`;
        if (why) res.push(`${el.tagName.toLowerCase()}.${[...el.classList].join('.')} "${n.textContent.trim().slice(0, 50)}" ${why}`);
      }
      return {res, sw: document.documentElement.scrollWidth, VW};
    });
    console.log(`== ${pg} @${W}: page width ${r.sw}/${r.VW}`); r.res.slice(0, 40).forEach(x => console.log('  ' + x));
  }
  console.log('errors', JSON.stringify(errs)); await b.close();
})();
