---
name: agent-06-orchestration
description: "Use when choosing between a workflow, a single agent, and multi-agent, or when designing routers, handoffs, sub-agents, A2A, shared state, or parallel runs. Orkestrasyon, iş akışı, çoklu ajan, devir."
---

# 6. Orkestrasyon (Orchestration)

En basit yapıdan başla; bir üst basamağa ancak ölçülmüş bir yetersizlik varsa çık.

| Yapı | Ne zaman |
|---|---|
| **Workflow** (her seferinde aynı yol) | Adımlar önceden biliniyor |
| **Agent** (sonraki adımı kendi seçer) | Yol girdiye göre değişiyor |
| **Multi-agent** (işi devreder) | Ayrı bağlam, yetki veya gerçek paralellik gerekiyor |

## Yapı taşları

- **Workflows:** Akış kodda, model yalnızca karar noktalarında.
- **Routers:** Sınıflandır ve yönlendir; "emin değilim" rotası mutlaka olsun.
- **Handoffs:** Kontrol tamamen geçer. Konuşma geçmişini değil, yapılandırılmış paketi aktar.
- **Sub-agents:** Kontrol ana ajanda kalır; alt ajan dar görev alır, kısa sonuç döndürür.
- **A2A:** Farklı ekip veya satıcının ajanları için protokol. Aynı süreçte fonksiyon çağrısı yeter.
- **State:** Tek doğruluk kaynağı ve her alanın tek yazarı olsun; adım sonrası kaydet ki kaldığı yerden sürsün.
- **Parallel:** Yalnızca bağımsız işler. Kısmi hatada ne olacağını (bekle, atla, iptal) baştan belirle.

## Devir paketi

```json
{"to": "billing", "goal": "Çift çekimi incele",
 "facts": {"order_id": "ORD-42", "charges": 2},
 "tried": ["get_order"], "constraints": ["iade onaylama"],
 "return": {"status": "done|blocked", "summary": "string"},
 "hops_left": 2}
```

`hops_left` ajanların işi birbirine sonsuza dek paslamasını önler.

## Sık hatalar

- Her role bir ajan açmak: gecikme, maliyet ve bilgi kaybı artar.
- İki ajanın aynı dosyayı veya kaydı aynı anda değiştirmesi.
- Alt ajanın "tamamlandı" demesini kontrol etmeden kabul etmek.
