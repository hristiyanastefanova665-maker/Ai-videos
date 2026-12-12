// Рендерира calendar-2027.html в PDF и PNG (~600 dpi)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const url = 'file://' + path.join(dir, 'calendar-2027.html');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(url);
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: path.join(dir, 'calendar-2027.pdf'), width: '85mm', height: '55mm', printBackground: true });
  const p2 = await browser.newPage({ viewport: { width: 322, height: 208 }, deviceScaleFactor: 600 / 96 });
  await p2.goto(url);
  await p2.evaluate(() => document.fonts.ready);
  await (await p2.$('.card')).screenshot({ path: path.join(dir, 'calendar-2027.png') });
  await browser.close();
})();
