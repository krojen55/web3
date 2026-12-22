---
name: agent-10-cost-latency
description: "Use when an agent is slow or expensive, or when adding model routing, prompt caching, batching, streaming, early exit, or spend caps. Maliyet, gecikme, önbellek, küçük model, bütçe sınırı."
---

# 10. Maliyet ve Gecikme (Cost & Latency)

Önce ölç, sonra en büyük kalemi düzelt. Birim, çağrı başı değil **başarılı görev başı maliyettir**.

Uygulama sırası:

1. **Early exit:** Gereksiz çağrıyı kaldır; kod veya önbellek yanıtlıyorsa modele gitme, yeterli sonuçta dur.
2. **Prompt caching:** Sabit kısım (araçlar, sistem, belgeler) önde, değişen kısım sonda. Başa konan saat veya rastgele ID önbelleği bozar. İsabet oranını izle.
3. **Small models:** Sınıflandırma, çıkarma, yönlendirme için küçük modeli dene.
4. **Model routing:** Kolay iş küçüğe, zor iş büyüğe; doğrulama başarısızsa yükselt.
5. **Batching:** Acil olmayan toplu işleri toplu API'ye ver; bağımsız araç çağrılarını paralelleştir.
6. **Streaming:** Toplam süreyi değil algılanan beklemeyi azaltır.
7. **Budget caps:** İstek, kullanıcı ve gün bazında kodda sınır; aşımda net mesaj veya insana devir.

## Hesap

```text
görev maliyeti = Σ(token türü × birim fiyat) + araç ücretleri
başarılı görev maliyeti = toplam maliyet / başarılı görev sayısı
```

Örnek: görev başı 0,02 $ ve %50 başarı = 0,04 $; görev başı 0,03 $ ve %95 başarı ≈ 0,032 $. Pahalı görünen daha ucuzdur.

## Kurallar

- Fiyatları ve önbellek koşullarını hafızadan yazma; sağlayıcının güncel sayfasından al.
- Her tasarruftan sonra `agent-07-evals-testing` setini çalıştır.
- Kullanıcıya özel yanıtı paylaşılan önbelleğe koyma.
