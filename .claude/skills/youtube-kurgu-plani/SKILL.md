---
name: youtube-kurgu-plani
description: Bir YouTube videosu veya Shorts için saniye saniye kurgu planı çıkarır - kesimler, B-roll, ekran yazıları, altyazı, müzik ve izleyiciyi tutma (retention) noktaları. Kullanıcı kurgu, montaj, edit, kesim, B-roll veya altyazı planı istediğinde kullan.
---

# Kurgu Planı

Kullanıcıyla Türkçe konuş. Bu skill videoyu kendisi kesmez; kurgucunun ya da kullanıcının uygulayacağı ayrıntılı planı hazırlar.

## Girdi
Senaryo (yoksa `youtube-senaryo-yazari` ile önce senaryo yaz), format ve süre, eldeki çekimler.

## Çıktı: kurgu tablosu
| Zaman | Konuşma | Görüntü | Ekran yazısı | Ses/Müzik | Not |
|---|---|---|---|---|---|

## Kurallar
- **İlk 3 saniye:** boşluk yok, kanca cümlesi hemen başlasın; görsel hareket olsun.
- **Tempo:** Shorts'ta her 1–2 saniyede, uzun videoda her 5–10 saniyede bir görsel değişiklik (zoom, kesim, B-roll, yazı).
- **Altyazı:** Shorts için kelime kelime büyük altyazı; vurgulanacak kelimeleri renkli işaretle.
- **Retention noktaları:** izleyicinin çıkabileceği yerleri işaretle ve oraya merak cümlesi ya da görsel sürpriz ekle.
- **Shorts döngüsü:** son kare ilk kareye bağlanacak şekilde öner.
- Sonda: kullanılacak B-roll listesi ve çekilmesi gereken ek planlar.
