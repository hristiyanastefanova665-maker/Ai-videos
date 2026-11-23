import { readFileSync } from 'node:fs';
import { contact, prices, money, categories, works } from './site.mjs';
import { esc, doodle } from './layout.mjs';

const sizes = JSON.parse(readFileSync(new URL('./sizes.json', import.meta.url)));
const catById = Object.fromEntries(categories.map((c) => [c.id, c]));

function img(ctx, file, alt, { cls = '', lazy = true, sizesAttr = '' } = {}) {
  const [w, h] = sizes[file] || [800, 1100];
  const path = file.startsWith('builder') || file.startsWith('avatar') || file.startsWith('logo') ? `img/${file}.webp` : `img/work/${file}.webp`;
  return `<img src="${ctx.asset(path)}" width="${w}" height="${h}" alt="${esc(alt)}"${cls ? ` class="${cls}"` : ''}${lazy ? ' loading="lazy" decoding="async"' : ' fetchpriority="high"'}${sizesAttr}>`;
}

const workTitle = (id, lang) => works.find((w) => w.id === id).t[lang];

/* ---------------------------------------------------------------- HOME */
export function index(ctx) {
  const { T, href, lang } = ctx;
  const wall = [
    ['caric-group', 'c1'], ['gochev-cls', 'c2'], ['girl-boss', 'c3'], ['bday-silvia', 'c4'],
  ];
  const steps = [
    [T('Избираш', 'Choose'), T('Вид постер, формат A4 или A3 и цвят на рамката.', 'A poster type, A4 or A3, and a frame colour.')],
    [T('Пращаш', 'Send'), T('Снимки и текст през формата за поръчка.', 'Photos and text through the order form.')],
    [T('Одобряваш', 'Approve'), T('Пращам ти дизайна във Viber. Печатам чак след като ти хареса.', 'I send you the design on Viber. I only print once you love it.')],
    [T('Получаваш', 'Receive'), T(`С рамка и опаковка, с Еконт до ${prices.deliveryDays} дни. Плащаш при получаване.`, `Framed and packed, with Econt in ${prices.deliveryDays} days. You pay on delivery.`)],
  ];
  const body = `
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 class="display">${T('НЕ ПРОСТО <span>ПОСТЕР.</span>', 'NOT JUST A <span>POSTER.</span>')}</h1>
      <p class="hero-note hand">${T('…а твоята история на стената ♥', '…it’s your story on the wall ♥')}</p>
      <p class="hero-lede">${T(
        `Карикатури, автопостери и любовни постери, проектирани специално за теб. Ти пращаш снимките, аз правя магията, а Еконт го носи до ${prices.deliveryDays} дни.`,
        `Caricatures, car posters and love posters, designed just for you. You send the photos, I make the magic, and Econt brings it in ${prices.deliveryDays} days.`)}</p>
      <div class="btn-row">
        <a class="btn" href="${href('order')}">${T('Направи своя', 'Make yours')} <span aria-hidden="true">→</span></a>
        <a class="btn btn-blue" href="${href('wall')}">${T('Виж стената', 'See the wall')}</a>
      </div>
    </div>
    <div class="wall" data-wall>
      <div class="sticker" aria-hidden="true"><small>${T('само', 'only')}</small><b>${money(prices.A4, lang)}</b><small>${T('с рамка!', 'framed!')}</small></div>
      ${wall.map(([id, c], i) => `<figure class="wall-card ${c}" data-drag>${img(ctx, id, workTitle(id, lang), { lazy: false })}</figure>`).join('')}
      ${doodle.crown('ink', 'left:30%;top:-3%;width:54px')}
      ${doodle.heart('cream', 'right:36%;top:30%;width:34px')}
      ${doodle.star('blue', 'left:0;top:58%;width:40px')}
      ${doodle.star('ink', 'right:1%;bottom:3%;width:46px')}
      ${doodle.arrow('ink', 'left:3%;bottom:11%;width:60px')}
      <span class="wall-note hand" aria-hidden="true">${T('това може да си ти!', 'this could be you!')}</span>
    </div>
  </div>
</section>

<div class="ticker" aria-hidden="true"><div>
  ${[0, 1].map(() => categories.map((c) => `<span>${esc(c.name[lang]).toUpperCase()} <em>✦</em></span>`).join('') + `<span>${T('СНИМКИ 10×15', '10×15 PRINTS')} <em>✦</em></span><span>${T('ДОСТАВКА С ЕКОНТ', 'ECONT DELIVERY')} <em>✦</em></span>`).join('')}
</div></div>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2 class="display-md">${T('Избери своя постер', 'Pick your poster')}</h2>
      <p>${T('Четири вида, една цена. Рамката и опаковката винаги са включени.', 'Four kinds, one price. The frame and packaging are always included.')}</p>
    </div>
    <div class="cat-grid">
      ${categories.map((c, i) => `
      <article class="cat-card" style="--tilt:${[-2, 1.5, -1, 2][i]}deg">
        <a class="cat-img" href="${href('posters', '#' + c.id)}" tabindex="-1" aria-hidden="true">${img(ctx, c.cover, '')}</a>
        <h3><a href="${href('posters', '#' + c.id)}">${esc(c.name[lang])}</a></h3>
        <p>${esc(c.short[lang])}</p>
        <a class="link" href="${href('order')}?type=${c.id}">${T('Поръчай', 'Order')} <span aria-hidden="true">→</span></a>
      </article>`).join('')}
    </div>
  </div>
</section>

<section class="section section-paper">
  <div class="wrap">
    <div class="section-head">
      <h2 class="display-md">${T('Как става', 'How it works')}</h2>
      <p>${T('Без регистрация, без онлайн плащане. Плащаш чак когато постерът е в ръцете ти.', 'No account, no online payment. You pay only when the poster is in your hands.')}</p>
    </div>
    <ol class="steps-grid">
      ${steps.map(([h, p], i) => `<li><span class="step-n">${i + 1}</span><h3>${h}</h3><p>${p}</p>${i === 2 ? doodle.heart('mauve draw', 'right:16px;top:14px;width:30px') : ''}</li>`).join('')}
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap teaser">
    <div class="teaser-copy">
      <p class="kicker">${T('Ново', 'New')}</p>
      <h2 class="display-md">${T('Автопостер на живо', 'Live car poster')}</h2>
      <p>${T('Попълни данните на колата си и гледай как постерът се появява, докато пишеш. Мощност, въртящ момент, максимална скорост: всичко на място.', 'Fill in your car’s details and watch the poster appear as you type. Power, torque, top speed: all in place.')}</p>
      <a class="btn" href="${href('order')}?type=car">${T('Пробвай', 'Try it')} <span aria-hidden="true">→</span></a>
      ${doodle.squiggle('blue draw', 'position:relative;display:block;width:180px;height:16px;margin-top:22px')}
    </div>
    <div class="teaser-poster">
      ${carPoster(ctx, { name: 'STEFANOVA', model: 'BMW 118d E87', year: '2005', engine: '2.0L I4 Diesel', power: '122 HP', torque: '240 Nm', zero: '10 s', top: '220 km/h', weight: '1800 kg' }, false)}
    </div>
  </div>
</section>

<section class="section section-ink">
  <div class="wrap">
    <div class="section-head">
      <h2 class="display-md">${T('Цени', 'Prices')}</h2>
      <p>${T('Доставка с Еконт по тарифа на куриера. Плащаш при получаване (наложен платеж).', 'Econt delivery at the courier’s rates. You pay on delivery (cash on delivery).')}</p>
    </div>
    <div class="price-grid">
      <div class="price-tag" style="--tilt:-2deg"><span class="fmt">A4</span><b>${money(prices.A4, lang)}</b><small>${T('с рамка и опаковка', 'frame and packaging included')}</small></div>
      <div class="price-tag" style="--tilt:1.5deg"><span class="fmt">A3</span><b>${money(prices.A3, lang)}</b><small>${T('с рамка и опаковка', 'frame and packaging included')}</small></div>
      <div class="price-tag alt" style="--tilt:-1deg"><span class="fmt">10×15</span><b>${money(prices.photo10x15, lang)}</b><small>${T(`на снимка, от ${prices.photoMin} броя`, `per photo, ${prices.photoMin} or more`)}</small></div>
    </div>
    <div class="btn-row center">
      <a class="btn" href="${href('order')}">${T('Поръчай постер', 'Order a poster')}</a>
      <a class="btn btn-ghost-light" href="${href('photos')}">${T('Поръчай снимки', 'Order prints')}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap about-teaser">
    <div class="avatar-wrap">${img(ctx, 'avatar', T('Илюстриран портрет на Християна', 'Illustrated portrait of Hristiyana'), { cls: 'avatar' })}${doodle.crown('ink', 'left:50%;top:-24px;width:60px;transform:translateX(-50%) rotate(-6deg)')}</div>
    <div>
      <p class="kicker">${T('Здрасти, аз съм Християна', 'Hi, I’m Hristiyana')}</p>
      <blockquote class="quote">${T('„Видях автопостери онлайн, които изглеждаха ужасно, и си казах: мога да ги направя 1000 пъти по-хубави.“', '“I saw car posters online that looked awful and thought: I can make these 1000 times better.”')}</blockquote>
      <p>${T('Сама проектирам, печатам и опаковам всяка поръчка. Всеки постер минава през моите ръце, затова всеки е различен.', 'I design, print and pack every order myself. Every poster goes through my hands, so no two are the same.')}</p>
      <a class="link" href="${href('about')}">${T('Цялата история', 'The whole story')} <span aria-hidden="true">→</span></a>
    </div>
  </div>
</section>

<section class="section cta-band">
  <div class="wrap cta-inner">
    <h2 class="display-md">${T('Имаш идея? <span>Да я сложим на стената.</span>', 'Got an idea? <span>Let’s put it on the wall.</span>')}</h2>
    <div class="btn-row">
      <a class="btn" href="${href('order')}">${T('Започни поръчка', 'Start an order')}</a>
      <a class="btn btn-blue" href="${contact.instagram.url}" rel="noopener" target="_blank">Instagram ${contact.instagram.handle}</a>
    </div>
    ${doodle.star('cream', 'right:6%;top:18%;width:48px')}${doodle.heart('ink', 'left:5%;bottom:18%;width:40px')}
  </div>
</section>`;
  return {
    title: T('Hristiyana Creative · Персонализирани постери, карикатури и автопостери', 'Hristiyana Creative · Personalised posters, caricatures and car posters'),
    description: T(`Персонализирани карикатури, автопостери и любовни постери с рамка от ${money(prices.A4, 'bg')}. Снимки 10×15. Доставка с Еконт, плащане при получаване.`, `Personalised caricatures, car posters and love posters, framed, from ${money(prices.A4, 'en')}. 10×15 photo prints. Econt delivery, cash on delivery.`),
    body, bodyClass: 'home',
  };
}

