// BRIXFORGE video üretici
// Kullanım:
//   node render.mjs modeller/agac-20.json                 → cikti/agac-20.mp4 (9:16 Shorts)
//   node render.mjs modeller/agac-20.json --yatay         → 16:9 uzun video formatı
//   node render.mjs modeller/agac-20.json --ses vo.wav    → İngilizce seslendirmeyi ekler
//   node render.mjs modeller/agac-20.json --onizleme      → sadece birkaç kare (PNG) üretir
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
// Playwright genel kurulumdan (NODE_PATH) ya da yerel node_modules'tan yüklenir
const { chromium } = createRequire(import.meta.url)('playwright');

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const modelPath = args.find(a => a.endsWith('.json'));
if (!modelPath) { console.error('Kullanım: node render.mjs modeller/<model>.json [--yatay] [--ses dosya.wav] [--onizleme]'); process.exit(1); }
const yatay = args.includes('--yatay');
const onizleme = args.includes('--onizleme');
const sesIdx = args.indexOf('--ses');
const sesDosyasi = sesIdx >= 0 ? path.resolve(args[sesIdx + 1]) : null;
const FPS = Number(args[args.indexOf('--fps') + 1]) || 30;

const model = JSON.parse(fs.readFileSync(path.resolve(ROOT, modelPath), 'utf8'));
const slug = model.slug || path.basename(modelPath, '.json');
const outDir = path.join(ROOT, 'cikti');
fs.mkdirSync(outDir, { recursive: true });
const suffix = yatay ? '-yatay' : '';

// ---- Küçük statik sunucu (ES modülleri file:// ile yüklenemediği için) ----
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' };
const server = http.createServer((req, res) => {
  const p = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const port = server.address().port;

// 9:16 → 1080×1920, 16:9 → 1920×1080 (CSS boyutu × 2)
const viewport = yatay ? { width: 960, height: 540 } : { width: 540, height: 960 };
const browser = await chromium.launch({ args: ['--enable-unsafe-swiftshader', '--use-angle=swiftshader'] });
const page = await (await browser.newContext({ viewport, deviceScaleFactor: 2 })).newPage();
page.on('pageerror', e => console.error('Sayfa hatası:', e.message));
const rel = path.relative(ROOT, path.resolve(ROOT, modelPath)).split(path.sep).join('/');
await page.goto(`http://127.0.0.1:${port}/sahne.html?model=/${rel}${yatay ? '&yatay=1' : ''}`);
await page.waitForFunction(() => window.ready === true, null, { timeout: 60000 });
const tl = await page.evaluate(() => window.timeline());
console.log(`Süre: ${tl.T.toFixed(1)} sn, ${Math.ceil(tl.T * FPS)} kare`);

if (onizleme) {
  const anlar = [0, tl.hook + tl.rewind * 0.5, (tl.hook + tl.rewind + tl.finaleStart) / 2, tl.finaleStart + 0.6];
  for (const [k, t] of anlar.entries()) {
    await page.evaluate(t => window.renderAt(t), t);
    const f = path.join(outDir, `${slug}${suffix}-onizleme-${k + 1}.png`);
    await page.screenshot({ path: f });
    console.log('Önizleme:', f);
  }
  await browser.close(); server.close();
  process.exit(0);
}

// ---- Görüntü ----
const sessizVideo = path.join(outDir, `${slug}${suffix}.video.mp4`);
const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(FPS), sessizVideo], { stdio: ['pipe', 'inherit', 'inherit'] });
const kareSayisi = Math.ceil(tl.T * FPS);
for (let f = 0; f < kareSayisi; f++) {
  await page.evaluate(t => window.renderAt(t), f / FPS);
  const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if (f % 60 === 0) process.stdout.write(`\rKare ${f}/${kareSayisi}`);
}
ff.stdin.end();
await new Promise((r, j) => ff.on('close', c => c === 0 ? r() : j(new Error('ffmpeg hata ' + c))));
console.log(`\rKare ${kareSayisi}/${kareSayisi}`);
await browser.close(); server.close();

