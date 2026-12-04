// Captures desktop + mobile d'une ou plusieurs pages générées.
// Usage : node modeles/capture.js sortie_dir page1.html [page2.html ...]
// Les photos Unsplash sont bloquées dans ce conteneur : elles sont remplacées
// par un aplat gris légendé (« PHOTO ») pour juger la composition.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [out, ...pages] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const [nom, vp] of [['desktop', { width: 1440, height: 900 }], ['mobile', { width: 390, height: 844 }]]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 1 });
    await ctx.route(/images\.unsplash\.com/, r => r.fulfill({ contentType: 'image/svg+xml',
      body: '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000"><rect width="100%" height="100%" fill="#8a8a8a"/><text x="50%" y="50%" font-size="60" text-anchor="middle" fill="#ddd" font-family="sans-serif">PHOTO</text></svg>' }));
    for (const p of pages) {
      const pg = await ctx.newPage();
      await pg.goto('file://' + path.resolve(p), { waitUntil: 'networkidle' }).catch(() => {});
      await pg.evaluate(() => document.querySelectorAll('.rv').forEach(x => x.classList.add('in')));
      await pg.waitForTimeout(600);
      const base = path.basename(path.dirname(path.resolve(p)));
      await pg.screenshot({ path: `${out}/${base}-${nom}-haut.png` });
      await pg.screenshot({ path: `${out}/${base}-${nom}-full.png`, fullPage: true });
      await pg.close();
    }
    await ctx.close();
  }
  await b.close();
})();