export function carPoster(ctx, d, live) {
  const { asset, T } = ctx;
  const id = (k) => (live ? ` id="p-${k}"` : '');
  return `<div class="cposter"${live ? ' id="poster" aria-live="polite"' : ''} role="img" aria-label="${T('Преглед на автопостер', 'Car poster preview')}">
  <div class="cp-brand">Hristiyana<small>CREATIVE</small></div>
  <div class="cp-name"${id('name')}>${esc(d.name)}</div>
  <img class="cp-car"${live ? ' id="p-photo"' : ''} src="${asset('img/builder-car.webp')}" width="659" height="470" alt="" loading="lazy">
  <div class="cp-specs">
    <div class="yr">${T('ГОДИНА', 'YEAR')}<b${id('year')}>${esc(d.year)}</b></div>
    <div>${T('ДВИГАТЕЛ', 'ENGINE')} <b${id('engine')}>${esc(d.engine)}</b>${T('МОЩНОСТ', 'POWER')} <b${id('power')}>${esc(d.power)}</b>${T('ТЕГЛО', 'WEIGHT')} <b${id('weight')}>${esc(d.weight)}</b></div>
    <div>${T('ВЪРТЯЩ МОМЕНТ', 'TORQUE')} <b${id('torque')}>${esc(d.torque)}</b>0–100 <b${id('zero')}>${esc(d.zero)}</b>${T('МАКС. СКОРОСТ', 'TOP SPEED')} <b${id('top')}>${esc(d.top)}</b></div>
    <div class="cp-foot"><span${id('model')}>${esc(d.model)}</span><span>DRIVEN DIFFERENTLY</span></div>
  </div>
</div>`;
}

