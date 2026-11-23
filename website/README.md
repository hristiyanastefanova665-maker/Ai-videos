# Hristiyana Creative website

Bulgarian / English website for Hristiyana Creative: personalised posters (caricatures, car posters, love and birthday posters, portraits) and 10×15 photo prints. Design direction: **Organised Chaos** (the poster wall).

## Build and preview

No dependencies. You only need Node 18 or newer.

```bash
cd website
node build.mjs                                   # builds the site into dist/
python3 -m http.server 4321 --directory dist      # open http://localhost:4321
```

Locally the order forms run in **demo mode** (nothing is sent).

## Where things live

| What | File |
|---|---|
| Prices, contact details, categories, portfolio list | `src/site.mjs` |
| Page content (Bulgarian and English side by side) | `src/pages.mjs` |
| Header, footer, `<head>` | `src/layout.mjs` |
| Styles | `src/assets/css/main.css` |
| Poster wall, menu, lightbox, filters | `src/assets/js/main.js` |
| Order forms, live car poster, photo uploads | `src/assets/js/order.js` |
| Where orders are sent | `src/assets/js/config.js`, see `docs/ORDERS_SETUP.md` |
| Google Drive order receiver | `apps-script/Code.gs` |
| Portfolio images (`{id}.webp` poster, `{id}-scene.webp` framed photo) | `src/assets/img/work/` |

### Adding a portfolio piece

1. Add two images to `src/assets/img/work/`: `my-poster.webp` (the poster itself, about 700 px wide) and `my-poster-scene.webp` (the framed mockup, about 900 px wide).
2. Add a line to `works` in `src/site.mjs` with its category and a Bulgarian and English title.
3. Add its size to `src/sizes.json`, then rebuild.

### Changing prices

Edit `prices` in `src/site.mjs`. Prices are shown everywhere from there. The order form reads the A4/A3 price from the page. Also update `PRICE_PHOTO` / `PHOTO_MIN` at the top of `src/assets/js/order.js` if the photo-print price changes.

## Deploying (Netlify)

`netlify.toml` in the repository root already sets everything up: base `website`, build `node build.mjs`, publish `dist`. Connect the repository in Netlify, and every push to the chosen branch rebuilds the site. Netlify's `URL` variable is used automatically for canonical links and `sitemap.xml`.

## Before taking real orders

- Set up the order receiver (`docs/ORDERS_SETUP.md`).
- Review the texts on the Privacy and Terms pages. Bulgarian law requires an online seller to show their identity (name or company, address, and ЕИК for a registered business). Add these once the business is registered.
