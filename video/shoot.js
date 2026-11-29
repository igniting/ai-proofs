const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const dir = process.argv[2];
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort();
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2304, height: 1296 }, deviceScaleFactor: 1 });
  for (const f of files) {
    const out = path.join(dir, f.replace('.html', '.png'));
    await p.goto('file://' + path.resolve(dir, f));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(80);
    // shrink text that does not fit its box (narrower when a portrait panel is present)
    await p.evaluate(() => {
      const s = document.querySelector('.safe'); if (!s) return;
      for (let k = 0; k < 14 && s.scrollHeight > s.clientHeight + 2; k++) {
        s.querySelectorAll('.q, .big, .body, .post .t, .sub, .small, .who').forEach(el => {
          const f = parseFloat(getComputedStyle(el).fontSize); el.style.fontSize = (f * 0.94) + 'px'; });
      }
    });
    const over = await p.evaluate(() => { const s = document.querySelector('.safe'); return s ? s.scrollHeight - s.clientHeight : 0; });
    if (over > 2) console.log('OVERFLOW', f, over);
    await p.screenshot({ path: out });
  }
  await b.close(); console.log('shot', files.length);
})();