/* ---------------------------------------------------------------- POSTERS */
export function posters(ctx) {
  const { T, href, lang } = ctx;
  const body = `
<section class="page-hero">
  <div class="wrap">
    <h1 class="display-lg">${T('Постери', 'Posters')}</h1>
    <p class="lede">${T(`Всеки постер е проектиран от нулата за теб. A4 за ${money(prices.A4, 'bg')} или A3 за ${money(prices.A3, 'bg')}, с черна или бяла рамка и опаковка.`, `Every poster is designed from scratch for you. A4 for ${money(prices.A4, 'en')} or A3 for ${money(prices.A3, 'en')}, with a black or white frame and packaging.`)}</p>
    <nav class="chips" aria-label="${T('Категории', 'Categories')}">
      ${categories.map((c) => `<a class="chip" href="#${c.id}">${esc(c.name[lang])}</a>`).join('')}
    </nav>
  </div>
</section>
${categories.map((c, i) => {
  const list = works.filter((w) => w.cat === c.id);
  return `
<section class="section cat-section${i % 2 ? ' section-paper' : ''}" id="${c.id}">
  <div class="wrap cat-layout">
    <div class="cat-info">
      <h2 class="display-md">${esc(c.name[lang])}</h2>
      <p>${esc(c.long[lang])}</p>
      <h3>${T('Какво ми трябва от теб', 'What I need from you')}</h3>
      <ul class="tick-list">${c.send[lang].map((s) => `<li>${esc(s)}</li>`).join('')}</ul>
      <p class="price-line"><b>A4 ${money(prices.A4, lang)}</b> · <b>A3 ${money(prices.A3, lang)}</b> · ${T('рамка включена', 'frame included')}</p>
      <a class="btn" href="${href('order')}?type=${c.id}">${T('Поръчай', 'Order')} ${esc(c.name[lang].toLowerCase())} <span aria-hidden="true">→</span></a>
    </div>
    <div class="taped-grid">
      ${list.map((w, j) => `<button class="taped" type="button" data-lightbox="${w.id}" data-title="${esc(w.t[lang])}" style="--tilt:${[-2.5, 2, -1, 3, -2][j % 5]}deg">${img(ctx, w.id, w.t[lang])}<span class="sr">${T('Увеличи', 'Enlarge')}</span></button>`).join('')}
    </div>
  </div>
</section>`;
}).join('')}
${lightbox(ctx)}`;
  return {
    title: T('Постери', 'Posters'),
    description: T('Карикатури, автопостери, любовни постери, портрети и още. Персонализирани постери A4 и A3 с рамка.', 'Caricatures, car posters, love posters, portraits and more. Personalised A4 and A3 posters, framed.'),
    body,
  };
}

function lightbox(ctx) {
  const { T } = ctx;
  return `<dialog class="lightbox" id="lightbox" aria-label="${T('Увеличен постер', 'Enlarged poster')}">
  <button class="lb-close" type="button" data-close aria-label="${T('Затвори', 'Close')}">×</button>
  <img id="lb-img" src="data:," alt="" width="900" height="1274">
  <p id="lb-title"></p>
</dialog>`;
}

/* ---------------------------------------------------------------- WALL */
export function wall(ctx) {
  const { T, lang, href } = ctx;
  const body = `
<section class="page-hero">
  <div class="wrap">
    <h1 class="display-lg">${T('Стената', 'The Wall')}</h1>
    <p class="lede">${T('Истински поръчки на истински хора. Цъкни на постер, за да го видиш в рамката.', 'Real orders for real people. Tap a poster to see it in its frame.')}</p>
    <div class="chips" role="group" aria-label="${T('Филтър', 'Filter')}">
      <button class="chip" type="button" data-filter="all" aria-pressed="true">${T('Всички', 'All')} <small>${works.length}</small></button>
      ${categories.map((c) => `<button class="chip" type="button" data-filter="${c.id}" aria-pressed="false">${esc(c.name[lang])} <small>${works.filter((w) => w.cat === c.id).length}</small></button>`).join('')}
    </div>
  </div>
</section>
<section class="section wall-section">
  <div class="wrap">
    <ul class="wall-grid" id="wall-grid">
      ${works.map((w, j) => `<li data-cat="${w.cat}"><button class="taped" type="button" data-lightbox="${w.id}" data-title="${esc(w.t[lang])}" style="--tilt:${[-2.5, 2, -1, 3, -2, 1][j % 6]}deg">${img(ctx, w.id, w.t[lang])}</button><span class="wall-caption">${esc(w.t[lang])}<small>${esc(catById[w.cat].name[lang])}</small></span></li>`).join('')}
    </ul>
    <div class="btn-row center"><a class="btn" href="${href('order')}">${T('Искам и аз', 'I want one too')} <span aria-hidden="true">→</span></a></div>
  </div>
</section>
${lightbox(ctx)}`;
  return {
    title: T('Стената · портфолио', 'The Wall · portfolio'),
    description: T('Портфолио с истински поръчки: карикатури, автопостери, любовни постери и портрети от Hristiyana Creative.', 'Portfolio of real orders: caricatures, car posters, love posters and portraits by Hristiyana Creative.'),
    body,
  };
}

