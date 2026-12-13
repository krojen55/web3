"""BRIXFORGE — 3. hafta modelleri (4–10 Ocak 2027, Kış hayvanları ve araçları).

Kullanım:  python3 modeller/hafta3.py            (hepsi)
           python3 modeller/hafta3.py husky-30
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from olustur import P, yaz, C, agac, lamba, WHITE, SNOW, BROWN, DARK, TAN, RED, GOLD, GREEN, DGREEN, BLUE, BLACK, ORANGE
from hafta1 import (parca, ascii_voksel, ayarla, birlestir, kaydir, kutu, kamera, taban, tekli, sekil_voksel, uydur,
                    SKIN, PINK, GREY, DGREY, ICE, WOOD, DWOOD, CANDY)
from hafta2 import ilk, sirala, kulube_govde, PURPLE, TEAL, SILVER, NAVY, CREAM

ICE2, ICED, FROST = "#a2d2ff", "#6fa8dc", "#e3f2fd"


# ---------------------------------------------------------------- Ortak kalıplar
def yan_yana(gs, bosluk=3):
    """Grupları soldan sağa, aralarında boşluk bırakarak dizer ve ortalar."""
    x = 0
    for g in gs:
        x0, x1, z0, z1, _ = kutu(g)
        kaydir(g, x - x0, -round((z0 + z1) / 2))
        x += (x1 - x0) + bosluk
    for g in gs:
        kaydir(g, -round(x / 2), 0)


def kucuk_karsilastirma(slug, gs, etiket, aciklama, altyazi, sure=(4, 16, 34)):
    yan_yana(gs)
    hepsi = [p for g in gs for p in g]
    cam = kamera(hepsi, 0.92, bak=0.42)
    cam.update({"mode": "sway", "swayDeg": 7})
    a, b, c = etiket
    yaz(slug, {
        "mode": "compare",
        "title": f"{a} vs {b} vs {c}", "title_tr": f"{a}'ya karşı {b}'a karşı {c}" if a == "6" else f"{a}'e karşı {b}'ye karşı {c}",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.4,
        "baseplate": taban(hepsi, 2),
        "camera": cam,
        "finaleLength": 6,
        "description": {"tr": aciklama[0], "en": aciklama[1]},
        "groups": [{"label": e, "label_tr": f"{e} parçalık", "offset": [0, 0], "duration": d, "bricks": g}
                   for e, d, g in zip(etiket, sure, gs)],
        "captions": altyazi,
    })


def buyuk_karsilastirma(slug, g10, g100, g1000, aciklama, altyazi, lookY=6):
    s10, s100, s1000 = (kaydir([dict(p) for p in g10], -16, 16), kaydir([dict(p) for p in g100], 16, 16),
                        kaydir([dict(p) for p in g1000], 0, -8))
    yaz(slug, {
        "mode": "compare",
        "title": "10 vs 100 vs 1,000", "title_tr": "10'a karşı 100'e karşı 1.000",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.0,
        "baseplate": {"w": 52, "d": 52, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 9, "radius": 168, "height": 92, "lookY": lookY, "fov": 30},
        "finaleLength": 4.5,
        "description": {"tr": aciklama[0], "en": aciklama[1]},
        "groups": [
            {"label": "10", "label_tr": "10 parçalık", "offset": [0, 0], "duration": 5, "bricks": s10},
            {"label": "100", "label_tr": "100 parçalık", "offset": [0, 0], "duration": 12, "bricks": s100},
            {"label": "1,000", "label_tr": "1.000 parçalık", "offset": [0, 0], "duration": 21, "bricks": s1000},
        ],
        "captions": altyazi,
    })
    return s10, s100, s1000


def tahmin(slug, b, ne_tr, ne_en, tarif, ipucu, bak=0.6):
    n = len(b)
    yaz(f"{slug}-{n}", {
        "mode": "guess",
        "title": "GUESS THE BRICKS", "title_tr": "PARÇALARI TAHMİN ET",
        "guess": {"show": 15, "count": 5.0},
        "baseplate": taban(b, 2),
        "camera": kamera(b, 1.0, bak=bak),
        "description": {
            "tr": f"Bu {n} parçalık model; {tarif[0]} Videonun sonunda her parça tek tek sayılıyor ve tahminini yorumlara yazanlar doğru cevabı görüyor.",
            "en": f"This {n}-piece model shows {tarif[1]} At the end of the video every piece is counted one by one, so everyone who commented a guess can see the right answer.",
        },
        "bricks": b,
        "captions": [
            C(f"How many bricks in this {ne_en}?", f"Bu {ne_tr} kaç parça var?", at=0.15, dur=4.3),
            C("Comment your guess before the reveal!", "Cevap gelmeden tahminini yorumlara yaz!", at=4.6, dur=5),
            C(ipucu[0], ipucu[1], at=9.8, dur=5),
            C("Okay. Let's count.", "Tamam. Sayalım.", at=15, dur=4.4),
            C("Were you close?", "Yaklaşabildin mi?", finale=1.0, dur=4),
        ],
    })


# ---------------------------------------------------------------- Dört ayaklı hayvan şekli (tilki, husky, kutup tilkisi)
def dort_ayakli(s, renk, koyu, bey, burun_rengi=BLACK, kuyruk_kivrik=True, kulak=1.0):
    gov, ko, be = parca(renk, "Fur", "Kürk"), parca(koyu, "Dark fur", "Koyu kürk"), parca(bey, "White fur", "Beyaz kürk")
    br = parca(burun_rengi, "Nose", "Burun", tek=True)

    def f(x, y, z):
        eb = (x / (1.7 * s)) ** 2 + ((y - 2.6 * s) / (1.6 * s)) ** 2 + (z / (2.8 * s)) ** 2
        hx, hy, hz = x, y - 4.4 * s, z - 2.8 * s
        eh = (hx / (1.5 * s)) ** 2 + (hy / (1.4 * s)) ** 2 + (hz / (1.4 * s)) ** 2
        en_ = (hx / (0.6 * s + 0.3)) ** 2 + ((hy + 0.4 * s) / (0.55 * s + 0.3)) ** 2 + ((hz - 1.6 * s) / (0.9 * s + 0.3)) ** 2
        for sx in (-1, 1):
            kx, ky, kz = x - sx * 0.9 * s, y - 6.0 * s, z - 2.6 * s
            if -0.6 < ky < 1.2 * s * kulak and abs(kx) < (0.7 * s + 0.3) * (1 - ky / (1.3 * s * kulak + 0.3)) and abs(kz) < 0.45 * s + 0.3:
                return ko if ky > 0.6 * s * kulak else gov
        if en_ <= 1:
            return br if hz > 2.2 * s else be
        if eh <= 1:
            if hz > 0.5 * s and hy < -0.1 * s and abs(hx) < 1.0 * s:
                return be
            return gov
        if eb <= 1:
            if z > 1.2 * s and abs(x) < 0.9 * s and y < 3.4 * s:
                return be
            return gov
        for sx in (-1, 1):
            for sz in (-1, 1):
                if abs(x - sx * 1.0 * s) < 0.45 * s + 0.3 and abs(z - sz * 1.6 * s) < 0.45 * s + 0.3 and y < 1.5 * s:
                    return ko
        t = (-z - 2.4 * s) / (3.0 * s)
        if 0 <= t <= 1:
            cy = 2.2 * s + (1.6 if kuyruk_kivrik else 0.6) * s * t
            r = (0.9 * s + 0.3) * math.sin(math.pi * (0.25 + 0.75 * t))
            if x * x + (y - cy) ** 2 <= r * r:
                return be if t > 0.8 else gov
        return None
    m = int(2.2 * s) + 2
    return sekil_voksel(lambda x, y, z: f(-z, y, x), (-int(6 * s) - 2, int(5 * s) + 2), int(7.6 * s / 1.2) + 2, (-m, m))


def hayvan_tekli(slug, n, yap, son_ad, son_renk, aciklama, altyazi, s0=0.5):
    v = uydur(yap, n - 1, s0=s0)
    b = ayarla(v, n - 1)
    sirala(b)
    tepe = max(p["y"] for p in b)
    x0, x1, z0, z1, _ = kutu(b)
    b.append(P("round-plate", round((x0 + x1) / 2), round((z0 + z1) / 2), round(tepe + 1.2, 2), son_renk, son_ad[0], son_ad[1], glow=True))
    tekli(slug, n, f"SADECE {n} PARÇA", b, aciklama, altyazi(b))


# ---------------------------------------------------------------- 1) Kutup tilkisi (35)
def kutup_tilkisi():
    hayvan_tekli("kutup-tilkisi-35", 35, lambda s: dort_ayakli(s, WHITE, "#cfd8e3", FROST), ("Snowflake", "Kar tanesi"), ICE2, (
        "Bu 35 parçalık model; bembeyaz kürkü, kabarık kuyruğu, sivri kulakları ve siyah burnuyla karların içinde yaşayan bir kutup tilkisini anlatıyor. Son parça olan kar tanesi başının üstüne konduğunda parlıyor ve kutup tilkisi karlı ovada avlanmaya hazır hale geliyor.",
        "This 35-piece model shows an arctic fox that lives in the snow, with snow-white fur, a fluffy tail, pointy ears and a black nose. When the snowflake, the very last piece, lands on its head, it starts to glow and the arctic fox is ready to hunt on the snowy plain."),
        lambda b: [C("An arctic fox. Thirty-five bricks.", "Bir kutup tilkisi. Otuz beş parça.", at=0.15),
                   C("White on white… it's hiding in the snow.", "Beyaz üstüne beyaz… karın içinde saklanıyor.", brick=4, dur=4),
                   C("A fluffy tail to keep warm…", "Isınmak için kabarık bir kuyruk…", brick=15, dur=4),
                   C("…and a little black nose.", "…ve minik siyah bir burun.", brick=28, dur=4),
                   C("Can you spot it in the snow?", "Karda fark edebilir misin?", finale=2.2)])


# ---------------------------------------------------------------- 2) Husky (30)
def husky():
    hayvan_tekli("husky-30", 30, lambda s: dort_ayakli(s, "#5c677d", "#2b2d42", WHITE), ("Sled harness bell", "Kızak çanı"), GOLD, (
        "Bu 30 parçalık model; gri-siyah kürkü, beyaz yüzü ve göğsü, dik kulakları ve kıvrık kuyruğuyla kızak çekmeye hazır bir husky köpeğini anlatıyor. Son parça olan kızak çanı takıldığında çan parlıyor ve husky karlı yollara çıkmaya hazır hale geliyor.",
        "This 30-piece model shows a husky ready to pull a sled, with grey and black fur, a white face and chest, pointy ears and a curled tail. When the sled bell, the very last piece, is added, the bell lights up and the husky is ready to hit the snowy trails."),
        lambda b: [C("A husky. Thirty bricks.", "Bir husky. Otuz parça.", at=0.15),
                   C("Four strong legs for the snow…", "Kar için dört güçlü bacak…", brick=1, dur=4),
                   C("…a white chest…", "…beyaz bir göğüs…", brick=ilk(b, "White"), dur=3),
                   C("…and that famous husky face.", "…ve o meşhur husky yüzü.", brick=22, dur=4),
                   C("Who's a good boy?", "Kim uslu bir köpek?", finale=2.2)])


# ---------------------------------------------------------------- 3) Mors (30)
def mors_yap(s):
    gov, koyu, dis = parca("#8d6e63", "Walrus skin", "Mors derisi"), parca("#5d4037", "Flipper", "Yüzgeç"), parca(CREAM, "Tusk", "Diş", tek=True)
    biy = parca("#d7ccc8", "Whiskers", "Bıyık")
    def f(x, y, z):
        eb = (x / (2.0 * s)) ** 2 + ((y - 1.8 * s) / (1.8 * s)) ** 2 + ((z + 0.6 * s) / (2.8 * s)) ** 2
        eh = (x / (1.5 * s)) ** 2 + ((y - 3.4 * s) / (1.3 * s)) ** 2 + ((z - 2.0 * s) / (1.3 * s)) ** 2
        if z > 2.6 * s and y < 3.2 * s and y > 1.0 * s - 0.6 and abs(abs(x) - 0.6 * s) < 0.35 * s + 0.2 and z < 3.6 * s + 0.6:
            return dis
        if eh <= 1:
            return biy if (z > 2.7 * s and y < 3.4 * s) else gov
        if eb <= 1:
            return gov
        if y < 1.2 and abs(x) > 1.4 * s and abs(x) < 2.6 * s + 0.4 and abs(z - 0.8 * s) < 0.8 * s + 0.3:
            return koyu
        if y < 1.2 and abs(x) < 1.6 * s and z < -3.0 * s and z > -4.2 * s - 0.4:
            return koyu
        return None
    m = int(2.8 * s) + 2
    return sekil_voksel(lambda x, y, z: f(-z, y, x), (-int(4.6 * s) - 2, int(4.2 * s) + 2), int(5 * s / 1.2) + 2, (-m, m))


def mors():
    hayvan_tekli("mors-30", 30, mors_yap, ("Fish", "Balık"), BLUE, (
        "Bu 30 parçalık model; kahverengi iri gövdesi, koyu yüzgeçleri, gür bıyıkları ve iki uzun beyaz dişiyle buzların üstünde dinlenen bir morsu anlatıyor. Son parça olan balık başının üstüne konduğunda parlıyor ve mors akşam yemeğine kavuşuyor.",
        "This 30-piece model shows a walrus resting on the ice, with a big brown body, dark flippers, bushy whiskers and two long white tusks. When the fish, the very last piece, lands on its head, it starts to glow and the walrus finally gets its dinner."),
        lambda b: [C("A walrus. Thirty bricks.", "Bir mors. Otuz parça.", at=0.15),
                   C("A big, round body…", "İri, yuvarlak bir gövde…", brick=1, dur=4),
                   C("…flippers…", "…yüzgeçler…", brick=ilk(b, "Flipper"), dur=3),
                   C("…and the best part: the tusks.", "…ve en güzel kısım: dişler.", brick=ilk(b, "Tusk"), dur=4),
                   C("Dinner time!", "Yemek vakti!", finale=2.2)], s0=0.5)


# ---------------------------------------------------------------- 4) Fok (20)
def fok():
    b = [
        P("plate", -1, -2, 0, ICE2, "Ice floe 3×5", "Buz kütlesi 3×5", w=3, d=5),
        P("brick", -1, -1, 0.4, "#9aa5b1", "Seal body 2×3", "Fok gövdesi 2×3", w=2, d=3),
        P("brick", -1, 1, 1.6, "#9aa5b1", "Seal neck 2×1", "Fok boynu 2×1", w=2),
        P("plate", -1, -2, 0.4, "#5c677d", "Tail flipper 2×1", "Kuyruk yüzgeci 2×1", w=2),
        P("plate", -2, 0, 0.4, "#5c677d", "Flipper 1×1", "Yüzgeç 1×1"),
        P("plate", 1, 0, 0.4, "#5c677d", "Flipper 1×1", "Yüzgeç 1×1"),
        P("brick", -1, -1, 1.6, "#bcc5d0", "Seal back 2×2", "Fok sırtı 2×2", w=2, d=2),
        P("brick", -1, 1, 2.8, "#9aa5b1", "Seal head 2×2", "Fok kafası 2×2", w=2, d=2),
        P("plate", -1, 2, 2.8, WHITE, "Snout 2×1", "Burun 2×1", w=2),
        P("round-plate", -1, 2, 4.0, BLACK, "Eye", "Göz"),
        P("round-plate", 0, 2, 4.0, BLACK, "Eye", "Göz"),
        P("round-plate", -0.5, 3, 2.8, BLACK, "Nose", "Burun ucu"),
        P("plate", -1, 2, 3.2, "#bcc5d0", "Whiskers 2×1", "Bıyık 2×1", w=2),
        P("round-plate", -3, 2, 0, ICED, "Ice chunk", "Buz parçası"),
        P("round-plate", 2, -2, 0, ICED, "Ice chunk", "Buz parçası"),
        P("round-plate", 2, 2, 0, WHITE, "Snow pile", "Kar yığını"),
        P("round-plate", -3, -1, 0, BLUE, "Water splash", "Su sıçraması"),
        P("plate", 0, 1, 4.0, "#9aa5b1", "Head top 1×1", "Kafa üstü 1×1"),
        P("round-plate", 2, 0, 0, ORANGE, "Fish", "Balık"),
    ]
    b.append(P("round-brick", -0.5, 1, 4.4, CANDY, "Beach ball", "Plaj topu", glow=True))
    b[-1]["x"] = -1
    assert len(b) == 20, len(b)
    tekli("fok-20", 20, "SADECE 20 PARÇA", b, (
        "Bu 20 parçalık model; buzdan bir kütlenin üstünde uzanan gri gövdesi, yüzgeçleri, beyaz burnu ve bıyıklarıyla sevimli bir foku anlatıyor. Son parça olan top burnunun üstüne konduğunda parlıyor ve fok gösteriye hazır hale geliyor.",
        "This 20-piece model shows a cute seal lying on an ice floe, with a grey body, flippers, a white snout and whiskers. When the ball, the very last piece, lands on its nose, it starts to glow and the seal is ready for the show."),
        [C("A seal. Only twenty bricks.", "Bir fok. Sadece yirmi parça.", at=0.15),
         C("An ice floe to rest on…", "Dinlenecek bir buz kütlesi…", brick=1),
         C("…flippers…", "…yüzgeçler…", brick=ilk(b, "Flipper"), dur=3),
         C("…whiskers. Very important.", "…bıyıklar. Çok önemli.", brick=ilk(b, "Whiskers"), dur=4),
         C("And now… the trick!", "Ve şimdi… gösteri!", finale=2.2)])


# ---------------------------------------------------------------- 5) Eldivenler (16)
def eldiven():
    b = []
    for k, (x, c) in enumerate(((-4, CANDY), (2, BLUE))):
        bx = x + 3 if k == 0 else x - 1
        b += [P("plate", x, 0, 0, WHITE, "Cuff 3×1", "Bilek 3×1", w=3),
              P("brick", x, 0, 0.4, c, "Mitten 3×1", "Eldiven 3×1", w=3),
              P("brick", bx, 0, 1.6, c, "Thumb 1×1", "Başparmak 1×1"),
              P("brick", x, 0, 1.6, c, "Mitten 3×1", "Eldiven 3×1", w=3),
              P("brick", x + (0 if k == 0 else 1), 0, 2.8, c, "Mitten top 2×1", "Eldiven ucu 2×1", w=2),
              P("round-plate", x + 1, -1, 1.6, WHITE, "Snowflake", "Kar tanesi")]
    b += [P("plate", -1, 0, 0, WHITE, "String 3×1", "İp 3×1", w=3), P("round-plate", 0, 0, 0.4, GOLD, "String knot", "İp düğümü"),
          P("round-plate", -3, -1, 0.4, PINK, "Heart patch", "Kalp yaması")]
    b.append(P("star", -0.5, 0, 4.4, GOLD, "Warm glow", "Sıcak ışıltı", glow=True))
    assert len(b) == 16, len(b)
    tekli("eldiven-16", 16, "SADECE 16 PARÇA", b, (
        "Bu 16 parçalık model; beyaz bilekli bir kırmızı ve bir mavi eldiveni, üstlerindeki kar tanelerini ve ikisini birbirine bağlayan ipi anlatıyor. Son parça olan sıcak ışıltı yerine oturduğunda eldivenler parlıyor ve soğuk kış gününe hazır hale geliyor.",
        "This 16-piece model shows a red mitten and a blue mitten with white cuffs, snowflakes on top and a string that ties them together. When the warm glow, the very last piece, is added, the mittens light up and they're ready for a cold winter day."),
        [C("Mittens. Only sixteen bricks.", "Eldivenler. Sadece on altı parça.", at=0.15),
         C("Red on the left…", "Solda kırmızı…", brick=2),
         C("…blue on the right…", "…sağda mavi…", brick=8),
         C("…and a string so you never lose one.", "…ve hiç kaybolmasın diye bir ip.", brick=ilk(b, "String"), dur=4),
         C("Warm hands!", "Eller sıcacık!", finale=2.2)])


# ---------------------------------------------------------------- 6) Kar treni lokomotifi (60'ın altında → 54)
def kar_treni_lokomotif():
    pal = {"W": parca(DGREY, "Wheel", "Tekerlek"), "C": parca(BLACK, "Chassis", "Şasi"), "B": parca(CANDY, "Boiler", "Kazan"),
           "K": parca(NAVY, "Cab", "Kabin"), "R": parca(GOLD, "Gold trim", "Altın süs"), "P": parca(WHITE, "Snow plow", "Kar küreği"),
           "F": parca(BLACK, "Chimney", "Baca"), "N": parca(GOLD, "Cab window", "Kabin camı", glow=True, tek=True)}
    v = ascii_voksel([
        ("b", ["W.W.W.W", ".......", "W.W.W.W"], "x"),
        ("p", ["CCCCCCC", "CCCCCCC", "CCCCCCC"], "x"),
        ("b", ["KKBBBBP", "KKBBBBP", "KKBBBBP"], "x"),
        ("b", ["KKBBBB.", "NKBBBB.", "KKBBBB."], "x"),
        ("p", ["RRRRRR.", "RRRRRR.", "RRRRRR."], "x"),
        ("b", ["KK...F.", "NK...F.", "KK...F."], "x"),
        ("p", ["CC.....", "CC.....", "CC....."], "x"),
    ], pal)
    v["hucre"] = {k: p for k, p in v["hucre"].items() if not (p["en"] == "Chimney" and k[2] != 1)}
    ekler = [P("round-plate", 2, 0, 5.2, GOLD, "Bell", "Çan"), P("round-plate", 3, -1, 0.4, GOLD, "Headlamp", "Far", glow=True)]
    ekler[1]["x"] = 4; ekler[1]["z"] = 0; ekler[1]["y"] = 2.8
    son = P("round-plate", 2, 0, 6.8, WHITE, "Steam puff", "Buhar bulutu", glow=True)
    b = birlestir(v, 54, ekler, son)
    tekli("kar-treni-54", 54, "60 PARÇANIN ALTINDA?", b, (
        "Bu 54 parçalık model; siyah tekerlekleri ve şasisi, kırmızı kazanı, lacivert kabini, altın süsleri, ön tarafındaki kar küreği ve bacasıyla karlı raylarda ilerleyen bir buharlı tren lokomotifini anlatıyor. Son parça olan buhar bulutu bacadan yükseldiğinde far ve kabin camları yanıyor ve lokomotif 60 parçanın altında, altı parça eksikle tamamlanıyor.",
        "This 54-piece model shows a steam train engine on snowy tracks, with black wheels and chassis, a red boiler, a navy cab, gold trim, a snow plow at the front and a chimney. When the steam puff, the very last piece, rises from the chimney, the headlamp and cab windows light up and the engine is finished under 60 pieces, with six to spare."),
        [C("A snow train engine. Under sixty bricks?", "Bir kar treni lokomotifi. Altmış parçanın altında?", at=0.15, dur=3),
         C("Wheels and chassis first…", "Önce tekerlekler ve şasi…", brick=1),
         C("…a red boiler and a cab…", "…kırmızı bir kazan ve kabin…", brick=ilk(b, "Boiler"), dur=4),
         C("…a plow to push the snow. Close…", "…karı itmek için bir kürek. Yaklaştık…", brick=ilk(b, "Snow plow"), dur=4),
         C("Fifty-four. Six to spare!", "Elli dört. Altı parça arttı!", finale=2.1, dur=2.9)],
        done=("MADE IT!", "BAŞARDIK!"), ekstra={"title": "UNDER 60 BRICKS?", "counterMax": 60, "counterColors": True})


# ---------------------------------------------------------------- 7) Kar motosikleti (50'nin altında → 46)
def kar_motoru():
    pal = {"S": parca(SILVER, "Ski", "Kayak"), "T": parca(DARK, "Track", "Palet"), "B": parca(ORANGE, "Body", "Gövde"),
           "Y": parca(BLACK, "Seat", "Koltuk"), "G": parca(ICE2, "Windshield", "Ön cam"), "H": parca(DGREY, "Handlebar", "Gidon"),
           "L": parca(GOLD, "Headlight", "Far", glow=True, tek=True)}
    v = ascii_voksel([
        ("p", ["......SS", "TTTT....", "TTTT....", "......SS"], "x"),
        ("b", ["BBBBBBB.", "BBBBBBBB", "BBBBBBBB", "BBBBBBB."], "x"),
        ("b", ["YYYYBBB.", "YYYYBBBL", "YYYYBBBL", "YYYYBBB."], "x"),
        ("b", [".....H..", ".....GG.", ".....GG.", ".....H.."], "x"),
        ("p", [".....HH.", "......G.", "......G.", ".....HH."], "x"),
    ], pal)
    son = P("round-brick", -2, -1, 3.6, CANDY, "Rider helmet", "Sürücü kaskı", glow=True)
    b = birlestir(v, 46, [P("brick", -2, -1, 2.4 + 0.0, NAVY, "Rider 1×1", "Sürücü 1×1")], son)
    b[-2]["y"] = 3.6 - 1.2 + 1.2; b[-1]["y"] = round(b[-2]["y"] + 1.2, 2)
    tekli("kar-motoru-46", 46, "50 PARÇANIN ALTINDA?", b, (
        "Bu 46 parçalık model; gümüş kayakları, koyu paleti, turuncu gövdesi, siyah koltuğu, ön camı ve gidonuyla karlı tepelerde hız yapan bir kar motosikletini anlatıyor. Son parça olan sürücünün kaskı takıldığında farlar yanıyor ve kar motosikleti 50 parçanın altında, dört parça eksikle tamamlanıyor.",
        "This 46-piece model shows a snowmobile racing over snowy hills, with silver skis, a dark track, an orange body, a black seat, a windshield and handlebars. When the rider's helmet, the very last piece, is added, the headlights turn on and the snowmobile is finished under 50 pieces, with four to spare."),
        [C("A snowmobile. Under fifty bricks?", "Bir kar motosikleti. Elli parçanın altında?", at=0.15, dur=3),
         C("Skis and a track first…", "Önce kayaklar ve palet…", brick=1),
         C("…an orange body…", "…turuncu bir gövde…", brick=ilk(b, "Body")),
         C("…windshield and handlebars. Almost…", "…ön cam ve gidon. Neredeyse…", brick=ilk(b, "Windshield"), dur=4),
         C("Forty-six. Four to spare!", "Kırk altı. Dört parça arttı!", finale=2.1, dur=2.9)],
        done=("MADE IT!", "BAŞARDIK!"), ekstra={"title": "UNDER 50 BRICKS?", "counterMax": 50, "counterColors": True})


# ---------------------------------------------------------------- 8) Telesiyej (40)
def telesiyej():
    b = []
    for x in (-5, 5):
        b.append(P("plate", x - 1, -1, 0, DGREY, "Pylon base 3×3", "Direk tabanı 3×3", w=3, d=3))
        for k in range(4):
            b.append(P("brick", x, 0, 0.4 + 1.2 * k, "#ffb703" if k % 2 else DGREY, "Pylon 1×1", "Direk 1×1"))
        b.append(P("plate", x - 1, 0, 5.2, DGREY, "Cross arm 3×1", "Travers 3×1", w=3))
    b.append(P("plate", -6, -1, 5.6, BLACK, "Cable 6×1", "Halat 6×1", w=6))
    b.append(P("plate", 0, -1, 5.6, BLACK, "Cable 7×1", "Halat 7×1", w=7))
    b.append(P("plate", -6, 1, 5.6, BLACK, "Cable 6×1", "Halat 6×1", w=6))
    b.append(P("plate", 0, 1, 5.6, BLACK, "Cable 7×1", "Halat 7×1", w=7))
    for x, z, c in ((-3, -1, CANDY), (2, 1, BLUE)):
        b += [P("round-brick", x, z, 4.4, DGREY, "Chair hanger", "Koltuk askısı"),
              P("plate", x - 0.5, z, 2.8 + 1.2, c, "Chair seat 2×1", "Koltuk oturağı 2×1", w=2),
              P("brick", x - 0.5, z, 2.8, c, "Chair back 2×1", "Koltuk sırtı 2×1", w=2),
              P("brick", x - 0.5, z, 1.6, NAVY, "Skier 1×1", "Kayakçı 1×1"),
              P("round-plate", x + 0.5, z, 1.6, SKIN, "Skier head", "Kayakçı kafası")]
    for p in b:
        if p["name"].startswith("Chair seat"):
            p["y"] = 2.4
        if p["name"].startswith("Chair back"):
            p["y"] = 2.8; p["type"] = "plate"
        if p["name"].startswith("Skier 1"):
            p["y"] = 2.8
        if p["name"].startswith("Skier head"):
            p["y"] = 3.2; p["type"] = "round-brick"
    for x, z in ((-8, 3), (8, -3), (8, 3), (-3, 4)):
        b += [P("brick", x, z, 0, BROWN, "Tree trunk 1×1", "Ağaç gövdesi 1×1"),
              P("plate", x - 1, z - 1, 1.2, DGREEN, "Branches 3×3", "Dallar 3×3", w=3, d=3),
              P("round-brick", x, z, 1.6, GREEN, "Treetop", "Ağaç tepesi")]
    b.append(P("plate", -8, -3, 0, ICE2, "Ski sign 1×1", "Kayak tabelası 1×1"))
    sirala(b)
    b.append(P("star", -0.5, 0, 6.4, GOLD, "Summit light", "Zirve ışığı", glow=True))
    b[-1]["x"] = 5
    assert len(b) == 40, len(b)
    tekli("telesiyej-40", 40, "SADECE 40 PARÇA", b, (
        "Bu 40 parçalık model; sarı-gri çizgili iki direği, aralarındaki halatları, kırmızı ve mavi koltuklarda oturan kayakçıları ve karlı yamaçtaki çam ağaçlarıyla bir telesiyej hattını anlatıyor. Son parça olan zirve ışığı yandığında telesiyej kayakçıları dağın tepesine taşımaya hazır hale geliyor.",
        "This 40-piece model shows a ski lift with two yellow and grey striped towers, cables between them, skiers sitting on red and blue chairs and pine trees on the snowy slope. When the summit light, the very last piece, turns on, the ski lift is ready to carry skiers to the top of the mountain."),
        [C("A ski lift. Forty bricks.", "Bir telesiyej. Kırk parça.", at=0.15),
         C("Two towers first…", "Önce iki direk…", brick=1),
         C("…cables across…", "…aralarına halatlar…", brick=ilk(b, "Cable"), dur=3),
         C("…and two chairs for the skiers.", "…ve kayakçılar için iki koltuk.", brick=ilk(b, "Chair"), dur=4),
         C("Next stop: the summit!", "Sonraki durak: zirve!", finale=2.2)], kat=1.05)


# ---------------------------------------------------------------- 9) Tahmin: buz şatosu kapısı
def buz_kapisi():
    duvar, kose, kp = parca(ICE2, "Ice wall", "Buz duvar"), parca(ICED, "Ice tower", "Buz kule"), parca(FROST, "Gate arch", "Kapı kemeri")
    kapi = parca("#457b9d", "Gate", "Kapı")
    hucre = {}
    W = 14
    for L in range(7):
        for i in range(W):
            for j in range(2):
                kule = i < 3 or i >= W - 3
                if L >= 5 and not kule:
                    if L == 5 and i % 2 == 0:
                        hucre[(L, i, j)] = duvar
                    continue
                if kule:
                    hucre[(L, i, j + (0 if j == 0 else 0))] = kose
                elif 5 <= i <= 8 and L < 3:
                    if j == 1 and L < 3:
                        hucre[(L, i, j)] = kapi
                elif 5 <= i <= 8 and L == 3:
                    hucre[(L, i, j)] = kp
                else:
                    hucre[(L, i, j)] = duvar
    for L in range(7, 9):
        for i in list(range(3)) + list(range(W - 3, W)):
            for j in range(2):
                if L == 8 and (i % 2 == 1):
                    continue
                hucre[(L, i, j)] = kose
    v = {"hucre": hucre, "tip": ["b"] * 9, "y": [round(1.2 * L, 2) for L in range(9)], "yon": [None] * 9, "ox": -W // 2, "oz": -1}
    b = ayarla(v, None, maxl=4, oran=0.15)
    ek = []
    for x in (-8, 7):
        lamba(ek, x, 3)
    for x, z in ((-10, -2), (9, -2)):
        agac(ek, x, z, 3)
    for x in (-3, 2):
        ek += [P("brick", x, 3, 0, BLUE, "Guard 1×1", "Muhafız 1×1"), P("brick", x, 3, 1.2, BLUE, "Guard coat 1×1", "Muhafız montu 1×1"),
               P("round-brick", x, 3, 2.4, SKIN, "Guard head", "Muhafız kafası"), P("round-plate", x, 3, 3.6, WHITE, "Guard hat", "Muhafız şapkası")]
    for z in (2, 3, 4):
        ek.append(P("plate", -2, z, 0, FROST, "Ice path 4×1", "Buz yol 4×1", w=4))
    b += ek
    sirala(b)
    for x in (-6, 5):
        b.append(P("round-plate", x, 0, 10.8, ICE2, "Tower flag", "Kule bayrağı", glow=True))
    b.append(P("star", -0.5, 0, 9.0, GOLD, "Gate crystal", "Kapı kristali", glow=True))
    b[-1]["y"] = 7.2
    tahmin("tahmin-buz-kapisi", b, "buz şatosu kapısında", "ice castle gate", (
        "buzdan duvarları, iki yanındaki kuleleri, mavi kapısı, kapı kemeri, kapıyı bekleyen muhafızları, buz yolu, lambaları ve çam ağaçlarıyla bir buz şatosunun giriş kapısını anlatıyor.",
        "the gate of an ice castle with ice walls, a tower on each side, a blue gate, an arch, guards at the door, an icy path, lamps and pine trees."),
        ("Don't forget the guards… every piece counts.", "Muhafızları unutma… her parça sayılır."))


# ---------------------------------------------------------------- 10) Tahmin: dağ evi
def dag_evi():
    v = kulube_govde(10, 7, 4, 5, "#8b5a2b", "#5a3418", "#6d2e46")
    b = ayarla(v, None, maxl=6, oran=0.0)
    ek = []
    for x, z in ((-9, -4), (8, -5), (-9, 4)):
        agac(ek, x, z, 3)
    ek += [P("plate", -1, 5, 0, WOOD, "Porch 4×2", "Veranda 4×2", w=4, d=2), P("brick", 4, 5, 0, DWOOD, "Firewood 2×1", "Odun 2×1", w=2),
           P("brick", 4, 5, 1.2, BROWN, "Firewood 2×1", "Odun 2×1", w=2), P("round-brick", 8, 4, 0, WHITE, "Snowman", "Kardan adam"),
           P("round-brick", 8, 4, 1.2, WHITE, "Snowman", "Kardan adam"), P("round-plate", 8, 4, 2.4, BLACK, "Snowman hat", "Kardan adam şapkası")]
    lamba(ek, -4, 6)
    b += ek
    sirala(b)
    tepe = max(p["y"] for p in b)
    b.append(P("round-brick", 3, -2, round(tepe, 2), "#7d2e1f", "Chimney", "Baca"))
    b.append(P("round-plate", 3, -2, round(tepe + 1.2, 2), WHITE, "Chimney smoke", "Baca dumanı", glow=True))
    tahmin("tahmin-dag-evi", b, "dağ evinde", "mountain cabin", (
        "kütük duvarları, ışıklı pencereleri, karla kaplı bordo çatısı, ahşap verandası, odun yığını, kardan adamı, sokak lambası ve çam ağaçlarıyla karlı bir dağdaki sıcacık bir evi anlatıyor.",
        "a cozy cabin on a snowy mountain with log walls, glowing windows, a burgundy snow-covered roof, a wooden porch, a pile of firewood, a snowman, a street lamp and pine trees."),
        ("The firewood counts too… careful.", "Odunlar da sayılır… dikkat."))


# ---------------------------------------------------------------- 11) Deniz feneri 10 / 100 / 1.000
def fener_yap(s, ada=True):
    k, b_ = parca(CANDY, "Red stripe", "Kırmızı şerit"), parca(WHITE, "White stripe", "Beyaz şerit")
    cam = parca(GOLD, "Lamp room", "Fener odası", glow=True); cati = parca(DARK, "Lamp roof", "Fener çatısı")
    balk = parca(DGREY, "Balcony", "Balkon"); kaya = parca("#6c757d", "Rock", "Kaya"); kum = parca("#e9d8a6", "Sand", "Kum")
    H, R0, R1 = 11 * s, 2.4 * s, 1.6 * s
    def f(x, y, z):
        r = math.hypot(x, z)
        y0 = 1.2 * s if ada else 0
        if ada and y < y0:
            if r < 5.2 * s * (1 - 0.5 * y / max(y0, 0.1)):
                return kaya if (int(x * 1.3 + z * 2.1) % 3) else kum
            return None
        yy = y - y0
        if yy < H:
            rr = R0 + (R1 - R0) * yy / H
            if rr - 1.1 < r <= rr:
                return k if int(yy / (1.8 * s + 0.6)) % 2 == 0 else b_
            return None
        if yy < H + 1.2:
            return balk if r <= R1 + 0.9 else None
        if yy < H + 1.2 + 1.8 * s:
            return cam if r <= R1 * 0.8 + 0.2 else None
        if yy < H + 1.2 + 1.8 * s + 1.8 * s:
            t = (yy - H - 1.2 - 1.8 * s) / (1.8 * s)
            return cati if r <= (R1 * 0.85 + 0.3) * (1 - t) + 0.2 else None
        return None
    m = int(5.2 * s) + 2
    return sekil_voksel(f, (-m, m), int((H + 1.2 + 3.6 * s + 1.2 * s) / 1.2) + 2, (-m, m))


def fener_10():
    return [
        P("plate", -1, -1, 0, "#6c757d", "Rock 3×3", "Kaya 3×3", w=3, d=3),
        P("brick", -0.5, -0.5, 0.4, CANDY, "Red stripe 2×2", "Kırmızı şerit 2×2", w=2, d=2),
        P("brick", -0.5, -0.5, 1.6, WHITE, "White stripe 2×2", "Beyaz şerit 2×2", w=2, d=2),
        P("brick", -0.5, -0.5, 2.8, CANDY, "Red stripe 2×2", "Kırmızı şerit 2×2", w=2, d=2),
        P("brick", -0.5, -0.5, 4.0, WHITE, "White stripe 2×2", "Beyaz şerit 2×2", w=2, d=2),
        P("plate", -1, -1, 5.2, DGREY, "Balcony 3×3", "Balkon 3×3", w=3, d=3),
        P("round-brick", 0, 0, 5.6, GOLD, "Lamp room", "Fener odası", glow=True),
        P("round-plate", 0, 0, 6.8, DARK, "Lamp roof", "Fener çatısı"),
        P("round-plate", 2, 1, 0, BLUE, "Wave", "Dalga"),
        P("star", 0, 0, 7.2, GOLD, "Beacon", "Işık", glow=True),
    ]


def fener():
    g10 = fener_10()
    for p in g10:
        if p["x"] == -0.5:
            p["x"] = -1; p["z"] = -1
    g100 = ayarla(uydur(lambda s: fener_yap(s), 99, s0=0.5, adim=0.02), 99)
    g1000 = ayarla(uydur(lambda s: fener_yap(s), 984, s0=1.2, adim=0.03), 984)
    sirala(g100, g1000)
    ek = []
    for x, z in ((10, 9), (-11, 8)):
        ek += [P("brick", x, z, 0, WOOD, "Boat 3×1", "Kayık 3×1", w=3), P("plate", x + 1, z, 1.2, WHITE, "Sail 1×1", "Yelken 1×1"),
               P("brick", x + 1, z, 1.6, WHITE, "Sail 1×1", "Yelken 1×1")]
    for x, z in ((12, -6), (-12, -7), (0, 13), (6, -12)):
        ek += [P("round-plate", x, z, 0, BLUE, "Wave", "Dalga"), P("round-plate", x + 1, z, 0, ICE2, "Wave", "Dalga")]
    ek += [P("round-brick", 7, 6, 1.2, WHITE, "Seagull", "Martı")]
    g1000 = g1000 + ek
    tepe = max(p["y"] for p in g1000)
    g100.append(P("star", -0.5, -0.5, round(max(p["y"] for p in g100) + 1.2, 2), GOLD, "Beacon", "Işık", glow=True))
    g1000.append(P("star", -0.5, -0.5, round(tepe + 1.2, 2), GOLD, "Beacon", "Işık", glow=True))
    assert len(g100) == 100 and len(g1000) == 1000, (len(g100), len(g1000))
    buyuk_karsilastirma("deniz-feneri-10-100-1000", g10, g100, g1000, (
        "Bu videoda aynı deniz feneri üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık fener birkaç kırmızı-beyaz bloktan oluşurken 1.000 parçalık fener kayalık adası, daralan çizgili kulesi, balkonu, parlayan fener odası, kayıkları ve dalgalarıyla bütün bir liman manzarasına dönüşüyor.",
        "In this video the same lighthouse is built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece lighthouse is a few red and white blocks, while the 1,000-piece one becomes a whole harbor scene with a rocky island, a tapering striped tower, a balcony, a glowing lamp room, boats and waves."),
        [C("A lighthouse. Ten, a hundred, a thousand.", "Bir deniz feneri. On, yüz, bin.", at=0.15, dur=3),
         C("Ten bricks… still guides the ships.", "On parça… yine de gemilere yol gösteriyor.", groupDone=0, dur=4),
         C("A hundred gets real stripes and a balcony.", "Yüz parçayla gerçek şeritler ve bir balkon geliyor.", groupDone=1, dur=5),
         C("And a thousand? A whole harbor.", "Peki bin? Koca bir liman.", at=20, dur=6),
         C("Which one would you live in?", "Sen hangisinde yaşardın?", finale=1.2, dur=3.3)], lookY=8)


# ---------------------------------------------------------------- 12) Kar tanesi 6 / 60 / 600
def kar_tanesi_yap(s, kalin=1):
    a, b_ = parca(WHITE, "Snowflake arm", "Kar tanesi kolu"), parca(ICE2, "Ice crystal", "Buz kristali")
    R = 6.0 * s
    def kol(x, z):
        best = 1e9
        for k in range(6):
            t = math.radians(60 * k)
            ux, uz = math.cos(t), math.sin(t)
            along = x * ux + z * uz
            perp = abs(-x * uz + z * ux)
            if 0 <= along <= R:
                d = perp
                # dallar
                for f_ in (0.45, 0.72):
                    bx = along - f_ * R
                    if 0 <= bx <= R * 0.28 * (1 - f_ * 0.6):
                        d = min(d, abs(perp - bx * 1.1))
                best = min(best, d)
        return best
    cy = R + 0.8
    def f(x, y, z):
        if not (0 <= z < kalin):
            return None
        u, w = x, y - cy
        if math.hypot(u, w) < 1.2 * s + 0.4:
            return b_
        if kol(u, w) < 0.55 + 0.25 * s:
            return a if math.hypot(u, w) < R * 0.85 else b_
        return None
    m = int(R) + 2
    return sekil_voksel(f, (-m, m), int((2 * R + 1.6) / 1.2) + 1, (0, kalin))


def kar_tanesi():
    g6 = [P("brick", -1, 0, 0, WHITE, "Arm 2×1", "Kol 2×1", w=2), P("brick", -1, 0, 1.2, ICE2, "Center 2×1", "Merkez 2×1", w=2),
          P("brick", -3, 0, 1.2, WHITE, "Arm 2×1", "Kol 2×1", w=2), P("brick", 1, 0, 1.2, WHITE, "Arm 2×1", "Kol 2×1", w=2),
          P("brick", -1, 0, 2.4, WHITE, "Arm 2×1", "Kol 2×1", w=2), P("round-plate", -0.5, 0, 3.6, GOLD, "Sparkle", "Pırıltı", glow=True)]
    g60 = ayarla(uydur(lambda s: kar_tanesi_yap(s), 60, s0=0.4, adim=0.02), 60)
    g600 = ayarla(uydur(lambda s: kar_tanesi_yap(s, 2), 600, s0=0.8, adim=0.03), 600)
    sirala(g60, g600)
    kucuk_karsilastirma("kar-tanesi-6-60-600", [g6, g60, g600], ("6", "60", "600"), (
        "Bu videoda aynı kar tanesi üç farklı parça bütçesiyle yan yana kuruluyor: 6, 60 ve 600 parça. 6 parçalık kar tanesi basit bir artı işaretine benzerken 600 parçalık olan altı kolu, dalları ve buz kristalleriyle gerçek bir kar tanesine dönüşüyor.",
        "In this video the same snowflake is built side by side with three brick budgets: 6, 60 and 600 pieces. The 6-piece snowflake looks like a simple plus sign, while the 600-piece one turns into a real snowflake with six arms, branches and ice crystals."),
        [C("Same snowflake. Six, sixty, six hundred.", "Aynı kar tanesi. Altı, altmış, altı yüz.", at=0.15, dur=3),
         C("Six bricks… it's a plus sign.", "Altı parça… bir artı işareti.", groupDone=0, dur=4),
         C("Sixty gets all six arms.", "Altmış parçayla altı kolun hepsi geliyor.", groupDone=1, dur=5),
         C("And six hundred? Every branch, every crystal.", "Peki altı yüz? Her dal, her kristal.", at=27, dur=6),
         C("No two snowflakes are the same. Which one is yours?", "Hiçbir kar tanesi aynı değil. Seninki hangisi?", finale=2.4, dur=3.6)])


# ---------------------------------------------------------------- 13) Sıcak hava balonu 5 / 50 / 500
def balon_yap(s):
    renk = [parca(c, en, tr) for c, en, tr in ((CANDY, "Red panel", "Kırmızı panel"), (GOLD, "Yellow panel", "Sarı panel"),
                                                 (BLUE, "Blue panel", "Mavi panel"), (WHITE, "White panel", "Beyaz panel"))]
    sepet, ip = parca(WOOD, "Basket", "Sepet"), parca(DARK, "Rope", "Halat", tek=True)
    R, cy = 3.2 * s, 6.0 * s + 1.2
    def f(x, y, z):
        r = math.hypot(x, z)
        if y < 1.2 * s + 0.6:
            return sepet if max(abs(x), abs(z)) < 0.9 * s + 0.4 else None
        d = math.sqrt(r * r + ((y - cy) * 0.95) ** 2)
        alt = y < cy and r < R * 0.45 * (1 - (cy - y) / (cy - 1.2 * s)) + 0.5
        if (d <= R and d > R - 1.3) or (y < cy - R * 0.6 and alt and r > R * 0.2):
            a = (math.degrees(math.atan2(z, x)) + 360) % 360
            return renk[int(a / 45) % 4 if y > cy - R * 0.2 else (int(a / 45) + 1) % 4]
        if 1.2 * s <= y < cy - R * 0.75 and abs(abs(x) - 0.9 * s) < 0.35 and abs(abs(z) - 0.9 * s) < 0.35:
            return ip
        return None
    m = int(R) + 2
    return sekil_voksel(f, (-m, m), int((cy + R) / 1.2) + 2, (-m, m))


def balon():
    g5 = [P("brick", -0.5, -0.5, 0, WOOD, "Basket 1×1", "Sepet 1×1"), P("round-brick", -0.5, -0.5, 1.2, DARK, "Rope", "Halat"),
          P("brick", -1, -1, 2.4, CANDY, "Balloon 2×2", "Balon 2×2", w=2, d=2), P("brick", -1, -1, 3.6, GOLD, "Balloon 2×2", "Balon 2×2", w=2, d=2),
          P("plate", -1, -1, 4.8, CANDY, "Balloon top 2×2", "Balon tepesi 2×2", w=2, d=2)]
    g5[0]["x"] = 0; g5[0]["z"] = 0; g5[1]["x"] = 0; g5[1]["z"] = 0
    g50 = ayarla(uydur(balon_yap, 50, s0=0.5), 50)
    g500 = ayarla(uydur(balon_yap, 500, s0=1.0, adim=0.03), 500)
    sirala(g50, g500)
    kucuk_karsilastirma("balon-5-50-500", [g5, g50, g500], ("5", "50", "500"), (
        "Bu videoda aynı sıcak hava balonu üç farklı parça bütçesiyle yan yana kuruluyor: 5, 50 ve 500 parça. 5 parçalık balon birkaç bloktan oluşurken 500 parçalık olan ahşap sepeti, halatları ve kırmızı, sarı, mavi, beyaz dilimli kocaman yuvarlak balonuyla en sona kalıyor.",
        "In this video the same hot air balloon is built side by side with three brick budgets: 5, 50 and 500 pieces. The 5-piece balloon is just a few blocks, while the 500-piece one finishes last with a wooden basket, ropes and a huge round balloon with red, yellow, blue and white panels."),
        [C("Same hot air balloon. Three budgets.", "Aynı sıcak hava balonu. Üç bütçe.", at=0.15, dur=3),
         C("Five bricks… will it even fly?", "Beş parça… uçar mı ki?", groupDone=0, dur=4),
         C("Fifty bricks gets a round balloon.", "Elli parçayla yuvarlak bir balon geliyor.", groupDone=1, dur=5),
         C("And five hundred? Panels, ropes, a real basket.", "Peki beş yüz? Paneller, halatlar, gerçek bir sepet.", at=27, dur=6),
         C("Which one would you ride?", "Sen hangisine binerdin?", finale=2.4, dur=3.6)])


# ---------------------------------------------------------------- 14) Buz şatosu 10 / 100 / 1.000 (+ uzun video)
def buz_10():
    return [
        P("plate", -2, -2, 0, FROST, "Ice floor 4×4", "Buz zemin 4×4", w=4, d=4),
        P("brick", -2, -2, 0.4, ICED, "Ice tower 1×1", "Buz kule 1×1"),
        P("brick", 1, -2, 0.4, ICED, "Ice tower 1×1", "Buz kule 1×1"),
        P("brick", -1, -2, 0.4, ICE2, "Ice wall 2×1", "Buz duvar 2×1", w=2),
        P("brick", -2, -2, 1.6, ICED, "Ice tower 1×1", "Buz kule 1×1"),
        P("brick", 1, -2, 1.6, ICED, "Ice tower 1×1", "Buz kule 1×1"),
        P("brick", -1, -2, 1.6, ICE2, "Ice wall 2×1", "Buz duvar 2×1", w=2),
        P("round-plate", -2, -2, 2.8, WHITE, "Tower cap", "Kule başlığı"),
        P("round-plate", 1, -2, 2.8, WHITE, "Tower cap", "Kule başlığı"),
        P("star", -0.5, -2, 2.8, GOLD, "Ice crystal", "Buz kristali", glow=True),
    ]


def sato_voksel(W, D, duvar_kat, kule_r, kule_kat, ana_kule=None):
    """Kare avlu duvarı + 4 köşe kulesi (yuvarlak) + isteğe bağlı ortada ana kule."""
    duvar, kule, sur = parca(ICE2, "Ice wall", "Buz duvar"), parca(ICED, "Ice tower", "Buz kule"), parca(FROST, "Battlement", "Mazgal")
    pen = parca(GOLD, "Window", "Pencere", glow=True, tek=True); kapi = parca("#457b9d", "Gate", "Kapı"); zem = parca(FROST, "Courtyard", "Avlu")
    tepe_p = parca(WHITE, "Tower cap", "Kule başlığı")
    m = kule_r + 1
    GX, GZ = W + 2 * m, D + 2 * m
    hucre = {}
    nL = 1 + max(duvar_kat + 1, kule_kat + 3, (ana_kule[1] + 4) if ana_kule else 0)
    tip = ["p"] + ["b"] * (nL - 1)
    ys = [0.0] + [round(0.4 + 1.2 * k, 2) for k in range(nL - 1)]
    for i in range(m, m + W):
        for j in range(m, m + D):
            hucre[(0, i, j)] = zem
    kc = (W - 1) / 2 + m
    for L in range(1, duvar_kat + 2):
        for i in range(m, m + W):
            for j in range(m, m + D):
                if i in (m, m + W - 1) or j in (m, m + D - 1):
                    if L == duvar_kat + 1:
                        if (i + j) % 2 == 0:
                            hucre[(L, i, j)] = sur
                        continue
                    p = duvar
                    if j == m + D - 1 and abs(i - kc) < 1.6 and L <= 2:
                        p = kapi
                    hucre[(L, i, j)] = p
    merk = [(m, m), (m + W - 1, m), (m, m + D - 1), (m + W - 1, m + D - 1)]
    for cx, cz in merk:
        for L in range(1, kule_kat + 4):
            r = kule_r if L <= kule_kat else kule_r * (1 - (L - kule_kat) / 3.2)
            for i in range(cx - kule_r - 1, cx + kule_r + 2):
                for j in range(cz - kule_r - 1, cz + kule_r + 2):
                    d = math.hypot(i - cx, j - cz)
                    if L <= kule_kat:
                        if r - 1.0 < d <= r + 0.3:
                            hucre[(L, i, j)] = pen if (L % 3 == 2 and abs(i - cx) < 0.5 and d > r - 0.5) else kule
                    elif d <= r + 0.2:
                        hucre[(L, i, j)] = tepe_p if L == kule_kat + 3 or r < 0.9 else kule
    if ana_kule:
        R, K = ana_kule
        cx, cz = kc, m + (D - 1) / 2 - 1
        for L in range(1, K + 4):
            r = R if L <= K else R * (1 - (L - K) / 3.2)
            for i in range(int(cx - R - 2), int(cx + R + 3)):
                for j in range(int(cz - R - 2), int(cz + R + 3)):
                    d = math.hypot(i - cx, j - cz)
                    if L <= K:
                        if r - 1.0 < d <= r + 0.3:
                            hucre[(L, i, j)] = pen if (L % 3 == 2 and (abs(i - cx) < 0.6 or abs(j - cz) < 0.6)) else kule
                    elif d <= r + 0.2:
                        hucre[(L, i, j)] = tepe_p if L == K + 3 or r < 0.9 else kule
    return {"hucre": hucre, "tip": tip, "y": ys, "yon": [None] * nL, "ox": -(GX // 2), "oz": -(GZ // 2), "tepe": ys[-1] + 1.2}


def buz_100():
    v = sato_voksel(6, 6, 2, 1, 3)
    ek = []
    agac(ek, -6, -6, 2); agac(ek, 5, -6, 2)
    son = P("star", -0.5, -0.5, 1.6, GOLD, "Ice crystal", "Buz kristali", glow=True)
    return birlestir(v, 100, ek, son, maxl=4)


def buz_1000():
    v = sato_voksel(14, 12, 4, 2, 7, ana_kule=(2.6, 10))
    ek = []
    for x, z in ((-14, -12), (13, -12), (-14, 12), (13, 12)):
        agac(ek, x, z, 3)
    for x, z in ((-6, 13), (5, 13), (-15, 0), (14, 0)):
        lamba(ek, x, z)
    for x in (-3, 2):
        ek += [P("brick", x, 12, 0, BLUE, "Guard 1×1", "Muhafız 1×1"), P("brick", x, 12, 1.2, BLUE, "Guard coat 1×1", "Muhafız montu 1×1"),
               P("round-brick", x, 12, 2.4, SKIN, "Guard head", "Muhafız kafası")]
    for z in range(13, 16):
        ek.append(P("plate", -2, z, 0, FROST, "Ice path 4×1", "Buz yol 4×1", w=4))
    tepe = v["tepe"]
    son = P("star", -0.5, -1.5, round(tepe, 2), GOLD, "Ice crystal", "Buz kristali", glow=True)
    return birlestir(v, 1000, ek, son, maxl=4)


def buz_satosu():
    a10, a100, a1000 = buz_10(), buz_100(), buz_1000()
    acik = ("Bu videoda aynı buz şatosu üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık şato iki küçük kule ve bir duvardan oluşurken 1.000 parçalık şato mazgallı buz surları, dört yuvarlak köşe kulesi, ışıklı pencereli ana kulesi, mavi kapısı, muhafızları, buz yolu, lambaları ve çam ağaçlarıyla bir kış masalına dönüşüyor.",
            "In this video the same ice castle is built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece castle is two small towers and a wall, while the 1,000-piece one becomes a winter fairy tale with icy battlements, four round corner towers, a main tower with glowing windows, a blue gate, guards, an icy path, lamps and pine trees.")
    s10, s100, s1000 = buyuk_karsilastirma("buz-satosu-10-100-1000", a10, a100, a1000, acik, [
        C("An ice castle. Ten, a hundred, a thousand.", "Bir buz şatosu. On, yüz, bin.", at=0.15, dur=3),
        C("Ten bricks… a tiny ice fort.", "On parça… minicik bir buz kalesi.", groupDone=0, dur=4),
        C("A hundred gets four towers and a gate.", "Yüz parçayla dört kule ve bir kapı geliyor.", groupDone=1, dur=5),
        C("And a thousand? A real winter palace.", "Peki bin? Gerçek bir kış sarayı.", at=20, dur=6),
        C("Watch the full build on my channel.", "Tam yapımı kanalımda izle.", finale=1.2, dur=3.3),
    ], lookY=8)
    ortak = {"description": {"tr": acik[0], "en": acik[1]}}
    altyazi = {
        "buz-10": [C("Ten bricks. Two towers, a wall… and a crystal.", "On parça. İki kule, bir duvar… ve bir kristal.", brick=1, dur=5),
                   C("The smallest ice castle ever.", "Gelmiş geçmiş en küçük buz şatosu.", finale=0.4, dur=3)],
        "buz-100": [C("A hundred bricks. Now we get real walls.", "Yüz parça. Artık gerçek duvarlar var.", brick=1, dur=6),
                    C("Four round towers, one on every corner.", "Her köşede bir tane, dört yuvarlak kule.", brick=ilk(a100, "Ice tower"), dur=5),
                    C("A blue gate for the front.", "Ön tarafa mavi bir kapı.", brick=ilk(a100, "Gate"), dur=4),
                    C("And the crystal goes in last.", "Ve kristal en son yerleşiyor.", finale=0.4, dur=4)],
        "buz-1000": [C("And now… a thousand bricks. Let's build the real thing.", "Ve şimdi… bin parça. Gerçeğini yapalım.", brick=1, dur=6),
                     C("A frozen courtyard first.", "Önce donmuş bir avlu.", brick=2, dur=4),
                     C("Ice walls, all the way around.", "Dört bir yanı buz duvarlar.", brick=ilk(a1000, "Ice wall"), dur=6),
                     C("Halfway there. Five hundred bricks in.", "Yolun yarısındayız. Beş yüz parça oldu.", brick=500, dur=5),
                     C("The towers keep growing… windows will glow at the end.", "Kuleler yükseliyor… sonunda pencereler yanacak.", brick=650, dur=6),
                     C("Guards at the gate.", "Kapıda muhafızlar.", brick=ilk(a1000, "Guard"), dur=5),
                     C("Last brick… the ice crystal on top. And now — the lights.", "Son parça… tepedeki buz kristali. Ve şimdi — ışıklar.", brick=1000, dur=5)],
    }
    for ad, g, n in (("buz-10", a10, 10), ("buz-100", a100, 100), ("buz-1000", a1000, 1000)):
        yaz(ad, {
            "title": f"{n:,} BRICKS", "title_tr": f"{n:,} PARÇA".replace(",", "."),
            "doneText": "DONE!", "doneText_tr": "BİTTİ!",
            "baseplate": taban(g, 2),
            "camera": kamera(g), "cameraYatay": kamera(g, yatay=True),
            **ortak,
            "bricks": g,
            "captions": altyazi[ad],
        })
    tepe = kutu(s1000)[4]
    yaz("buz-karsilastirma-yatay", {
        "mode": "compare",
        "title": "10 vs 100 vs 1,000", "title_tr": "10'a karşı 100'e karşı 1.000",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 99,
        "baseplate": {"w": 52, "d": 52, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 10, "radius": 120, "height": 70, "lookY": 2, "fov": 30},
        "cameraYatay": {"mode": "sway", "swayDeg": 10, "radius": 116, "height": 64, "lookY": round(tepe * 0.3, 1), "fov": 30},
        "finaleLength": 8,
        **ortak,
        "groups": [
            {"label": "10", "label_tr": "10 parçalık", "offset": [0, 0], "duration": 5, "bricks": s10},
            {"label": "100", "label_tr": "100 parçalık", "offset": [0, 0], "duration": 12, "bricks": s100},
            {"label": "1,000", "label_tr": "1.000 parçalık", "offset": [0, 0], "duration": 21, "bricks": s1000},
        ],
        "captions": [
            C("An ice castle, three ways. Ten bricks, a hundred, and a thousand.", "Bir buz şatosu, üç farklı şekilde. On parça, yüz ve bin.", at=0.15, dur=3),
            C("Same idea, very different results.", "Aynı fikir, bambaşka sonuçlar.", at=3.4, dur=4),
            C("Let's build all three, starting small.", "Üçünü de kuralım, küçükten başlayarak.", at=8, dur=5),
            C("Stay until the end — the big one lights up.", "Sona kadar kal — büyük olanın ışıkları yanacak.", at=14, dur=6),
            C("Ten, a hundred, a thousand. Which one would you rule?", "On, yüz, bin. Sen hangisinde hüküm sürerdin?", finale=0.6, dur=3.6),
            C("Tell me what I should build next!", "Sırada ne yapayım, yorumlarda söyle!", finale=4.3, dur=3.7),
        ],
    })


MODELLER = {
    "kutup-tilkisi-35": kutup_tilkisi, "husky-30": husky, "mors-30": mors, "fok-20": fok, "eldiven-16": eldiven,
    "kar-treni-54": kar_treni_lokomotif, "kar-motoru-46": kar_motoru, "telesiyej-40": telesiyej,
    "tahmin-buz-kapisi": buz_kapisi, "tahmin-dag-evi": dag_evi, "deniz-feneri-10-100-1000": fener,
    "kar-tanesi-6-60-600": kar_tanesi, "balon-5-50-500": balon, "buz": buz_satosu,
}

if __name__ == "__main__":
    for s in sys.argv[1:] or list(MODELLER):
        print("…", s, flush=True)
        MODELLER[s]()
