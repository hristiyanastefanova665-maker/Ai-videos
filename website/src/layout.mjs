import { contact } from './site.mjs';

export const esc = (s) => String(s)
  .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
  .replace(/"/g, '&quot;').replace(/'/g, '&#39;');

// Hand-drawn doodles from the caricature style. Decorative only.
export const doodle = {
  crown: (cls = '', style = '') => `<svg class="doodle ${cls}" style="${style}" viewBox="0 0 40 26" aria-hidden="true" focusable="false"><path d="M4 22 L8 8 L15 16 L20 4 L25 16 L32 8 L36 22 Z"/></svg>`,
  heart: (cls = '', style = '') => `<svg class="doodle ${cls}" style="${style}" viewBox="0 0 40 40" aria-hidden="true" focusable="false"><path d="M20 34 C6 24 2 16 8 10 C13 5 18 8 20 12 C22 8 27 5 32 10 C38 16 34 24 20 34 Z"/></svg>`,
  star: (cls = '', style = '') => `<svg class="doodle ${cls}" style="${style}" viewBox="0 0 40 40" aria-hidden="true" focusable="false"><path d="M20 2 C22 14 26 18 38 20 C26 22 22 26 20 38 C18 26 14 22 2 20 C14 18 18 14 20 2 Z"/></svg>`,
  arrow: (cls = '', style = '') => `<svg class="doodle ${cls}" style="${style}" viewBox="0 0 50 50" aria-hidden="true" focusable="false"><path d="M6 44 C8 26 18 14 40 10"/><path d="M30 4 L41 10 L33 19"/></svg>`,
  squiggle: (cls = '', style = '') => `<svg class="doodle ${cls}" style="${style}" viewBox="0 0 120 16" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M2 10 C14 2 22 14 34 8 C46 2 54 14 66 8 C78 2 86 14 98 8 C106 4 112 8 118 6"/></svg>`,
};

export function createContext(lang, page) {
  const root = lang === 'bg' ? '' : '../';
  const T = (bg, en) => (lang === 'bg' ? bg : en);
  const href = (p, hash = '') => (p === 'index' ? 'index.html' : `${p}.html`) + hash;
  const asset = (p) => `${root}assets/${p}`;
  const otherLangHref = lang === 'bg' ? `en/${href(page)}` : `../${href(page)}`;
  return { lang, page, root, T, href, asset, otherLangHref };
}

const navItems = [
  ['posters', 'Постери', 'Posters'],
  ['photos', 'Снимки 10×15', '10×15 prints'],
  ['wall', 'Стената', 'The Wall'],
  ['about', 'За мен', 'About'],
  ['faq', 'Въпроси', 'FAQ'],
  ['contact', 'Контакт', 'Contact'],
];

export function layout(ctx, { title, description, body, bodyClass = '', scripts = [], siteUrl = '' }) {
  const { lang, T, href, asset, otherLangHref, page } = ctx;
  const fullTitle = page === 'index' ? title : `${title} · Hristiyana Creative`;
  const pagePath = page === 'index' ? '' : `${page}.html`;
  const urlFor = (l) => siteUrl ? `${siteUrl}/${l === 'bg' ? '' : 'en/'}${pagePath}` : '';
  const alt = siteUrl && page !== '404' && page !== 'thanks'
    ? `<link rel="canonical" href="${urlFor(lang)}">
<link rel="alternate" hreflang="bg" href="${urlFor('bg')}">
<link rel="alternate" hreflang="en" href="${urlFor('en')}">
<link rel="alternate" hreflang="x-default" href="${urlFor('bg')}">
<meta property="og:url" content="${urlFor(lang)}">
<meta property="og:image" content="${siteUrl}/assets/img/og-image.jpg">` : '';
  const noindex = (page === 'thanks' || page === '404') ? '<meta name="robots" content="noindex">' : '';

  return `<!doctype html>
<html lang="${lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>${esc(fullTitle)}</title>
<script>document.documentElement.classList.add('js')</script>
<meta name="description" content="${esc(description)}">
<meta name="theme-color" content="#B77091">
${noindex}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hristiyana Creative">
<meta property="og:title" content="${esc(fullTitle)}">
<meta property="og:description" content="${esc(description)}">
<meta property="og:locale" content="${lang === 'bg' ? 'bg_BG' : 'en_GB'}">
${alt}
<link rel="icon" href="${asset('favicon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="${asset('apple-touch-icon.png')}">
<link rel="preload" href="${asset('fonts/dela-gothic-one-' + (lang === 'bg' ? 'cyrillic' : 'latin') + '-400-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="${asset('css/main.css')}">
</head>
<body class="${bodyClass}">
<a class="skip" href="#main">${T('Към съдържанието', 'Skip to content')}</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="${href('index')}" aria-label="Hristiyana Creative, ${T('начало', 'home')}">
      <b>HRISTIYANA</b><i>creative ♥</i>
    </a>
    <nav class="main-nav" id="main-nav" aria-label="${T('Основно меню', 'Main menu')}">
      <ul>
        ${navItems.map(([p, bg, en]) => `<li><a href="${href(p)}"${p === page ? ' aria-current="page"' : ''}>${T(bg, en)}</a></li>`).join('')}
      </ul>
      <a class="lang" href="${otherLangHref}" hreflang="${lang === 'bg' ? 'en' : 'bg'}" lang="${lang === 'bg' ? 'en' : 'bg'}">
        <span${lang === 'bg' ? ' class="on"' : ''}>BG</span> / <span${lang === 'en' ? ' class="on"' : ''}>EN</span>
        <span class="sr">${T('Switch to English', 'Превключи на български')}</span>
      </a>
    </nav>
    <a class="btn btn-sm header-cta" href="${href('order')}">${T('Поръчай', 'Order')}</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav">
      <span class="sr">${T('Меню', 'Menu')}</span><i></i><i></i>
    </button>
  </div>
</header>
<main id="main">
${body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <a class="logo" href="${href('index')}"><b>HRISTIYANA</b><i>creative ♥</i></a>
      <p>${T('Персонализирани постери и снимки, проектирани и опаковани на ръка в Карлово.', 'Personalised posters and photo prints, designed and packed by hand in Karlovo, Bulgaria.')}</p>
      <p class="hand">${T('Не просто постер ♥', 'Not just a poster ♥')}</p>
    </div>
    <nav aria-label="${T('Долно меню', 'Footer menu')}">
      <h2>${T('Разгледай', 'Explore')}</h2>
      <ul>
        <li><a href="${href('posters')}">${T('Постери', 'Posters')}</a></li>
        <li><a href="${href('photos')}">${T('Снимки 10×15', '10×15 prints')}</a></li>
        <li><a href="${href('order')}">${T('Поръчай постер', 'Order a poster')}</a></li>
        <li><a href="${href('wall')}">${T('Стената', 'The Wall')}</a></li>
        <li><a href="${href('faq')}">${T('Въпроси', 'FAQ')}</a></li>
      </ul>
    </nav>
    <div>
      <h2>${T('Контакт', 'Contact')}</h2>
      <ul class="contact-list">
        <li><a href="tel:${contact.phoneTel}">${contact.phoneDisplay}</a></li>
        <li><a href="mailto:${contact.email}">${contact.email}</a></li>
        <li><a href="${contact.instagram.url}" rel="noopener" target="_blank">Instagram ${contact.instagram.handle}</a></li>
        <li><a href="${contact.facebook.url}" rel="noopener" target="_blank">Facebook</a></li>
        <li>${contact.place[lang]}</li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <span>© ${new Date().getFullYear()} Hristiyana Creative</span>
    <span><a href="${href('privacy')}">${T('Поверителност', 'Privacy')}</a> · <a href="${href('terms')}">${T('Условия', 'Terms')}</a> · <a href="${otherLangHref}" lang="${lang === 'bg' ? 'en' : 'bg'}">${T('English', 'Български')}</a></span>
  </div>
</footer>
<script src="${asset('js/main.js')}" defer></script>
${scripts.map((s) => `<script src="${asset(s)}" defer></script>`).join('\n')}
</body>
</html>
`;
}