/* ---------------------------------------------------------------- ORDER */
function contactFields(ctx, formId) {
  const { T, href } = ctx;
  const f = (n) => `${formId}-${n}`;
  return `
  <div class="field-grid">
    <div class="field"><label for="${f('name')}">${T('Име и фамилия', 'Full name')} <span class="req" aria-hidden="true">*</span></label><input id="${f('name')}" name="name" autocomplete="name" required maxlength="80"></div>
    <div class="field"><label for="${f('phone')}">${T('Телефон (Viber)', 'Phone (Viber)')} <span class="req" aria-hidden="true">*</span></label><input id="${f('phone')}" name="phone" type="tel" autocomplete="tel" inputmode="tel" required maxlength="20" placeholder="08X XXX XXXX" aria-describedby="${f('phone-hint')}"><small id="${f('phone-hint')}" class="hint">${T('На него ще ти пратя дизайна за одобрение.', 'I will send the design here for your approval.')}</small></div>
    <div class="field"><label for="${f('email')}">${T('Имейл (по желание)', 'Email (optional)')}</label><input id="${f('email')}" name="email" type="email" autocomplete="email" maxlength="120"></div>
    <div class="field"><label for="${f('city')}">${T('Град', 'Town or city')} <span class="req" aria-hidden="true">*</span></label><input id="${f('city')}" name="city" autocomplete="address-level2" required maxlength="60"></div>
    <div class="field full"><label for="${f('econt')}">${T('Офис на Еконт или адрес за доставка', 'Econt office or delivery address')} <span class="req" aria-hidden="true">*</span></label><input id="${f('econt')}" name="econt" required maxlength="160" placeholder="${T('напр. Еконт Карлово, ул. …', 'e.g. Econt Karlovo office')}"></div>
    <div class="field full"><label for="${f('notes')}">${T('Бележки (по желание)', 'Notes (optional)')}</label><textarea id="${f('notes')}" name="notes" rows="3" maxlength="1000"></textarea></div>
    <div class="field full check"><input id="${f('consent')}" name="consent" type="checkbox" value="yes" required><label for="${f('consent')}">${T(`Съгласен/на съм данните и снимките ми да се използват за изпълнение на поръчката, както е описано в <a href="${href('privacy')}" target="_blank">политиката за поверителност</a>.`, `I agree that my details and photos are used to fulfil my order, as described in the <a href="${href('privacy')}" target="_blank">privacy policy</a>.`)}</label></div>
    <p class="hidden-field" aria-hidden="true"><label>Leave empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
  </div>`;
}

