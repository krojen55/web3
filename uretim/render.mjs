// BRIXFORGE video üretici
// Kullanım:
//   node render.mjs modeller/agac-20.json                 → cikti/agac-20.mp4 (9:16 Shorts)
//   node render.mjs modeller/agac-20.json --yatay         → 16:9 uzun video formatı
//   node render.mjs modeller/agac-20.json --ses vo.wav    → İngilizce seslendirmeyi ekler
//   node render.mjs modeller/agac-20.json --onizleme      → sadece birkaç kare (PNG) üretir
//   node render.mjs modeller/agac-20.json --muzik m.mp3   → sentez müzik yerine kendi (telifsiz) müziğiniz
//   node render.mjs modeller/agac-20.json --muziksiz      → müziksiz
//   node render.mjs modeller/ev-1000.json --yatay --parca 2/4  ve sonra  --birlestir 4  → uzun videoyu dilimlerle üretir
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
const muzikIdx = args.indexOf('--muzik');
const muzikDosyasi = muzikIdx >= 0 ? path.resolve(args[muzikIdx + 1]) : null; // kendi müziğiniz (telifsiz olmalı)
const muzikYok = args.includes('--muziksiz');
const FPS = Number(args[args.indexOf('--fps') + 1]) || 30;

const model = JSON.parse(fs.readFileSync(path.resolve(ROOT, modelPath), 'utf8'));
const slug = model.slug || path.basename(modelPath, '.json');
const outDir = path.join(ROOT, 'cikti');
fs.mkdirSync(outDir, { recursive: true });
const suffix = yatay ? '-yatay' : '';

