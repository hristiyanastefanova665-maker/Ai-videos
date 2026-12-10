// Render anim/index.html frame by frame to JPEG frames or preview stills.
// node render_anim.js preview t1,t2,...  |  node render_anim.js video OUT.mp4 [fps]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); return; }
    r.writeHead(200, {'Content-Type': p.endsWith('.html') ? 'text/html; charset=utf-8' : p.endsWith('.png') ? 'image/png' : 'application/octet-stream'}); r.end(d); }); }).listen(8765);
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  pg.on('console', m => console.log('page:', m.text())); pg.on('pageerror', e => console.log('ERR', e.message));
  await pg.goto('http://localhost:8765/anim/index.html'); await pg.evaluate(() => window.ready);
  const mode = process.argv[2];
  if (mode === 'preview') {
    for (const t of process.argv[3].split(',').map(Number)) {
      await pg.evaluate(t => window.render(t), t);
      await pg.screenshot({ path: `/tmp/claude-0/s/831294394995/scratchpad/p_${t}.jpg`, type: 'jpeg', quality: 80 });
    }
  } else {
    const fps = +(process.argv[4] || 24), dur = await pg.evaluate(() => window.DURATION), n = Math.round(dur * fps);
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', process.argv[3]], { stdio: ['pipe', 'inherit', 'inherit'] });
    const cvs = await pg.$('canvas');
    for (let i = 0; i < n; i++) {
      await pg.evaluate(t => window.render(t), i / fps);
      const buf = await cvs.screenshot({ type: 'jpeg', quality: 92 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 240 === 0) console.log(`frame ${i}/${n}`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close(); srv.close();
})();
