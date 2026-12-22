---
name: agent-02-planning
description: "Use when an agent must take multiple steps, loops forever, stops too early, repeats failed actions, or needs a ReAct or plan-and-execute loop. Ajan planlama, görev bölme, adım bütçesi, durma kuralı."
---

# 2. Planlama (Planning)

Döngüyü model değil kod sınırlar: her döngüde adım bütçesi ve durma kuralı bulunur.

## Desen seçimi

| Durum | Desen |
|---|---|
| Sonraki adım önceki sonuca bağlı | **ReAct loop:** düşün → yap → gözlemle |
| Adımlar baştan belli, iş uzun | **Plan & execute:** planı yaz, uygula, sapınca yeniden planla |
| Çıktı ölçülebilir bir ölçütle denetlenebiliyor | **Reflection:** üret → denetle → düzelt, en çok 2 tur |

## Kurallar

- **Task breakdown:** Her alt görevin tek çıktısı ve kendi bitiş kontrolü olsun.
- **Backtracking:** Aynı eylem aynı argümanla iki kez başarısızsa üçüncüyü deneme; son sağlam duruma dön, başka yol seç.
- **Step budgets:** Adım, token ve süre için ayrı üst sınır koy.
- **Stop rules:** Bitti, bütçe doldu, ilerleme yok, insan gerekli. Her biri ayrı durum kodu döndürsün.

```python
def run(agent, state, max_steps=12):
    seen = {}
    for _ in range(max_steps):
        action = agent.next(state)
        if action.is_final:
            return "done", action.output
        key = (action.tool, repr(sorted(action.args.items())))
        if seen.get(key, 0) >= 2:      # aynı başarısız çağrıda takılma
            return "stuck", state
        result = agent.execute(action)
        if not result.ok:
            seen[key] = seen.get(key, 0) + 1
        state = state.add(action, result)
    return "budget_exhausted", state   # başarı gibi raporlama
```

## Sık hatalar

- Bütçe dolunca yarım sonucu tamamlanmış gibi sunmak.
- Dış denetim olmadan "kendini kontrol et" demek; test, şema veya kaynakla denetle.
