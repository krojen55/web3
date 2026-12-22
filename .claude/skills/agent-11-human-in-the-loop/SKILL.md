---
name: agent-11-human-in-the-loop
description: "Use when an agent needs human approval, escalation, overrides, review queues, confidence thresholds, or handover to a person. İnsan onayı, devretme, eskalasyon, geri bildirim, inceleme kuyruğu."
---

# 11. İnsan Denetimi (Human-in-the-Loop)

İnsana geri alınamaz veya belirsiz kararlarda, karar vermeye yetecek bilgiyle git. Her şeyi sormak, okunmadan onaylamaya yol açar.

- **Approvals:** Kesin eylemi göster (alıcı, tutar, içerik). Onay yalnızca o argümanlar için geçerlidir; değişirse yeniden sorulur. Yanıtsızlık onay değildir.
- **Escalation:** Tetikleyiciler: kullanıcı insan istedi, yetki yetmiyor, iki deneme başarısız, hukuk/sağlık/güvenlik konusu.
- **Feedback loops:** İnsan düzeltmesini nedeni ile kaydet, eval setine ekle.
- **Overrides:** İnsan durdurabilir, düzeltebilir, devralabilir; ajan bunu geri çevirmez.
- **Confidence thresholds:** Modelin söylediği "%90 eminim" ölçü değildir. Doğrulayıcı sonucu veya etiketli veriyle ayarlanmış puan kullan.
- **Review queues:** Riske ve bekleme süresine göre sırala; sahibi ve süre hedefi olsun. Otomatik geçenlerden de örneklem incele.
- **Handover notes:** Devralan kişi konuşmayı baştan okumak zorunda kalmasın.

## Devir notu

```text
İstek: ORD-42 için çift çekim iadesi
Doğrulanan: İki çekim var (12 Oca 10:02 ve 10:03)
Denenen: Otomatik iade → yetki sınırını aşıyor
Belirsiz: İkinci çekim provizyon olabilir
Gereken karar: 480 TL iadeyi onayla / reddet
Müşteriye söylenen: "Bir temsilci inceleyecek" (süre sözü verilmedi)
```

## Akış

Durumu kaydet → onay iste → bekle → onay gelince koşulları yeniden kontrol et → bir kez uygula → sonucu bildir.

Onay beklerken dünya değişmiş olabilir; eski onayla körlemesine çalıştırma.
