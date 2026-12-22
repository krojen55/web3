---
name: agent-08-observability
description: "Use when an agent fails in production and nobody can tell why, or when adding tracing, spans, token and latency metrics, tool logs, replays, or dashboards. Gözlemlenebilirlik, izleme, trace, OpenTelemetry."
---

# 8. Gözlemlenebilirlik (Observability)

Hedef: tek bir `trace_id` ile ajanın neyi neden yaptığını baştan sona görebilmek.

- **Traces:** Kullanıcı isteği başına bir iz; alt ajanlara da aynı `trace_id` geçer.
- **Spans:** Her model çağrısı, araç çağrısı ve getirme ayrı span; üst-alt ilişkisi korunur.
- **Token usage:** Girdi, çıktı, önbellek okuma/yazma ayrı; görev ve müşteri bazında topla.
- **Latency:** p50 ve p95; ilk token süresi ile toplam süre ayrı.
- **Tool logs:** Ad, maskelenmiş argüman, durum, süre, deneme sayısı.
- **Replays:** Model/prompt/araç sürümü ve araç yanıtlarını sakla. Tekrar oynatmada kayıtlı yanıtı kullan, yan etkili aracı yeniden çağırma.
- **Dashboards:** Başarı oranı, hata oranı, p95, görev başı maliyet, insana devir oranı.

## Span örneği

```json
{"trace_id": "t_9f", "span_id": "s_4", "parent_id": "s_1",
 "kind": "tool", "name": "get_order", "status": "timeout",
 "duration_ms": 5000, "attempt": 2,
 "prompt_version": "v14", "args": {"order_id": "ORD-42", "email": "[MASKED]"}}
```

## Kurallar

- Sırları ve kişisel veriyi kaydetmeden **önce** maskele; saklama süresi belirle.
- Hatalı izlerin hepsini, başarılıların örneğini sakla.
- Alarmı sabit sayıya değil kullanıcı etkisine bağla (başarı düştü, maliyet fırladı).
- Mümkünse OpenTelemetry kullan; özel biçim uydurma.
- İncelenen her hatalı iz `agent-07-evals-testing` setine örnek olur.
