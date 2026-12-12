# BRIXFORGE video üretici

Parça sayısına dayalı tuğla yapım videolarını (3D animasyon) otomatik üretir.

## Kurulum
```
cd uretim
npm install
```
Gerekenler: Node.js 18+, ffmpeg, Playwright + Chromium (`npx playwright install chromium`).

## Kullanım
```
node render.mjs modeller/agac-20.json              # 9:16 Shorts → cikti/agac-20.mp4
node render.mjs modeller/agac-20.json --yatay      # 16:9 uzun video
node render.mjs modeller/agac-20.json --ses vo.wav # İngilizce seslendirmeyi ekler
node render.mjs modeller/agac-20.json --onizleme   # hızlı kontrol için 4 kare (PNG)
node render.mjs modeller/agac-20.json --muzik m.mp3 # kendi (telifsiz) müziğinizle
node render.mjs modeller/agac-20.json --muziksiz   # müziksiz
```
Her üretimde ayrıca `cikti/<ad>.srt` oluşur: seslendirme metni ve zamanları. Seslendirmeyi bu zamanlara göre kaydedin, YouTube'a da altyazı olarak yükleyin.

## Uygulanan kurallar
1. **İngilizce ekran yazıları:** Başlık, sayaç, parça adları ve altyazılar İngilizce.
2. **Dikey 1080×1920:** Shorts formatı. `--yatay` ile 1920×1080.
3. **Kanca:** İlk 2 saniye bitmiş model ışıklarıyla; ardından hızlı geri sarma ve yapım.
4. **Telefonda okunur yazılar:** Büyük sayaç; tüm yazılar Shorts arayüzünün kapladığı alt bölgenin üstünde.
5. **Değişken tempo + ses:** Başta ve sonda yavaş, ortada hızlı. Her parçada "klik" sesi (büyük parça daha tok), geri sarma sesi ve final zili. Sesler sentezlenir, telif sorunu yok.
6. **"Brick" adlandırması:** Başlıklarda "LEGO" geçmiyor.
7. **Seslendirme:** Modeldeki `captions` hem ekranda altyazı olur hem seslendirme metnidir; `--ses` ile ses dosyası eklenir, efektler otomatik kısılır.

## Müzik, geçiş süresi, Türkçe
- **Müzik:** Otomatik üretilen, telifsiz, sakin bir müzik (Do majör, C–Am–F–G). Ses seviyesi YouTube hedefine (~-14 LUFS) ayarlanır.
- **Geçiş süresi:** Parçalar müziğin vuruşlarına iner. Varsayılan 92 BPM → parçalar arası **0,65 sn**. İlk 2 parça ve sondan önceki 3 parça 1,5 vuruş (~0,98 sn), son parçadan önce 3 vuruşluk bekleme. Değiştirmek için modelde `"tempo": { "bpm": 92 }` (yükseltince hızlanır).
- **Türkçe karşılıklar:** `title_tr`, `doneText_tr`, her parçada `name_tr`, her altyazıda `tr`. Boş bırakılırsa sadece İngilizce görünür. `.srt` dosyasına da iki dil yazılır.

## YouTube açıklaması
Modelde `description` (`tr`, `en`) varsa her çalıştırmada `cikti/<ad>.aciklama.txt` oluşur. Düzen kanalın standardıdır: Türkçe paragraf, İngilizce paragraf, `Parça listesi:`. Liste parçalardan otomatik çıkar; art arda gelen aynı ad ve boyuttaki parçalar tek satırda toplanır (`1–2. Gövde ×2 (2x2)`). Numaralar, videodaki sayaçla birebir aynıdır.

Ek olarak kamera video boyunca tam tur döner, böylece son kare ilk kareye bağlanır (Shorts tekrar izlenir).

## Video türleri (`mode`)
- **build** (varsayılan): Tek model parça parça kurulur. `counterMax` ile sayaç hedefi değiştirilebilir (ör. 47 / 50), `counterColors: true` sayacı hedefe yaklaştıkça yeşil → sarı → kırmızı yapar.
- **compare**: `groups` içindeki modeller yan yana aynı anda kurulur (5 vs 50 vs 500). Her grubun `duration` süresi var; sayaçlar modellerin üstünde durur. Altyazıda `groupDone` ile bir grubun bittiği an kullanılabilir.
- **guess**: Bitmiş model gösterilir, sayaç `??`; sonra parçalar tek tek parlayarak sayılır ve sonuç açıklanır (`guess.show`, `guess.count`).

Modeller elle ya da `modeller/olustur.py` ile oluşturulur (`python3 modeller/olustur.py <ad>`). 500 ve 1.000 parçalık modeller orada prosedürel olarak üretilir. Yatay format için ayrı kamera `cameraYatay` ile verilebilir.

## Uzun video
```
node render.mjs modeller/ev-karsilastirma-yatay.json --yatay
node render.mjs modeller/ev-10.json --yatay
node render.mjs modeller/ev-100.json --yatay
node render.mjs modeller/ev-1000.json --yatay --parca 1/2   # iki terminalde paralel
node render.mjs modeller/ev-1000.json --yatay --parca 2/2
node render.mjs modeller/ev-1000.json --yatay --birlestir 2
node uzun-video.mjs                                          # → cikti/kis-evi-uzun.mp4 + .srt + .aciklama.txt (bölüm zamanlarıyla)
```

## Yeni model ekleme
`modeller/` altına bir JSON dosyası ekleyin (örnek: `agac-20.json`).
- `bricks`: Yapım sırasına göre parçalar. `type`: `brick` (yükseklik 1,2), `plate` (0,4), `round-plate`, `round-brick`, `star`. `x`, `z`: sol-ön köşe (stud birimi). `y`: alt yüksekliği. `glow: true`: finalde ışık yanar.
- `captions`: `text` (İngilizce), `tr` (Türkçe); zaman: `at` (saniye), `brick` (o parçanın başladığı an) veya `finale` (finalden sonra saniye).
- `camera`: `radius` (uzaklık), `height`, `lookY` (büyütünce model aşağı kayar), `fov`.

Yeni bir modeli önce `--onizleme` ile kontrol edin, sonra tam üretimi başlatın (25 sn'lik video yaklaşık 2–3 dakika sürer).
