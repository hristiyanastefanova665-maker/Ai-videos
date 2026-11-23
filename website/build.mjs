// Zero-dependency static site build for Hristiyana Creative.
// Usage: node build.mjs   ->  writes the finished site to ./dist
// On Netlify the URL env var is set automatically and used for canonical links and the sitemap.
import { mkdirSync, rmSync, writeFileSync, cpSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { layout, createContext } from './src/layout.mjs';
import * as P from './src/pages.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, 'dist');
const siteUrl = (process.env.SITE_URL || process.env.URL || '').replace(/\/$/, '');

const routes = {
  index: P.index, posters: P.posters, photos: P.photos, order: P.order, wall: P.wall,
  about: P.about, faq: P.faq, contact: P.contactPage, thanks: P.thanks, privacy: P.privacy, terms: P.terms,
};

rmSync(out, { recursive: true, force: true });
mkdirSync(join(out, 'en'), { recursive: true });
cpSync(join(here, 'src/assets'), join(out, 'assets'), { recursive: true });

let count = 0;
for (const lang of ['bg', 'en']) {
  for (const [page, fn] of Object.entries(routes)) {
    const ctx = createContext(lang, page);
    const data = fn(ctx);
    const html = layout(ctx, { ...data, siteUrl });
    writeFileSync(join(out, lang === 'bg' ? '' : 'en', `${page}.html`), html);
    count++;
  }
}

// 404 is served for any missing path, so it uses root-absolute links.
{
  const ctx = createContext('bg', '404');
  ctx.root = '/';
  ctx.asset = (p) => `/assets/${p}`;
  ctx.href = (p, hash = '') => (p === 'index' ? '/' : `/${p}.html`) + hash;
  ctx.otherLangHref = '/en/';
  writeFileSync(join(out, '404.html'), layout(ctx, { ...P.notFound(ctx), siteUrl }));
  count++;
}

writeFileSync(join(out, 'robots.txt'), `User-agent: *\nAllow: /\n${siteUrl ? `Sitemap: ${siteUrl}/sitemap.xml\n` : ''}`);
if (siteUrl) {
  const pub = ['index', 'posters', 'photos', 'order', 'wall', 'about', 'faq', 'contact', 'privacy', 'terms'];
  const loc = (lang, p) => `${siteUrl}/${lang === 'bg' ? '' : 'en/'}${p === 'index' ? '' : `${p}.html`}`;
  const urls = pub.flatMap((p) => ['bg', 'en'].map((l) => `  <url><loc>${loc(l, p)}</loc>
    <xhtml:link rel="alternate" hreflang="bg" href="${loc('bg', p)}"/>
    <xhtml:link rel="alternate" hreflang="en" href="${loc('en', p)}"/>
  </url>`));
  writeFileSync(join(out, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${urls.join('\n')}
</urlset>
`);
}

if (!existsSync(join(out, 'assets/css/main.css'))) throw new Error('main.css missing');
console.log(`Built ${count} pages into dist/${siteUrl ? ` for ${siteUrl}` : ''}`);
