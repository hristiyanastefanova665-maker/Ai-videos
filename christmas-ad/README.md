# Hristiyana Creative – Christmas Reel (Коледна реклама)

`out/hristiyana-creative-christmas.mp4`: 1080×1920 (9:16), 30 fps, 37 s, H.264 + AAC, mixed to −14 LUFS for Instagram.

## Story (timed to the voiceover pauses)
| Time | Scene | On-screen text |
|---|---|---|
| 0–5 s | A 3D kraft box with burgundy hearts; a champagne satin ribbon wraps around it and ties a bow | Какво подаряваш на човек, който има всичко? |
| 5–10.5 s | The bow unties, the lid opens with a golden glow, a card rises and flips into a framed artwork | Нещо лично. Нещо специално. |
| 10.5–15 s | Car posters fly out of the box into a rotating 3D carousel, with light sweeps | За тези, които живеят на четири колела. |
| 15–22.4 s | A pencil sketch is painted into the finished caricature, then a gallery of framed gifts | За любимите хора. За семейството. За най-хубавите моменти. |
| 22.4–28.8 s | Products and wrapped gifts under a Christmas tree, with snow and twinkling lights | Тази Коледа подари спомен, а не просто подарък. |
| 28.8–37 s | The signature gift box rotating, brand reveal and call to action | HRISTIYANA CREATIVE · Персонализирани подаръци с история. ❤️ · Поръчай своя подарък на лично съобщение. |

## Files
- `index.html`: the whole animation (CSS 3D + canvas). `window.seek(t)` renders any frame.
- `render.js`: renders frame by frame with Playwright and encodes with ffmpeg.
- `soundtrack.py`: an original synthesised Christmas instrumental (celesta, pad, piano, bass, sleigh bells, bells) and sound effects, ducked under `assets/voiceover.mp3`. Writes `out/soundtrack_raw.wav`.
- `assets/products/*.png`: products cut out of the Instagram screenshots, with the view counters and UI removed.
- `assets/kraft.png`: the wrapping paper recreated from the packaging photo.

## Re-render
    npm install
    ffmpeg -y -i assets/voiceover.mp3 -ar 44100 -ac 1 assets/voiceover.wav
    python3 soundtrack.py   # needs numpy + scipy
    ffmpeg -y -i out/soundtrack_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 out/soundtrack.wav
    node render.js                       # full video
    node render.js stills 3.2 8.6 20     # preview frames