export function order(ctx) {
  const { T, lang } = ctx;
  const car = { name: 'STEFANOVA', model: 'BMW 118d E87', year: '2005', engine: '2.0L I4 Diesel', power: '122 HP', torque: '240 Nm', zero: '10 s', top: '220 km/h', weight: '1800 kg' };
  const carField = (k, bg, en, ph, max = 24) => `<div class="field"><label for="o-car-${k}">${T(bg, en)}</label><input id="o-car-${k}" name="car_${k}" maxlength="${max}" placeholder="${esc(ph)}" data-car="${k}"></div>`;
  const body = `
<section class="page-hero calm">
  <div class="wrap">
    <h1 class="display-lg">${T('Поръчай постер', 'Order a poster')}</h1>
    <p class="lede">${T('Четири кратки стъпки. Плащаш чак при получаване, а преди печат ще видиш дизайна във Viber.', 'Four short steps. You pay only on delivery, and you will see the design on Viber before it is printed.')}</p>
  </div>
</section>
<section class="section calm order-section">
  <div class="wrap">
    <noscript><p class="notice">${T('За да качиш снимки, включи JavaScript или ми пиши директно в Instagram.', 'To upload photos, please enable JavaScript or message me on Instagram.')}</p></noscript>
    <ol class="progress" id="progress" aria-label="${T('Стъпки', 'Steps')}">
      <li data-p="1" aria-current="step">${T('Вид', 'Type')}</li><li data-p="2">${T('Формат', 'Format')}</li><li data-p="3">${T('Детайли', 'Details')}</li><li data-p="4">${T('Доставка', 'Delivery')}</li>
    </ol>
    <form class="order-form" id="order-form" name="poster-order" method="POST" action="${ctx.href('thanks')}" data-netlify="true" netlify-honeypot="bot-field" enctype="multipart/form-data" novalidate data-kind="poster">
      <input type="hidden" name="form-name" value="poster-order">
      <input type="hidden" name="lang" value="${lang}">
      <input type="hidden" name="price" id="o-price-field" value="${prices.A3}">
      ${[1, 2, 3, 4, 5, 6].map((n) => `<input type="file" name="photo${n}" hidden tabindex="-1" aria-hidden="true">`).join('')}

      <fieldset class="step" data-step="1">
        <legend>${T('1. Какъв постер искаш?', '1. What kind of poster?')}</legend>
        <div class="type-grid">
          ${categories.map((c, i) => `
          <label class="type-card">
            <input type="radio" name="type" value="${c.id}" ${i === 0 ? 'required' : ''}>
            <span class="type-img">${img(ctx, c.cover, '')}</span>
            <span class="type-name">${esc(c.name[lang])}</span>
            <span class="type-desc">${esc(c.short[lang])}</span>
          </label>`).join('')}
        </div>
      </fieldset>

      <fieldset class="step" data-step="2">
        <legend>${T('2. Формат и рамка', '2. Size and frame')}</legend>
        <div class="choice-row" role="radiogroup" aria-label="${T('Формат', 'Size')}">
          <label class="choice"><input type="radio" name="format" value="A4" data-price="${prices.A4}"><span><b>A4</b>21 × 29,7 cm<em>${money(prices.A4, lang)}</em></span></label>
          <label class="choice"><input type="radio" name="format" value="A3" data-price="${prices.A3}" checked><span><b>A3</b>29,7 × 42 cm<em>${money(prices.A3, lang)}</em></span></label>
        </div>
        <div class="choice-row" role="radiogroup" aria-label="${T('Рамка', 'Frame')}">
          <label class="choice frame-black"><input type="radio" name="frame" value="black" checked><span><i class="swatch"></i><b>${T('Черна рамка', 'Black frame')}</b></span></label>
          <label class="choice frame-white"><input type="radio" name="frame" value="white"><span><i class="swatch"></i><b>${T('Бяла рамка', 'White frame')}</b></span></label>
        </div>
        <p class="hint">${T('Рамката, дизайнът и опаковката са включени в цената.', 'The frame, design and packaging are included in the price.')}</p>
      </fieldset>

      <fieldset class="step" data-step="3">
        <legend>${T('3. Снимки и детайли', '3. Photos and details')}</legend>
        <div class="details-layout">
          <div class="details-fields">
            <div class="field full">
              <span class="label" id="o-photos-label">${T('Снимки', 'Photos')} <span class="req" aria-hidden="true">*</span></span>
              <div class="dropzone" data-dropzone data-max="6">
                <input id="o-photos" type="file" accept="image/*" multiple aria-labelledby="o-photos-label" aria-describedby="o-photos-hint">
                <label for="o-photos"><b>${T('Избери снимки', 'Choose photos')}</b> ${T('или ги пусни тук', 'or drop them here')}</label>
                <small id="o-photos-hint">${T('До 6 снимки. Колкото по-ясни, толкова по-добре.', 'Up to 6 photos. The clearer, the better.')}</small>
              </div>
              <ul class="thumbs" data-thumbs></ul>
            </div>

            <div class="type-fields" data-for="caricature">
              <div class="field"><label for="o-people">${T('Брой хора на постера', 'Number of people')}</label><input id="o-people" name="people" type="number" min="1" max="30" inputmode="numeric"></div>
            </div>

            <div class="type-fields" data-for="car">
              <p class="hint">${T('Попълни данните и гледай прегледа. Празните полета просто няма да се покажат.', 'Fill in the details and watch the preview. Empty fields simply won’t be shown.')}</p>
              <div class="field-grid">
                ${carField('name', 'Име на постера', 'Name on poster', car.name, 22)}
                ${carField('model', 'Марка и модел', 'Make & model', car.model, 26)}
                ${carField('year', 'Година', 'Year', car.year, 12)}
                ${carField('engine', 'Двигател', 'Engine', car.engine)}
                ${carField('power', 'Мощност', 'Power', car.power, 12)}
                ${carField('torque', 'Въртящ момент', 'Torque', car.torque, 12)}
                ${carField('zero', '0–100 km/h', '0–100 km/h', car.zero, 12)}
                ${carField('top', 'Макс. скорост', 'Top speed', car.top, 12)}
                ${carField('weight', 'Тегло', 'Weight', car.weight, 12)}
              </div>
            </div>

            <div class="type-fields" data-for="love">
              <div class="field-grid">
                <div class="field"><label for="o-love-names">${T('Имена', 'Names')}</label><input id="o-love-names" name="love_names" maxlength="80"></div>
                <div class="field"><label for="o-love-date">${T('Дата (по желание)', 'Date (optional)')}</label><input id="o-love-date" name="love_date" maxlength="40"></div>
              </div>
            </div>

            <div class="field full"><label for="o-text">${T('Текст на постера (по желание)', 'Text on the poster (optional)')}</label><textarea id="o-text" name="poster_text" rows="3" maxlength="600"></textarea></div>
            <div class="field full"><label for="o-wishes">${T('Идея, стил, цветове', 'Idea, style, colours')}</label><textarea id="o-wishes" name="wishes" rows="3" maxlength="1500" placeholder="${T('Разкажи ми какво си представяш…', 'Tell me what you have in mind…')}"></textarea></div>
          </div>
          <aside class="type-fields live-preview" data-for="car" aria-label="${T('Преглед', 'Preview')}">
            ${carPoster(ctx, car, true)}
            <small id="p-caption">${T('Преглед на живо · A3 · черна рамка', 'Live preview · A3 · black frame')}</small>
            <small class="hint">${T('Прегледът е ориентир. Финалния дизайн ще получиш във Viber.', 'The preview is a guide. You will get the final design on Viber.')}</small>
          </aside>
        </div>
      </fieldset>

      <fieldset class="step" data-step="4">
        <legend>${T('4. Доставка и контакт', '4. Delivery and contact')}</legend>
        ${contactFields(ctx, 'o')}
        <div class="summary" id="o-summary" aria-live="polite">
          <div><span>${T('Постер', 'Poster')}</span><b id="s-type">–</b></div>
          <div><span>${T('Формат и рамка', 'Size and frame')}</span><b id="s-format">–</b></div>
          <div><span>${T('Снимки', 'Photos')}</span><b id="s-photos">0</b></div>
          <div class="total"><span>${T('Общо', 'Total')}</span><b id="s-total">${money(prices.A3, lang)}</b></div>
          <p class="hint">${T('+ доставка с Еконт по тарифа, плаща се при получаване.', '+ Econt delivery at their rates, paid on delivery.')}</p>
        </div>
      </fieldset>

      <p class="form-error" id="o-error" role="alert" hidden></p>
      <div class="step-nav">
        <button class="btn btn-ghost" type="button" data-prev hidden>${T('← Назад', '← Back')}</button>
        <button class="btn" type="button" data-next>${T('Напред →', 'Next →')}</button>
        <button class="btn" type="submit" data-submit hidden>${T('Изпрати поръчката', 'Send my order')}</button>
      </div>
    </form>
  </div>
</section>`;
  return {
    title: T('Поръчай постер', 'Order a poster'),
    description: T('Поръчай персонализиран постер в 4 стъпки. A4 или A3 с рамка, доставка с Еконт, плащане при получаване.', 'Order a personalised poster in 4 steps. A4 or A3 framed, Econt delivery, cash on delivery.'),
    body, bodyClass: 'calm-page', scripts: ['js/config.js', 'js/order.js'],
  };
}

