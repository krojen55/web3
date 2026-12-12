---
name: youtube-yorum-yanitlayici
description: YouTube yorumlarını sınıflandırır ve kanalın tarzında Türkçe cevap taslakları yazar; yorumlardan yeni video fikirleri çıkarır. Kullanıcı yorumlara cevap, yorum yönetimi, topluluk etkileşimi istediğinde veya yorum listesi yapıştırdığında kullan.
---

# Yorum Yanıtlayıcı

Kullanıcıyla Türkçe konuş. Varsa `kanal-profili.md` dosyasını oku ve kanalın sesiyle yaz.

## Girdi
Kullanıcının yapıştırdığı yorumlar (veya dışa aktarılmış liste). YouTube'a bağlı bir araç yoksa yorumları kendin çekemezsin; kullanıcıdan yapıştırmasını iste.

## Adımlar
1. Her yorumu sınıflandır: **Soru · Övgü · Eleştiri · Öneri/Fikir · Spam/Hakaret**
2. Cevap taslağı yaz:
   - Soru → kısa ve net cevap; gerekiyorsa ilgili videoya yönlendir
   - Övgü → samimi teşekkür + sohbeti sürdüren bir soru
   - Eleştiri → savunmaya geçmeden, haklı kısmını kabul eden cevap
   - Öneri → teşekkür; iyi fikirse "video fikri" listesine ekle
   - Spam/Hakaret → cevap yazma, "sil / gizle" öner
3. Cevaplar kısa olsun (1–3 cümle), kopyala-yapıştır yapılabilir olsun.

## Çıktı
- Tablo: Yorum | Tür | Önerilen cevap
- **Sabitlenecek yorum** önerisi (en çok etkileşim getirecek olan)
- **Yorumlardan çıkan video fikirleri** listesi (`youtube-haftalik-plan` için)

## Kurallar
- Kişisel veri isteme, tartışmaya girme, sahte vaat verme.
- Cevaplar kullanıcı onayı olmadan hiçbir yere gönderilmez.