// ---- YouTube açıklaması (kanalın standart düzeni) ----
// Türkçe paragraf, ardından İngilizce paragraf, ardından "Parça listesi:".
// Aynı ada ve boyuta sahip art arda gelen parçalar tek satırda toplanır: "1–2. Gövde ×2 (2x2)".
const boyut = b => `${b.w ?? 1}x${b.d ?? 1}`;
const ad = b => (b.name_tr || b.name).replace(/\s*\d+\s*[×x]\s*\d+\s*$/, '');
// Çok parçalı modellerde (60+) aynı ad ve boyuttaki parçalar sıradan bağımsız toplanır.
function parcaListesi(bricks, bas = 0) {
  if (bricks.length > 60) {
    const top = new Map();
    for (const b of bricks) { const k = `${ad(b)}|${boyut(b)}`; top.set(k, (top.get(k) || 0) + 1); }
    let i = bas;
    return [...top].map(([k, n]) => {
      const [a, bo] = k.split('|');
      const satir = n > 1 ? `${i + 1}–${i + n}. ${a} ×${n} (${bo})` : `${i + 1}. ${a} (${bo})`;
      i += n; return satir;
    }).join('\n');
  }
  const satirlar = [];
  for (let i = 0; i < bricks.length;) {
    let j = i;
    while (j + 1 < bricks.length && ad(bricks[j + 1]) === ad(bricks[i]) && boyut(bricks[j + 1]) === boyut(bricks[i])) j++;
    const adet = j - i + 1;
    satirlar.push(adet > 1
      ? `${bas + i + 1}–${bas + j + 1}. ${ad(bricks[i])} ×${adet} (${boyut(bricks[i])})`
      : `${bas + i + 1}. ${ad(bricks[i])} (${boyut(bricks[i])})`);
    i = j + 1;
  }
  return satirlar.join('\n');
}
if (model.description) {
  const liste = model.groups
    ? model.groups.map(gr => `${gr.label_tr || gr.label} (${gr.bricks.length} parça):\n${parcaListesi(gr.bricks)}`).join('\n\n')
    : parcaListesi(model.bricks);
  const aciklama = `${model.description.tr}\n${model.description.en}\nParça listesi:\n\n${liste}\n`;
  fs.writeFileSync(path.join(outDir, `${slug}.aciklama.txt`), aciklama);
  console.log('Açıklama:', path.join(outDir, `${slug}.aciklama.txt`));
}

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
// Uzun videolar için: --parca k/n → karelerin k. dilimini ayrı dosyaya üretir (paralel çalıştırılabilir),
//                     --birlestir n → dilimleri birleştirip sesi ekler.
const sessizVideo = path.join(outDir, `${slug}${suffix}.video.mp4`);
const kareSayisi = Math.ceil(tl.T * FPS);
const parcaArg = args.includes('--parca') ? args[args.indexOf('--parca') + 1].split('/').map(Number) : null;
const birlestirN = args.includes('--birlestir') ? Number(args[args.indexOf('--birlestir') + 1]) : 0;
const dilim = k => path.join(outDir, `${slug}${suffix}.p${k}.mp4`);
if (birlestirN) {
  const liste = path.join(outDir, `${slug}${suffix}.liste.txt`);
  fs.writeFileSync(liste, Array.from({ length: birlestirN }, (_, k) => `file '${dilim(k + 1)}'`).join('\n'));
  await new Promise((r, j) => spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', liste, '-c', 'copy', sessizVideo], { stdio: 'inherit' })
    .on('close', c => c === 0 ? r() : j(new Error('dilim birleştirme hata ' + c))));
  fs.rmSync(liste);
  for (let k = 1; k <= birlestirN; k++) fs.rmSync(dilim(k));
  await browser.close(); server.close();
} else {
  const [pk, pn] = parcaArg || [1, 1];
  const f0 = Math.floor((pk - 1) * kareSayisi / pn), f1 = Math.floor(pk * kareSayisi / pn);
  const hedef = parcaArg ? dilim(pk) : sessizVideo;
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(FPS), hedef], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = f0; f < f1; f++) {
    await page.evaluate(t => window.renderAt(t), f / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 60 === 0) process.stdout.write(`\rKare ${f}/${kareSayisi}`);
  }
  ff.stdin.end();
  await new Promise((r, j) => ff.on('close', c => c === 0 ? r() : j(new Error('ffmpeg hata ' + c))));
  console.log(`\rKare ${f1}/${kareSayisi}`);
  await browser.close(); server.close();
  if (parcaArg) { console.log('Dilim hazır:', hedef); process.exit(0); }
}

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
let sonKlik = -1;
const sirali = [...tl.lands].sort((a, b) => a.t - b.t);
for (const [i, e] of sirali.entries()) {
  if (e.t - sonKlik < 0.045) continue; // çok yoğun anlarda klikler üst üste binmesin
  const yogun = sonKlik >= 0 && e.t - sonKlik < 0.2 ? 0.55 : 1;
  sonKlik = e.t;
  const big = Math.min(1, Math.log2(1 + e.size) / 6);
  const f1 = 2600 - 1500 * big, f2 = 4100 - 2000 * big;
  let lp = 0;
  const pan = Math.sin(i * 1.3) * 0.3;
  add(e.t, x => {
    lp += 0.35 * (rnd() - lp);
    const env = Math.exp(-x * (90 - 40 * big));
    return yogun * env * (0.55 * lp + 0.35 * Math.sin(2 * Math.PI * f1 * x) + 0.18 * Math.sin(2 * Math.PI * f2 * x)) * 0.9;
  }, 0.12, pan);
  // ikinci, hafif "oturma" klik'i
  add(e.t + 0.045, x => Math.exp(-x * 140) * 0.25 * Math.sin(2 * Math.PI * (f1 * 1.3) * x), 0.05, pan);
}
// Geri sarma "vınn" sesi
if (tl.rewind > 0) {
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
// ---- Müzik (sentezlenmiş, telifsiz) ----
// Do majör, C–Am–F–G döngüsü. Vuruşlar parçaların iniş anlarıyla aynı ızgarada (tl.beatZero, tl.bpm),
// böylece her parça müziğin vuruşuna oturur.
if (!muzikDosyasi && !muzikYok) {
  const beat = 60 / tl.bpm, bar = beat * 4;
  const buildStart = tl.hook + tl.rewind;
  const hz = m => 440 * Math.pow(2, (m - 69) / 12);
  const chords = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]; // C, Am, F, G
  const end = tl.T;
  const fadeOut = t => Math.min(1, Math.max(0, (end - t) / 0.8));
  let firstBar = tl.beatZero - Math.ceil(tl.beatZero / bar) * bar;
  for (let b = 0, bt = firstBar; bt < end; b++, bt += bar) {
    const finale = bt + bar > tl.finaleStart;
    const ch = finale && bt >= tl.finaleStart - beat ? chords[0] : chords[((b % 4) + 4) % 4];
    // Pad: yumuşak, uzun akorlar
    for (const m of ch) {
      const f = hz(m);
      add(Math.max(0, bt), x => {
        const t = Math.max(0, bt) + x;
        const env = Math.min(1, x / 0.35) * Math.min(1, (bar + 0.3 - x) / 0.4);
        return 0.045 * env * fadeOut(t) * (Math.sin(2 * Math.PI * f * x) + 0.6 * Math.sin(2 * Math.PI * f * 1.003 * x + 1) + 0.25 * Math.sin(2 * Math.PI * f * 2 * x));
      }, bar + 0.3, (m % 3 - 1) * 0.3);
    }
    // Bas: 1. ve 3. vuruş
    for (const k of [0, 2]) {
      const t0 = bt + k * beat; if (t0 < 0) continue;
      const f = hz(ch[0] - 24);
      add(t0, x => 0.16 * Math.exp(-x * 2.8) * fadeOut(t0 + x) * (Math.sin(2 * Math.PI * f * x) + 0.3 * Math.sin(4 * Math.PI * f * x)), beat * 2);
    }
    // Çan arpeji (sekizlik) — yapım boyunca; kanca bölümünde seyrek
    for (let e = 0; e < 8; e++) {
      const t0 = bt + e * beat / 2; if (t0 < 0 || t0 >= end) continue;
      if (t0 < buildStart && e % 2) continue;
      const m = ch[[0, 1, 2, 1, 0, 2, 1, 2][e]] + 12 + (e === 6 ? 12 : 0);
      const f = hz(m);
      add(t0, x => 0.06 * Math.exp(-x * 5) * fadeOut(t0 + x) * (Math.sin(2 * Math.PI * f * x) + 0.3 * Math.sin(2 * Math.PI * f * 3.01 * x) * Math.exp(-x * 9)), 0.9, e % 2 ? 0.35 : -0.35);
    }
    // Hafif shaker: yapım sırasında ara vuruşlar
    for (let e = 1; e < 8; e += 2) {
      const t0 = bt + e * beat / 2; if (t0 < buildStart || t0 >= tl.finaleStart) continue;
      let prev = 0;
      add(t0, x => { const r = rnd(); const v = r - prev; prev = r; return 0.035 * Math.exp(-x * 45) * v; }, 0.1, 0.2);
    }
  }
}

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
// Ses katmanları: efekt(+sentez müzik), isteğe bağlı kendi müziğiniz, isteğe bağlı seslendirme.
// Seslendirme varken efekt ve müzik kısılır.
// YouTube'un ses seviyesi hedefi (~-14 LUFS)
const LOUD = 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100';
const katman = ['[1:a]volume=' + (sesDosyasi ? '0.45' : '1') + '[e]'];
const karisim = ['[e]'];
let idx = 2;
if (muzikDosyasi) {
  ffArgs.push('-stream_loop', '-1', '-i', muzikDosyasi);
  katman.push(`[${idx}:a]aresample=44100,volume=${sesDosyasi ? '0.15' : '0.3'},afade=t=out:st=${(tl.T - 0.8).toFixed(2)}:d=0.8[m]`);
  karisim.push('[m]'); idx++;
}
if (sesDosyasi) {
  ffArgs.push('-i', sesDosyasi);
  katman.push(`[${idx}:a]aresample=44100,apad[v]`);
  karisim.push('[v]'); idx++;
}
if (karisim.length > 1) {
  ffArgs.push('-filter_complex', katman.join(';') + ';' + karisim.join('') +
    `amix=inputs=${karisim.length}:duration=first:normalize=0,alimiter=limit=0.95,${LOUD}[a]`, '-map', '0:v', '-map', '[a]');
} else {
  ffArgs.push('-filter_complex', `[1:a]${LOUD}[a]`, '-map', '0:v', '-map', '[a]');
}
ffArgs.push('-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', cikti);
await new Promise((r, j) => spawn('ffmpeg', ffArgs, { stdio: 'inherit' }).on('close', c => c === 0 ? r() : j(new Error('ffmpeg birleştirme hata ' + c))));
fs.rmSync(sessizVideo); fs.rmSync(efektWav);

// Seslendirme için zamanlı metin (seslendirmeyi bu zamanlara göre kaydedin)
const srt = tl.captions.map((c, k) => {
  const end = k + 1 < tl.captions.length ? Math.min(tl.captions[k + 1].at, c.at + 3) : c.at + 3;
  const ts = s => new Date(s * 1000).toISOString().slice(11, 23).replace('.', ',');
  return `${k + 1}\n${ts(c.at)} --> ${ts(end)}\n${c.text}${c.tr ? '\n' + c.tr : ''}\n`;
}).join('\n');
fs.writeFileSync(path.join(outDir, `${slug}${suffix}.srt`), srt);
console.log('Hazır:', cikti);