/* ---------------------------------------------------------------- PHOTOS */
export function photos(ctx) {
  const { T, lang } = ctx;
  const body = `
<section class="page-hero calm">
  <div class="wrap">
    <h1 class="display-lg">${T('Снимки 10×15', '10×15 photo prints')}</h1>
    <p class="lede">${T(`${money(prices.photo10x15, 'bg')} на снимка, минимум ${prices.photoMin} броя. Качи снимките, виж цената веднага и ги получи с Еконт.`, `${money(prices.photo10x15, 'en')} per photo, minimum ${prices.photoMin}. Upload your photos, see the price straight away and get them with Econt.`)}</p>
  </div>
</section>
<section class="section calm order-section">
  <div class="wrap">
    <form class="order-form" id="photo-form" name="photo-order" method="POST" action="${ctx.href('thanks')}" data-netlify="true" netlify-honeypot="bot-field" enctype="multipart/form-data" novalidate data-kind="photos">
      <input type="hidden" name="form-name" value="photo-order">
      <input type="hidden" name="lang" value="${lang}">
      <input type="hidden" name="count" id="p-count-field" value="0">
      <input type="hidden" name="price" id="p-price-field" value="0">
      <fieldset class="step is-open">
        <legend>${T('1. Качи снимките', '1. Upload your photos')}</legend>
        <div class="dropzone big" data-dropzone data-max="300">
          <input id="p-photos" type="file" accept="image/*" multiple aria-describedby="p-photos-hint">
          <label for="p-photos"><b>${T('Избери снимки', 'Choose photos')}</b> ${T('или ги пусни тук', 'or drop them here')}</label>
          <small id="p-photos-hint">${T('Можеш да избереш много наведнъж.', 'You can pick many at once.')}</small>
        </div>
        <ul class="thumbs small" data-thumbs></ul>
        <div class="counter" aria-live="polite">
          <div><span>${T('Снимки', 'Photos')}</span><b id="pc-count">0</b></div>
          <div><span>${T('Цена', 'Price')}</span><b id="pc-total">${money(0, lang)}</b></div>
          <p id="pc-min" class="hint">${T(`Минимум ${prices.photoMin} снимки.`, `Minimum ${prices.photoMin} photos.`)}</p>
        </div>
      </fieldset>
      <fieldset class="step is-open">
        <legend>${T('2. Доставка и контакт', '2. Delivery and contact')}</legend>
        ${contactFields(ctx, 'p')}
      </fieldset>
      <p class="form-error" id="p-error" role="alert" hidden></p>
      <div class="step-nav"><button class="btn" type="submit" data-submit>${T('Изпрати поръчката', 'Send my order')}</button></div>
    </form>
  </div>
</section>`;
  return {
    title: T('Снимки 10×15', '10×15 photo prints'),
    description: T(`Печат на снимки 10×15 за ${money(prices.photo10x15, 'bg')} на брой, минимум ${prices.photoMin}. Доставка с Еконт, плащане при получаване.`, `10×15 photo prints for ${money(prices.photo10x15, 'en')} each, minimum ${prices.photoMin}. Econt delivery, cash on delivery.`),
    body, bodyClass: 'calm-page', scripts: ['js/config.js', 'js/order.js'],
  };
}

/* ---------------------------------------------------------------- ABOUT */
export function about(ctx) {
  const { T, href } = ctx;
  const body = `
<section class="page-hero">
  <div class="wrap about-hero">
    <div>
      <h1 class="display-lg">${T('Здрасти, аз съм Християна.', 'Hi, I’m Hristiyana.')}</h1>
      <p class="lede">${T('Човекът зад всеки постер на тази стена.', 'The person behind every poster on this wall.')}</p>
    </div>
    <div class="avatar-wrap">${img(ctx, 'avatar', T('Илюстриран портрет на Християна', 'Illustrated portrait of Hristiyana'), { cls: 'avatar', lazy: false })}${doodle.crown('ink', 'left:50%;top:-26px;width:64px;transform:translateX(-50%) rotate(-6deg)')}${doodle.star('blue', 'right:-8px;bottom:12px;width:40px')}</div>
  </div>
</section>
<section class="section">
  <div class="wrap prose">
    <p>${T('Hristiyana Creative започна от любовта ми към графичния дизайн и към подаръците, които казват нещо лично. Това, което беше хоби, постепенно стана нещо много повече.', 'Hristiyana Creative started from my love of graphic design and of gifts that say something personal. What began as a hobby slowly became much more.')}</p>
    <blockquote class="quote">${T('„Видях автопостери онлайн, които изглеждаха ужасно, и си казах: мога да ги направя 1000 пъти по-хубави.“', '“I saw car posters online that looked awful and thought: I can make these 1000 times better.”')}</blockquote>
    <p>${T('Днес правя карикатури, автопостери, любовни постери, портрети и печатам снимки. Работя сама: проектирам, говоря с клиентите, печатам и опаковам всяка поръчка в Карлово.', 'Today I make caricatures, car posters, love posters and portraits, and I print photos. I work alone: I design, talk to customers, print and pack every order in Karlovo.')}</p>
    <p>${T('Използвам и дигитални инструменти и AI, за да откривам нови идеи, но всеки детайл минава през моите ръце и очи.', 'I also use digital tools and AI to explore new ideas, but every detail passes through my own hands and eyes.')}</p>
    <h2 class="display-sm">${T('Как работя', 'How I work')}</h2>
    <ul class="tick-list">
      <li>${T('Всеки постер е проектиран от нулата за конкретния човек.', 'Every poster is designed from scratch for one specific person.')}</li>
      <li>${T('Преди печат ти пращам дизайна във Viber.', 'Before printing I send you the design on Viber.')}</li>
      <li>${T('Рамката и опаковката са включени, а плащаш при получаване.', 'The frame and packaging are included, and you pay on delivery.')}</li>
    </ul>
    <div class="btn-row"><a class="btn" href="${href('order')}">${T('Поръчай постер', 'Order a poster')}</a><a class="btn btn-ghost" href="${href('wall')}">${T('Виж стената', 'See the wall')}</a></div>
  </div>
</section>`;
  return {
    title: T('За мен', 'About'),
    description: T('Християна от Карлово: дизайнерът зад Hristiyana Creative. Всеки постер е проектиран, отпечатан и опакован на ръка.', 'Hristiyana from Karlovo: the designer behind Hristiyana Creative. Every poster is designed, printed and packed by hand.'),
    body,
  };
}

