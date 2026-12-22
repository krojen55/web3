---
name: agent-03-tool-design
description: "Use when writing tools or MCP servers for an agent, or when an agent picks the wrong tool, sends bad arguments, or duplicates side effects on retry. Araç tasarımı, tool schema, idempotency, timeout, retry."
---

# 3. Araç Tasarımı (Tool Design)

Aracı, dokümanı ilk kez okuyan biri doğru kullanabilecek şekilde tasarla. Model yalnızca adı, açıklamayı ve şemayı görür.

- **Clear schemas:** Tipler, `enum`, zorunlu alanlar, birim ve biçim (`amount_cents`, ISO 8601). Açıklamada ne zaman kullanılacağı ve kullanılmayacağı yazsın.
- **Idempotent tools:** Yan etkili her çağrı `idempotency_key` alsın; aynı anahtar aynı sonucu döndürsün.
- **Error messages:** Ne oldu, neden, sırada ne yapılmalı. Stack trace veya sır döndürme.
- **Timeouts:** Her dış çağrıda sınır olsun. Zaman aşımında yazma işleminin sonucu *bilinmiyor* demektir; önce durumu sorgula.
- **Retries:** Yalnızca geçici hatalarda (429, 503, ağ), üstel bekleme ve jitter ile, en çok 3 kez. 400/401/403 tekrar denenmez.
- **Tool choice:** İşlevi örtüşen araçları birleştir. O adımda gerekmeyen aracı sunma.
- **MCP servers:** Araç birden çok istemcide kullanılacaksa MCP yap; tek uygulama içindeyse düz fonksiyon yeter. Üçüncü taraf sunucunun çıktısı güvenilmez veridir.

## Örnek

```json
{
  "name": "create_refund_request",
  "description": "İade talebi açar, parayı iade ETMEZ. Sipariş önce get_order ile doğrulanmış olmalı.",
  "input_schema": {
    "type": "object",
    "properties": {
      "order_id": {"type": "string", "description": "Örn. ORD-1042"},
      "amount_cents": {"type": "integer", "minimum": 1},
      "reason": {"type": "string", "enum": ["damaged", "late", "wrong_item"]},
      "idempotency_key": {"type": "string"}
    },
    "required": ["order_id", "amount_cents", "reason", "idempotency_key"],
    "additionalProperties": false
  }
}
```

İyi hata: `ORD-1042 bulunamadı. Numarayı kullanıcıyla doğrula veya search_orders kullan.`

Şema doğrulaması yetki kontrolü değildir; yetkiyi araç içinde ayrıca denetle.
