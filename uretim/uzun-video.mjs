// Uzun video birleştirici: giriş + 10 + 100 + 1.000 + kapanış → cikti/kis-evi-uzun.mp4
// Önce parçaları üretin (yatay):
//   node render.mjs modeller/ev-karsilastirma-yatay.json --yatay
//   node render.mjs modeller/ev-10.json --yatay
//   node render.mjs modeller/ev-100.json --yatay
//   node render.mjs modeller/ev-1000.json --yatay        (ya da --parca k/n + --birlestir n)
// Sonra:  node uzun-video.mjs
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const C = f => path.join(ROOT, 'cikti', f);
const sure = f => Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString());

// Kullanım: node uzun-video.mjs [önek]   (önek: ev → kis-evi-uzun, atolye → atolye-uzun, …)
const ON = process.argv[2] || 'ev';
const AD = ON === 'ev' ? 'kis-evi-uzun' : `${ON}-uzun`;
const giris = C(`${ON}-karsilastirma-yatay-yatay.mp4`);
const parcalar = [`${ON}-10`, `${ON}-100`, `${ON}-1000`].map(s => C(`${s}-yatay.mp4`));
for (const f of [giris, ...parcalar]) if (!fs.existsSync(f)) { console.error('Eksik:', f); process.exit(1); }

const KAPANIS = 8.15; // karşılaştırma modelinin final bölümü (finaleLength 8 + 0.15)
const gSure = sure(giris);
const bolumler = [
  { ad: 'Intro', tr: 'Giriş', dosya: giris, bas: 0, son: gSure - KAPANIS, srt: C(`${ON}-karsilastirma-yatay-yatay.srt`) },
  { ad: '10 Bricks', tr: '10 Parça', dosya: parcalar[0], srt: C(`${ON}-10-yatay.srt`) },
  { ad: '100 Bricks', tr: '100 Parça', dosya: parcalar[1], srt: C(`${ON}-100-yatay.srt`) },
  { ad: '1,000 Bricks', tr: '1.000 Parça', dosya: parcalar[2], srt: C(`${ON}-1000-yatay.srt`) },
  { ad: 'Final Comparison', tr: 'Final Karşılaştırma', dosya: giris, bas: gSure - KAPANIS, son: gSure, srt: C(`${ON}-karsilastirma-yatay-yatay.srt`) },
];

// ---- Birleştirme (concat filtresi; her bölüm 0,3 sn sesle yumuşak geçiş) ----
const girdi = [], filtre = [];
bolumler.forEach((b, k) => {
  girdi.push('-i', b.dosya);
  const bas = b.bas ?? 0, son = b.son ?? sure(b.dosya);
  b.uzunluk = son - bas;
  filtre.push(`[${k}:v]trim=${bas}:${son},setpts=PTS-STARTPTS[v${k}]`);
  filtre.push(`[${k}:a]atrim=${bas}:${son},asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st=${Math.max(0, b.uzunluk - 0.3).toFixed(3)}:d=0.3[a${k}]`);
});
filtre.push(bolumler.map((_, k) => `[v${k}][a${k}]`).join('') + `concat=n=${bolumler.length}:v=1:a=1[v][a]`);
const cikti = C(`${AD}.mp4`);
console.log('Birleştiriliyor…');
execFileSync('ffmpeg', ['-y', '-v', 'error', ...girdi, '-filter_complex', filtre.join(';'), '-map', '[v]', '-map', '[a]',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', cikti], { stdio: 'inherit' });

// ---- Bölüm zamanları (YouTube "chapters") ----
const zaman = s => { s = Math.floor(s); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };
let t = 0;
const bolumSatirlari = bolumler.map(b => { const satir = `${zaman(t)} ${b.ad} · ${b.tr}`; b.ofset = t; t += b.uzunluk; return satir; });

// ---- Altyazı (parçaların .srt dosyaları kaydırılarak birleştirilir) ----
const srtOku = f => fs.existsSync(f) ? fs.readFileSync(f, 'utf8').trim().split(/\n\s*\n/).map(blok => {
  const [, zamanlar, ...metin] = blok.split('\n');
  const [a, b] = zamanlar.split(' --> ').map(x => { const [h, m, s] = x.replace(',', '.').split(':'); return +h * 3600 + +m * 60 + +s; });
  return { a, b, metin };
}) : [];
const ts = s => new Date(s * 1000).toISOString().slice(11, 23).replace('.', ',');
const srt = [];
for (const b of bolumler) {
  const bas = b.bas ?? 0, son = b.son ?? Infinity;
  for (const c of srtOku(b.srt)) {
    if (c.b <= bas || c.a >= son) continue;
    srt.push(`${srt.length + 1}\n${ts(b.ofset + Math.max(c.a, bas) - bas)} --> ${ts(b.ofset + Math.min(c.b, son) - bas)}\n${c.metin.join('\n')}\n`);
  }
}
fs.writeFileSync(C(`${AD}.srt`), srt.join('\n'));

// ---- Açıklama (kanal standardı + bölümler) ----
const model = JSON.parse(fs.readFileSync(path.join(ROOT, 'modeller', `${ON}-karsilastirma-yatay.json`), 'utf8'));
const parcaAciklama = fs.readFileSync(C(`${ON}-karsilastirma-yatay.aciklama.txt`), 'utf8');
const liste = parcaAciklama.slice(parcaAciklama.indexOf('Parça listesi:'));
fs.writeFileSync(C(`${AD}.aciklama.txt`),
  `${model.description.tr}\n${model.description.en}\n\n${bolumSatirlari.join('\n')}\n\n${liste}`);
console.log('Hazır:', cikti, `(${zaman(t)})`);
console.log(bolumSatirlari.join('\n'));
