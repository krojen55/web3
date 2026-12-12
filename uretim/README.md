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

Ek olarak kamera video boyunca tam tur döner, böylece son kare ilk kareye bağlanır (Shorts tekrar izlenir).

## Yeni model ekleme
`modeller/` altına bir JSON dosyası ekleyin (örnek: `agac-20.json`).
- `bricks`: Yapım sırasına göre parçalar. `type`: `brick` (yükseklik 1,2), `plate` (0,4), `round-plate`, `round-brick`, `star`. `x`, `z`: sol-ön köşe (stud birimi). `y`: alt yüksekliği. `glow: true`: finalde ışık yanar.
- `captions`: `at` (saniye), `brick` (o parçanın başladığı an) veya `finale` (finalden sonra saniye).
- `camera`: `radius` (uzaklık), `height`, `lookY` (büyütünce model aşağı kayar), `fov`.

Yeni bir modeli önce `--onizleme` ile kontrol edin, sonra tam üretimi başlatın (25 sn'lik video yaklaşık 2–3 dakika sürer).
