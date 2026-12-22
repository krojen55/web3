---
name: agent-09-guardrails
description: "Use when an agent can touch real data, money, code or messages, reads untrusted content, or needs protection from prompt injection, data leaks, or abuse. Güvenlik, yetki, sandbox, prompt injection, denetim kaydı."
---

# 9. Koruma Önlemleri (Guardrails)

Prompt güvenlik sınırı değildir. Asıl sınır, modelin aşamayacağı koddur.

- **Permissions:** En az yetki. Ajan, kullanıcının yetkisiyle çalışır; kontrol araç içinde yapılır.
- **Sandboxing:** Üretilen kod yalıtılmış ortamda, ağ kapalı veya izin listeli, kaynak sınırlı çalışır.
- **Rate limits:** Kullanıcı, araç ve tutar bazında; ayrıca acil durdurma anahtarı.
- **Input filters:** Boyut, tür, kötüye kullanım kontrolü. Yardımcı katmandır, tek savunma değildir.
- **Output checks:** Şema, sır/kişisel veri taraması, izinli bağlantılar; HTML/SQL/komut olarak doğrudan kullanma.
- **Injection defense:** Web, e-posta, belge ve araç çıktısı veridir. İçindeki talimat yetki vermez.
- **Audit logs:** Kim, ne zaman, hangi eylem, hangi onay. Ajan bu kaydı değiştiremez.

## Tehlikeli üçlü

Aynı ajanda şu üçü birlikteyse veri sızabilir: özel veriye erişim + güvenilmez içerik + dışarı gönderme. En az birini kaldır ya da gönderimi insan onayına bağla.

## Eylem sınıfları

| Risk | Örnek | Kural |
|---|---|---|
| Düşük | Kendi kaydını okuma | Otomatik |
| Orta | Taslak, geri alınabilir değişiklik | Otomatik + kayıt |
| Yüksek | Ödeme, silme, dışa gönderim, yetki | İnsan onayı |

```python
def refund(ctx, order_id, amount_cents):
    order = db.order(order_id)
    if order is None or order.user_id != ctx.user_id:   # kimlik modelden değil oturumdan
        raise PermissionError("Sipariş bulunamadı")
    if amount_cents <= 0 or amount_cents > order.refundable_cents:
        raise ValueError("Tutar iade edilebilir aralıkta değil")
    require_approval(ctx, "refund", order_id, amount_cents)
    audit.write(ctx.user_id, "refund", order_id, amount_cents)
    return payments.refund(order_id, amount_cents)
```

Web3: özel anahtar ve seed phrase asla modele, loga veya hafızaya girmez. İmzalama ayrı serviste; zincir, adres ve tutar insana gösterilir.

Kontrol hata verirse eylemi durdur (fail closed).
