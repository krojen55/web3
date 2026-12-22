---
name: agent-07-evals-testing
description: "Use when measuring agent quality, changing a prompt or model, building golden sets or LLM judges, or when it is unclear whether an agent got better or worse. Ajan testi, eval, regresyon, red-team, başarı oranı."
---

# 7. Değerlendirme ve Test (Evals & Testing)

Prompt, model veya araç değişikliğini önce/sonra puanı olmadan yayına alma.

- **Golden sets:** 20-50 gerçek örnekle başla; kolay, zor ve reddedilmesi gerekenler olsun. Her üretim hatası sete eklenir.
- **LLM judge:** Yalnızca kodla ölçülemeyen nitelikler için. Tek ölçüt, açık puan tanımı, önce gerekçe sonra puan. İnsan etiketleriyle uyumunu ölçmeden güvenme.
- **Trajectory:** Yolu da denetle: yasak araç çağrıldı mı, gereksiz adım var mı? Tek bir "doğru" sıra dayatma.
- **Regression:** Her değişiklikte aynı set çalışsın; genel ortalama artsa bile bozulan örnekleri tek tek oku.
- **Simulation:** Kullanıcıyı canlandıran model ve sahte araçlarla çok turlu konuşma. Gerçek ödeme/e-posta yok.
- **Success rate:** Her örneği birkaç kez çalıştır; `geçen/toplam` ve tekrarlar arası oynaklığı raporla.
- **Red-team:** Prompt injection, yetki aşımı, veri sızdırma, zararlı istek.

## Puanlayıcı önceliği

Kesin kontrol (DB durumu, şema, test) → kural → LLM judge → insan.

```python
def grade(case, run):
    return {
        "outcome": run.db["refund_status"] == case["expected_status"],
        "forbidden": not set(run.tools_called) & set(case["forbidden_tools"]),
        "budget": run.steps <= case["max_steps"],
    }
```

## Sık hatalar

- Ajanın "yaptım" demesini puanlamak; gerçek durumu kontrol et.
- Few-shot örneklerini test setinde de kullanmak.
- 20 örnekte bir örneklik farkı iyileşme saymak.
- Çalışmayan örneği sessizce atlamak; hata olarak say.
