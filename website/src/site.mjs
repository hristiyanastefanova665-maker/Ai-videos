// Business facts and catalogue data for Hristiyana Creative.
// Everything here was confirmed by the owner. Change facts here and rebuild.

export const contact = {
  phoneDisplay: '089 486 9916',
  phoneTel: '+359894869916',
  email: 'hristiyanastefanova665@gmail.com',
  instagram: { handle: '@hristiyana.creative', url: 'https://www.instagram.com/hristiyana.creative/' },
  instagramPersonal: { handle: '@hrissyx', url: 'https://www.instagram.com/hrissyx/' },
  facebook: { url: 'https://www.facebook.com/share/1F8PzPQHKf/' },
  place: { bg: 'с. Войнягово, общ. Карлово', en: 'Voynyagovo, Karlovo, Bulgaria' },
};

// Prices in euro. Frame (black or white), design and packaging are included; Econt delivery is extra.
export const prices = {
  A4: 15,
  A3: 20,
  photo10x15: 0.2,
  photoMin: 10,
  deliveryDays: '2–4',
};

export function money(value, lang) {
  const n = Number.isInteger(value) ? String(value) : value.toFixed(2);
  return lang === 'bg' ? `${n.replace('.', ',')}\u00A0€` : `€${n}`;
}

export const categories = [
  {
    id: 'caricature',
    name: { bg: 'Карикатури', en: 'Caricatures' },
    short: { bg: 'Забавни, цветни и много приличащи на вас. От един човек до цялото семейство.', en: 'Fun, colourful and very much you. From one person to the whole family.' },
    long: {
      bg: 'Рисувам ви в моя карикатурен стил с корони, сърца и звезди. Пращаш снимки на хората, които искаш на постера, и надписа, ако има такъв.',
      en: 'I draw you in my caricature style with crowns, hearts and stars. Send photos of the people you want on the poster, plus any text you want on it.',
    },
    send: {
      bg: ['Ясни снимки на всеки човек', 'Брой хора', 'Надпис (по желание)'],
      en: ['A clear photo of each person', 'Number of people', 'Text on the poster (optional)'],
    },
    cover: 'caric-group',
  },
  {
    id: 'car',
    name: { bg: 'Автопостери', en: 'Car posters' },
    short: { bg: 'Твоята кола с истинските ѝ данни: мощност, въртящ момент, максимална скорост.', en: 'Your car with its real specs: power, torque, top speed.' },
    long: {
      bg: 'Тук започна всичко. Твоята кола, името ти и техническите ѝ данни в постер, който заслужава място на стената, а не в гаража.',
      en: 'This is where it all started. Your car, your name and its technical specs in a poster that belongs on the wall, not in the garage.',
    },
    send: {
      bg: ['Снимки на колата', 'Име за постера', 'Марка, модел и година', 'Двигател, мощност, въртящ момент, 0–100, макс. скорост, тегло'],
      en: ['Photos of the car', 'Name for the poster', 'Make, model and year', 'Engine, power, torque, 0–100, top speed, weight'],
    },
    cover: 'stefanova-bmw',
  },
  {
    id: 'love',
    name: { bg: 'Любовни & рожден ден', en: 'Love & birthday' },
    short: { bg: 'Снимки, дати и думи, които казват всичко.', en: 'Photos, dates and words that say it all.' },
    long: {
      bg: 'За годишнина, рожден ден или просто защото. Снимки, имена, дата и послание, подредени в постер, който ще пазят години наред.',
      en: 'For an anniversary, a birthday or just because. Photos, names, a date and a message arranged into a poster they will keep for years.',
    },
    send: {
      bg: ['Снимки', 'Имена и дата', 'Послание или пожелание'],
      en: ['Photos', 'Names and a date', 'A message or wish'],
    },
    cover: 'bday-mama',
  },
  {
    id: 'other',
    name: { bg: 'Портрети & други', en: 'Portraits & more' },
    short: { bg: 'Дигитални портрети, постери като от кино или списание, градове и надписи.', en: 'Digital portraits, movie and magazine style posters, cities and typography.' },
    long: {
      bg: 'Имаш идея, която не е в нито една категория? Тук ѝ е мястото. Опиши я, прати снимки и ще я превърна в постер.',
      en: 'Got an idea that fits no category? This is its place. Describe it, send photos and I will turn it into a poster.',
    },
    send: {
      bg: ['Описание на идеята', 'Снимки', 'Текст (по желание)'],
      en: ['A description of your idea', 'Photos', 'Text (optional)'],
    },
    cover: 'main-character',
  },
];

// Portfolio. `id` matches the image files in assets/img/work/{id}.webp and {id}-scene.webp.
export const works = [
  { id: 'caric-group', cat: 'caricature', t: { bg: 'Групова карикатура за рожден ден', en: 'Group birthday caricature' } },
  { id: 'caric-family', cat: 'caricature', t: { bg: 'Семейна карикатура', en: 'Family caricature' } },
  { id: 'stefanova-bmw', cat: 'car', t: { bg: 'STEFANOVA · BMW 118d E87', en: 'STEFANOVA · BMW 118d E87' } },
  { id: 'gochev-cls', cat: 'car', t: { bg: 'GOCHEV · Mercedes-Benz CLS 320', en: 'GOCHEV · Mercedes-Benz CLS 320' } },
  { id: 'bmw-e90', cat: 'car', t: { bg: 'BMW E90 колаж', en: 'BMW E90 collage' } },
  { id: 'rotary-roar', cat: 'car', t: { bg: 'Rotary Roar, илюстрация', en: 'Rotary Roar illustration' } },
  { id: 'bday-mama', cat: 'love', t: { bg: 'За най-добрата мама', en: 'For the best mum' } },
  { id: 'bday-silvia', cat: 'love', t: { bg: 'Честит рожден ден, Силвия!', en: 'Happy birthday, Silvia!' } },
  { id: 'three-years', cat: 'love', t: { bg: '3 години заедно, стрийминг стил', en: '3 years together, streaming style' } },
  { id: 'bday-collage', cat: 'love', t: { bg: 'Колаж от 9 снимки', en: '9-photo collage' } },
  { id: 'iris-infinity', cat: 'love', t: { bg: 'Безкрайност от два ириса', en: 'Infinity of two irises' } },
  { id: 'main-character', cat: 'other', t: { bg: 'Main Character, кино постер', en: 'Main Character cinema poster' } },
  { id: 'girl-boss', cat: 'other', t: { bg: 'Girl Boss, корица на списание', en: 'Girl Boss magazine cover' } },
  { id: 'portrait-black', cat: 'other', t: { bg: 'Дигитален портрет', en: 'Digital portrait' } },
  { id: 'karlovo', cat: 'other', t: { bg: 'Карлово, туристически постер', en: 'Karlovo travel poster' } },
  { id: 'nyamam-nervi', cat: 'other', t: { bg: 'Нямам нерви', en: '“Нямам нерви” (No nerves left)' } },
];

export const pages = ['index', 'posters', 'photos', 'order', 'wall', 'about', 'faq', 'contact', 'thanks', 'privacy', 'terms', '404'];
