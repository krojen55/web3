---
name: agent-01-task-framing
description: "Use when starting a new AI agent, when an agent's goal or scope is vague, or when nobody can say what counts as success or done. Yeni ajan tanımlama, görev çerçeveleme, hedef, kapsam, başarı ölçütü."
---

# 1. Görev Çerçeveleme (Task Framing)

Ajanın ne yapacağı, ne yapmayacağı ve ne zaman biteceği yazılı değilse kod yazma. Çıktı, aşağıdaki yedi alanı dolu bir görev kartıdır.

| Alan | Yazılacak şey |
|---|---|
| Goal definition | Tek cümle: kimin hangi sorunu, hangi sonuçla çözülüyor |
| Success criteria | Ölçülebilir eşik ve ölçüldüğü veri kümesi |
| Scope limits | Yapacakları ve açıkça yapmayacakları |
| Done conditions | Kodla kontrol edilebilen bitiş durumu |
| Edge cases | Eksik, çelişkili, yinelenen, yetkisiz girdiler |
| User intent | Kullanıcının söylediği ile istediği ayrışınca ne yapılacağı |
| Failure modes | Olası hata, etkisi, ajanın vereceği tepki |

## Örnek

- **Goal:** Müşterinin sipariş durumu sorusunu temsilciye gerek kalmadan yanıtlamak.
- **Success:** 200 gerçek konuşmalık sette %95 doğru çözüm, sıfır yanlış iade.
- **Scope:** Sipariş okur, iade talebi açar. İade onaylamaz, fiyat değiştirmez.
- **Done:** Yanıt gönderildi ve kayıt `resolved` ya da `escalated`.
- **Edge:** Sipariş numarası yok; numara başka müşteriye ait.
- **Intent:** "Siparişim nerede" sorusu gecikme şikâyetiyse önce gecikmeyi açıkla.
- **Failure:** Sipariş API'si kapalı → tahmin yürütme, durumu söyle, insana devret.

## Kontrol

- Sabit adımlı bir betik işi çözüyorsa ajan kurma.
- Eşikleri bilmiyorsan uydurma; kullanıcıya sor veya "varsayım" diye işaretle.
- Success criteria doğrudan `agent-07-evals-testing` setine dönüşmeli.
