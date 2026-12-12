// Рендерира calendar-2027.html в PDF и PNG (~600 dpi)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const url = 'file://' + path.join(dir, 'calendar-2027.html');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(url);
  await page.pdf({ path: path.join(dir, 'calendar-2027.pdf'), width: '85mm', height: '55mm', printBackground: true });
  const p2 = await browser.newPage({ viewport: { width: 322, height: 208 }, deviceScaleFactor: 600 / 96 });
  await p2.goto(url);
  const cards = await p2.$$('.card');
  await cards[0].screenshot({ path: path.join(dir, 'front.png') });
  await cards[1].screenshot({ path: path.join(dir, 'back.png') });
  await browser.close();
})();
