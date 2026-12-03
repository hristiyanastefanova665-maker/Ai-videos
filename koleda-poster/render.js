// Renders poster.html to a 300 DPI PNG (3543x4724 px = 30x40 cm), a print PDF and a preview.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const file = 'file://' + path.join(__dirname, 'poster.html');
  const W = 1134, H = 1512; // CSS px for 30x40 cm
  const scales = { 'poster-30x40-300dpi.png': 3543 / W, 'preview.png': 0.9 };
  for (const [name, dsf] of Object.entries(scales)) {
    const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: dsf });
    await p.goto(file, { waitUntil: 'networkidle' });
    await p.waitForSelector('body[data-ready="1"]');
    await p.waitForTimeout(300);
    await p.locator('#poster').screenshot({ path: path.join(__dirname, name) });
    if (name.startsWith('poster')) await p.pdf({ path: path.join(__dirname, 'poster-30x40.pdf'), width: '30cm', height: '40cm', printBackground: true });
    await p.close();
  }
  await b.close();
})();