/* ---------------------------------------------------------------- FAQ */
export function faq(ctx) {
  const { T, href, lang } = ctx;
  const qa = [
    [T('Колко струва един постер?', 'How much is a poster?'), T(`A4 е ${money(prices.A4, 'bg')}, A3 е ${money(prices.A3, 'bg')}. В цената са рамката, дизайнът и опаковката. Доставката се плаща отделно.`, `A4 is ${money(prices.A4, 'en')} and A3 is ${money(prices.A3, 'en')}. The frame, design and packaging are included. Delivery is paid separately.`)],
    [T('Различна ли е цената за карикатура, автопостер или любовен постер?', 'Is the price different for caricatures, car posters or love posters?'), T('Не. Цената зависи само от формата: A4 или A3.', 'No. The price only depends on the size: A4 or A3.')],
    [T('Включена ли е рамката?', 'Is the frame included?'), T('Да. Избираш черна или бяла рамка.', 'Yes. You choose a black or white frame.')],
    [T('Ще видя ли дизайна преди печат?', 'Will I see the design before it is printed?'), T('Да. Пращам ти го във Viber на номера, който си посочил/а във формата.', 'Yes. I send it to you on Viber, to the number you gave in the form.')],
    [T('Как плащам?', 'How do I pay?'), T('С наложен платеж: плащаш на куриера, когато получиш пратката.', 'Cash on delivery: you pay the courier when you receive the parcel.')],
    [T('Как се доставя и за колко време?', 'How is it delivered and how long does it take?'), T(`С Еконт, до офис или адрес. Поръчката пристига за ${prices.deliveryDays} дни.`, `With Econt, to an office or an address. Your order arrives in ${prices.deliveryDays} days.`)],
    [T('Колко струват снимките 10×15?', 'How much are 10×15 prints?'), T(`${money(prices.photo10x15, 'bg')} на снимка, минимум ${prices.photoMin} броя.`, `${money(prices.photo10x15, 'en')} per photo, minimum ${prices.photoMin}.`)],
  ];
  const steps = [
    [T('Поръчваш', 'You order'), T('Попълваш формата и качваш снимките.', 'Fill in the form and upload your photos.')],
    [T('Проектирам', 'I design'), T('Правя дизайна специално за теб.', 'I create the design just for you.')],
    [T('Одобряваш', 'You approve'), T('Получаваш го във Viber и казваш „да“.', 'You get it on Viber and say yes.')],
    [T('Печатам и пращам', 'I print and ship'), T('С рамка и опаковка, с Еконт.', 'Framed and packed, with Econt.')],
  ];
  const body = `
<section class="page-hero">
  <div class="wrap">
    <h1 class="display-lg">${T('Как става & въпроси', 'How it works & FAQ')}</h1>
    <p class="lede">${T('Всичко важно на едно място. Не намираш отговор? Пиши ми.', 'Everything important in one place. Can’t find an answer? Message me.')}</p>
  </div>
</section>
<section class="section section-paper">
  <div class="wrap">
    <ol class="steps-grid">${steps.map(([h, p], i) => `<li><span class="step-n">${i + 1}</span><h2 class="h3">${h}</h2><p>${p}</p></li>`).join('')}</ol>
  </div>
</section>
<section class="section">
  <div class="wrap faq-list">
    ${qa.map(([q, a], i) => `<details${i === 0 ? ' open' : ''}><summary>${q}</summary><p>${a}</p></details>`).join('')}
    <div class="btn-row"><a class="btn" href="${href('order')}">${T('Поръчай постер', 'Order a poster')}</a><a class="btn btn-ghost" href="${href('contact')}">${T('Имам друг въпрос', 'I have another question')}</a></div>
  </div>
</section>`;
  return {
    title: T('Как става & въпроси', 'How it works & FAQ'),
    description: T('Цени, рамки, доставка с Еконт, наложен платеж и одобрение на дизайна във Viber. Отговори на често задавани въпроси.', 'Prices, frames, Econt delivery, cash on delivery and design approval on Viber. Answers to common questions.'),
    body,
  };
}

/* ---------------------------------------------------------------- CONTACT */
export function contactPage(ctx) {
  const { T, href, lang } = ctx;
  const body = `
<section class="page-hero">
  <div class="wrap">
    <h1 class="display-lg">${T('Пиши ми', 'Say hi')}</h1>
    <p class="lede">${T('За поръчка най-бързо е през формата. За всичко друго съм тук.', 'For orders, the form is the quickest way. For anything else, I’m here.')}</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact-grid">
    <a class="contact-card" href="tel:${contact.phoneTel}" style="--tilt:-1.5deg"><span>${T('Телефон', 'Phone')}</span><b>${contact.phoneDisplay}</b></a>
    <a class="contact-card" href="mailto:${contact.email}" style="--tilt:1deg"><span>${T('Имейл', 'Email')}</span><b class="break">${contact.email}</b></a>
    <a class="contact-card blue" href="${contact.instagram.url}" rel="noopener" target="_blank" style="--tilt:1.5deg"><span>Instagram</span><b>${contact.instagram.handle}</b></a>
    <a class="contact-card" href="${contact.instagramPersonal.url}" rel="noopener" target="_blank" style="--tilt:-1deg"><span>Instagram</span><b>${contact.instagramPersonal.handle}</b></a>
    <a class="contact-card" href="${contact.facebook.url}" rel="noopener" target="_blank" style="--tilt:2deg"><span>Facebook</span><b>Hristiyana Creative</b></a>
    <div class="contact-card ink" style="--tilt:-2deg"><span>${T('Къде съм', 'Where I am')}</span><b>${contact.place[lang]}</b></div>
  </div>
  <div class="wrap btn-row center"><a class="btn" href="${href('order')}">${T('Към поръчката', 'Go to the order form')} <span aria-hidden="true">→</span></a></div>
</section>`;
  return {
    title: T('Контакт', 'Contact'),
    description: T('Телефон, имейл, Instagram и Facebook на Hristiyana Creative, Карлово.', 'Phone, email, Instagram and Facebook for Hristiyana Creative, Karlovo.'),
    body,
  };
}

/* ---------------------------------------------------------------- THANKS */
export function thanks(ctx) {
  const { T, href } = ctx;
  const body = `
<section class="page-hero thanks">
  <div class="wrap">
    <p class="notice" id="demo-notice" hidden>${T('Демо режим: този сайт още не е свързан с пощата, затова поръчката не е изпратена.', 'Demo mode: this site is not connected to the inbox yet, so the order was not sent.')}</p>
    <p class="notice" id="viber-notice" hidden>${T(`Важно: прати ми снимките във Viber на ${contact.phoneDisplay}, за да ги отпечатам.`, `Important: send me the photos on Viber at ${contact.phoneDisplay} so I can print them.`)}</p>
    <h1 class="display-lg">${T('Благодаря! ♥', 'Thank you! ♥')}</h1>
    <p class="lede">${T('Поръчката ти е при мен. Скоро ще ти пиша във Viber с дизайна за одобрение.', 'Your order is with me. I will message you on Viber soon with the design for approval.')}</p>
    <div class="btn-row"><a class="btn" href="${href('order')}">${T('Поръчай още един постер', 'Order another poster')}</a><a class="btn btn-blue" href="${href('index')}">${T('Към началото', 'Back to home')}</a></div>
    ${doodle.heart('ink', 'right:10%;top:10%;width:60px')}${doodle.star('cream', 'right:24%;bottom:12%;width:44px')}
  </div>
</section>`;
  return { title: T('Благодаря', 'Thank you'), description: T('Поръчката е получена.', 'Order received.'), body, bodyClass: 'home' };
}