// ---- Ses efektleri (sentezlenmiş; telif sorunu yok) ----
const SR = 44100;
const n = Math.ceil((tl.T + 0.5) * SR);
const L = new Float32Array(n), R = new Float32Array(n);
let seed = 7;
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647 * 2 - 1;
const add = (t, fn, len, pan = 0) => {
  const s0 = Math.floor(t * SR);
  for (let k = 0; k < len * SR && s0 + k < n; k++) {
    const v = fn(k / SR);
    L[s0 + k] += v * (1 - pan) * 0.5; R[s0 + k] += v * (1 + pan) * 0.5;
  }
};
// Parça "klik" sesi: büyük parçalar daha tok
for (const [i, e] of tl.lands.entries()) {
  const big = Math.min(1, Math.log2(1 + e.size) / 6);
  const f1 = 2600 - 1500 * big, f2 = 4100 - 2000 * big;
  let lp = 0;
  const pan = Math.sin(i * 1.3) * 0.3;
  add(e.t, x => {
    lp += 0.35 * (rnd() - lp);
    const env = Math.exp(-x * (90 - 40 * big));
    return env * (0.55 * lp + 0.35 * Math.sin(2 * Math.PI * f1 * x) + 0.18 * Math.sin(2 * Math.PI * f2 * x)) * 0.9;
  }, 0.12, pan);
  // ikinci, hafif "oturma" klik'i
  add(e.t + 0.045, x => Math.exp(-x * 140) * 0.25 * Math.sin(2 * Math.PI * (f1 * 1.3) * x), 0.05, pan);
}
// Geri sarma "vınn" sesi
{
  let lp = 0;
  add(tl.hook, x => {
    const u = x / tl.rewind;
    const a = 0.12 + 0.6 * u;
    lp += a * (rnd() - lp);
    return lp * Math.sin(Math.PI * Math.min(1, u)) * 0.55;
  }, tl.rewind);
}
// Final zil sesi (Do majör arpej)
[523.25, 659.25, 783.99, 1046.5].forEach((f, k) => {
  add(tl.finaleStart + k * 0.11, x => Math.exp(-x * 2.6) * 0.22 * (Math.sin(2 * Math.PI * f * x) + 0.35 * Math.sin(2 * Math.PI * f * 2.01 * x)), 2.5, (k - 1.5) * 0.25);
});
// Normalize + WAV yaz
let peak = 0; for (let k = 0; k < n; k++) peak = Math.max(peak, Math.abs(L[k]), Math.abs(R[k]));
const g = peak > 0 ? 0.89 / peak : 1;
const wav = Buffer.alloc(44 + n * 4);
wav.write('RIFF', 0); wav.writeUInt32LE(36 + n * 4, 4); wav.write('WAVEfmt ', 8);
wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(2, 22); wav.writeUInt32LE(SR, 24);
wav.writeUInt32LE(SR * 4, 28); wav.writeUInt16LE(4, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(n * 4, 40);
for (let k = 0; k < n; k++) {
  wav.writeInt16LE(Math.round(Math.max(-1, Math.min(1, L[k] * g)) * 32767), 44 + k * 4);
  wav.writeInt16LE(Math.round(Math.max(-1, Math.min(1, R[k] * g)) * 32767), 46 + k * 4);
}
const efektWav = path.join(outDir, `${slug}${suffix}.efekt.wav`);
fs.writeFileSync(efektWav, wav);

// ---- Birleştirme ----
const cikti = path.join(outDir, `${slug}${suffix}.mp4`);
const ffArgs = ['-y', '-v', 'error', '-i', sessizVideo, '-i', efektWav];
if (sesDosyasi) {
  // Seslendirme varken efektler kısılır
  ffArgs.push('-i', sesDosyasi, '-filter_complex',
    '[1:a]volume=0.45[e];[2:a]aresample=44100,apad[v];[e][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]',
    '-map', '0:v', '-map', '[a]');
} else {
  ffArgs.push('-map', '0:v', '-map', '1:a');
}
ffArgs.push('-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', cikti);
await new Promise((r, j) => spawn('ffmpeg', ffArgs, { stdio: 'inherit' }).on('close', c => c === 0 ? r() : j(new Error('ffmpeg birleştirme hata ' + c))));
fs.rmSync(sessizVideo); fs.rmSync(efektWav);

// Seslendirme için zamanlı metin (seslendirmeyi bu zamanlara göre kaydedin)
const srt = tl.captions.map((c, k) => {
  const end = k + 1 < tl.captions.length ? Math.min(tl.captions[k + 1].at, c.at + 3) : c.at + 3;
  const ts = s => new Date(s * 1000).toISOString().slice(11, 23).replace('.', ',');
  return `${k + 1}\n${ts(c.at)} --> ${ts(end)}\n${c.text}\n`;
}).join('\n');
fs.writeFileSync(path.join(outDir, `${slug}${suffix}.srt`), srt);
console.log('Hazır:', cikti);