/* ---------------------------------------------------------------- LEGAL */
export function privacy(ctx) {
  const { T } = ctx;
  const body = `
<section class="page-hero calm"><div class="wrap"><h1 class="display-lg">${T('Поверителност', 'Privacy')}</h1><p class="lede">${T('Какви данни събирам и защо.', 'What data I collect and why.')}</p></div></section>
<section class="section calm"><div class="wrap prose">
  <h2 class="display-sm">${T('Какви данни', 'What data')}</h2>
  <p>${T('Когато поръчаш, събирам: име, телефон, имейл (ако го дадеш), град и офис или адрес на Еконт, снимките и текстовете за постера и бележките ти.', 'When you order, I collect: your name, phone, email (if you give it), town and Econt office or address, the photos and text for your poster, and your notes.')}</p>
  <h2 class="display-sm">${T('За какво', 'What for')}</h2>
  <p>${T('Само за да направя и доставя поръчката ти: да проектирам постера, да ти го пратя за одобрение във Viber и да изпратя пратката с Еконт.', 'Only to make and deliver your order: to design the poster, send it to you for approval on Viber, and ship the parcel with Econt.')}</p>
  <h2 class="display-sm">${T('С кого се споделят', 'Who they are shared with')}</h2>
  <p>${T('С Еконт (името, телефонът и адресът, за да достави пратката) и с услугите, които хостват сайта и получават формата. Не продавам и не давам данните ти на никого другиго.', 'With Econt (your name, phone and address, to deliver the parcel) and with the services that host this website and receive the form. I never sell or give your data to anyone else.')}</p>
  <h2 class="display-sm">${T('Снимки в портфолиото', 'Photos in the portfolio')}</h2>
  <p>${T('Готовия постер мога да покажа в портфолиото само с твое съгласие.', 'I only show your finished poster in the portfolio with your permission.')}</p>
  <h2 class="display-sm">${T('Твоите права', 'Your rights')}</h2>
  <p>${T(`Можеш по всяко време да поискаш да видиш, поправиш или изтрием данните ти. Пиши ми на ${contact.email}.`, `You can ask at any time to see, correct or delete your data. Email me at ${contact.email}.`)}</p>
  <p>${T('Сайтът не използва бисквитки за проследяване и не зарежда външни шрифтове или реклами.', 'This website uses no tracking cookies and loads no external fonts or ads.')}</p>
</div></section>`;
  return { title: T('Поверителност', 'Privacy'), description: T('Как Hristiyana Creative използва данните от поръчките.', 'How Hristiyana Creative uses order data.'), body, bodyClass: 'calm-page' };
}

export function terms(ctx) {
  const { T, lang } = ctx;
  const body = `
<section class="page-hero calm"><div class="wrap"><h1 class="display-lg">${T('Условия', 'Terms')}</h1><p class="lede">${T('Накратко и ясно.', 'Short and clear.')}</p></div></section>
<section class="section calm"><div class="wrap prose">
  <h2 class="display-sm">${T('Продукти и цени', 'Products and prices')}</h2>
  <p>${T(`Персонализирани постери A4 (${money(prices.A4, 'bg')}) и A3 (${money(prices.A3, 'bg')}) с черна или бяла рамка, дизайн и опаковка. Снимки 10×15 по ${money(prices.photo10x15, 'bg')}, минимум ${prices.photoMin} броя.`, `Personalised A4 (${money(prices.A4, 'en')}) and A3 (${money(prices.A3, 'en')}) posters with a black or white frame, design and packaging. 10×15 prints at ${money(prices.photo10x15, 'en')} each, minimum ${prices.photoMin}.`)}</p>
  <h2 class="display-sm">${T('Поръчка и одобрение', 'Ordering and approval')}</h2>
  <p>${T('След поръчката ти пращам дизайна във Viber. Печатам само след твоето одобрение.', 'After you order, I send you the design on Viber. I only print after you approve it.')}</p>
  <h2 class="display-sm">${T('Плащане и доставка', 'Payment and delivery')}</h2>
  <p>${T(`Доставка с Еконт за ${prices.deliveryDays} дни. Плащането е с наложен платеж. Цената на доставката е по тарифата на Еконт и се плаща при получаване.`, `Delivery with Econt in ${prices.deliveryDays} days. Payment is cash on delivery. Delivery costs Econt’s standard rate and is paid on receipt.`)}</p>
  <h2 class="display-sm">${T('Персонализирани продукти', 'Personalised products')}</h2>
  <p>${T('Постерите се правят по твоите снимки и указания, затова по закон за тях не важи 14-дневното право на отказ (чл. 57, т. 3 от Закона за защита на потребителите).', 'Posters are made from your photos and instructions, so by law the 14-day right of withdrawal does not apply to them (Art. 57(3) of the Bulgarian Consumer Protection Act).')}</p>
  <h2 class="display-sm">${T('Въпроси', 'Questions')}</h2>
  <p>${T(`Пиши ми на ${contact.email} или се обади на ${contact.phoneDisplay}.`, `Email ${contact.email} or call ${contact.phoneDisplay}.`)}</p>
</div></section>`;
  return { title: T('Условия', 'Terms'), description: T('Условия за поръчка, плащане и доставка.', 'Terms for ordering, payment and delivery.'), body, bodyClass: 'calm-page' };
}

export function notFound(ctx) {
  const { T, href } = ctx;
  const body = `
<section class="page-hero thanks"><div class="wrap">
  <h1 class="display-lg">404</h1>
  <p class="lede">${T('Тази стена е празна. Да те върна при постерите?', 'This wall is empty. Shall I take you back to the posters?')}</p>
  <div class="btn-row"><a class="btn" href="${href('index')}">${T('Към началото', 'Back to home')}</a><a class="btn btn-blue" href="${href('wall')}">${T('Виж стената', 'See the wall')}</a></div>
</div></section>`;
  return { title: T('Страницата не е намерена', 'Page not found'), description: '', body, bodyClass: 'home' };
}
