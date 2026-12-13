"""BRIXFORGE — 1. hafta modelleri (21–27 Aralık 2026).

Kullanım:  python3 modeller/hafta1.py            (hepsi)
           python3 modeller/hafta1.py zencefil-ev-40

Modeller "voksel" olarak tarif edilir (ASCII katmanlar ya da bir şekil fonksiyonu),
sonra aynı renkteki komşu hücreler 1×N tuğlalara birleştirilerek parça sayısı
tam olarak hedefe ayarlanır (ayarla). Böylece her model istenen sayıda parçayla biter.
"""
import heapq
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from olustur import (P, yaz, C, agac, lamba, duvar, WHITE, SNOW, BROWN, DARK, TAN, RED, GOLD, GREEN, DGREEN,
                     BLUE, BLACK, ORANGE)

H = {"b": 1.2, "p": 0.4}
SKIN, PINK, GREY, DGREY, ICE = "#f1c27d", "#ff8fab", "#9aa5b1", "#5c677d", "#bde0fe"
WOOD, DWOOD, GINGER, CANDY = "#8b5a2b", "#5a3418", "#b5651d", "#e63946"


# ---------------------------------------------------------------- Voksel → tuğla
def parca(color, en, tr, glow=False, tek=False, glass=False):
    return {"color": color, "en": en, "tr": tr, "glow": glow, "tek": tek, "glass": glass}


def ascii_voksel(katmanlar, palet):
    """katmanlar: [(tip, [satırlar], yön?)]; satır = z (arka→ön), sütun = x (sol→sağ)."""
    hucre, tipler, ys, yonler, y = {}, [], [], [], 0.0
    gen = max(len(r) for _, rs, *_ in katmanlar for r in rs)
    der = max(len(rs) for _, rs, *_ in katmanlar)
    for L, (tip, rs, *yon) in enumerate(katmanlar):
        tipler.append(tip); ys.append(round(y, 2)); yonler.append(yon[0] if yon else None)
        for j, r in enumerate(rs):
            for i, ch in enumerate(r):
                if ch != "." and ch != " ":
                    hucre[(L, i, j)] = palet[ch]
        y += H[tip]
    return {"hucre": hucre, "tip": tipler, "y": ys, "yon": yonler, "ox": -(gen // 2), "oz": -(der // 2), "tepe": y}


def kosular(v, maxl):
    """Aynı parçadan art arda gelen hücre dizileri (katman yönünde)."""
    out = []
    katman_say = len(v["tip"])
    for L in range(katman_say):
        yon = v["yon"][L] or ("x" if L % 2 == 0 else "z")
        hs = {(i, j): p for (l, i, j), p in v["hucre"].items() if l == L}
        hat = {}
        for (i, j), p in hs.items():
            k = (j, i) if yon == "x" else (i, j)  # (sabit eksen, ilerleyen eksen)
            hat.setdefault(k[0], []).append((k[1], p))
        for sabit, hucreler in hat.items():
            hucreler.sort(key=lambda t: t[0])
            run = []
            for pos, p in hucreler:
                if run and pos == run[-1][0] + 1 and p is run[-1][1] and not p["tek"]:
                    run.append((pos, p))
                else:
                    if run:
                        out.append((L, yon, sabit, run[0][0], len(run), run[0][1]))
                    run = [(pos, p)]
            if run:
                out.append((L, yon, sabit, run[0][0], len(run), run[0][1]))
    return out


BOYUTLAR = [(2, 4), (4, 2), (2, 3), (3, 2), (1, 4), (4, 1), (2, 2), (1, 3), (3, 1), (1, 2), (2, 1), (1, 1)]


def kapla(v, maxl=4):
    """Her katmanı aynı parçadan dikdörtgen tuğlalarla açgözlü kaplar: [(L, x, z, w, d, parça)]."""
    out = []
    for L in range(len(v["tip"])):
        hs = {(i, j): p for (l, i, j), p in v["hucre"].items() if l == L}
        yon = v["yon"][L] or ("x" if L % 2 == 0 else "z")
        boy = [b for b in BOYUTLAR if max(b) <= maxl] + [(maxl, 1), (1, maxl)] if maxl > 4 else BOYUTLAR
        boy = sorted(set(boy), key=lambda b: (-b[0] * b[1], -(b[0] if yon == "x" else b[1])))
        alindi = set()
        for (i, j) in sorted(hs, key=lambda c: (c[1], c[0])):
            if (i, j) in alindi:
                continue
            p = hs[(i, j)]
            for w, d in ([(1, 1)] if p["tek"] else boy):
                hc = [(i + a, j + c) for a in range(w) for c in range(d)]
                if all(h in hs and hs[h] is p and h not in alindi for h in hc):
                    alindi.update(hc)
                    out.append((L, i, j, w, d, p))
                    break
    return out


def aralik(v, maxl=4):
    return len(kapla(v, maxl)), len(v["hucre"])


def ayarla(v, hedef=None, maxl=4, oran=0.25):
    """Katmanları tuğlalarla kaplar, sonra en büyük tuğlaları ikiye bölerek parça sayısını tam `hedef` yapar."""
    rs = kapla(v, maxl)
    smin, smax = len(rs), len(v["hucre"])
    if hedef is None:
        hedef = round(smin + (smax - smin) * oran)
    assert smin <= hedef <= smax, f"hedef {hedef} aralık dışında: {smin}..{smax}"
    heap = [(-(r[3] * r[4]), k, r) for k, r in enumerate(rs)]
    heapq.heapify(heap)
    sayac = len(rs)
    while len(heap) < hedef:
        alan, _, (L, i, j, w, d, p) = heapq.heappop(heap)
        if w >= d:
            a = w // 2
            parcalar = [(L, i, j, a, d, p), (L, i + a, j, w - a, d, p)]
        else:
            a = d // 2
            parcalar = [(L, i, j, w, a, p), (L, i, j + a, w, d - a, p)]
        for r in parcalar:
            sayac += 1
            heapq.heappush(heap, (-(r[3] * r[4]), sayac, r))
    b = []
    for _, _, (L, i, j, w, d, p) in heap:
        t = "brick" if v["tip"][L] == "b" else "plate"
        q = P(t, i + v["ox"], j + v["oz"], v["y"][L], p["color"], f'{p["en"]} {w}×{d}', f'{p["tr"]} {w}×{d}', w=w, d=d,
              glow=p["glow"])
        if p["glass"]:
            q["glass"] = True
        b.append(q)
    b.sort(key=lambda p: (round(p["y"], 2), p["z"], p["x"]))
    return b


def birlestir(v, hedef, ekler=(), son=None, maxl=4, sirala=True):
    ekler = list(ekler)
    b = ayarla(v, hedef - len(ekler) - (1 if son else 0), maxl) + ekler
    if sirala:
        b.sort(key=lambda p: (round(p["y"], 2), p["z"], p["x"]))
    if son:
        b.append(son)
    assert len(b) == hedef, (len(b), hedef)
    return b


def kaydir(b, ox, oz):
    for p in b:
        p["x"] += ox; p["z"] += oz
    return b


def kutu(b):
    xs = [p["x"] for p in b] + [p["x"] + p.get("w", 1) for p in b]
    zs = [p["z"] for p in b] + [p["z"] + p.get("d", 1) for p in b]
    tepe = max(p["y"] + {"brick": 1.2, "plate": 0.4, "round-plate": 0.4, "round-brick": 1.2, "star": 1.9}[p["type"]] for p in b)
    return min(xs), max(xs), min(zs), max(zs), tepe


def kamera(b, kat=1.0, yatay=False, bak=0.6):
    x0, x1, z0, z1, tepe = kutu(b)
    r = max(abs(x0), abs(x1), abs(z0), abs(z1)) * 1.42
    if yatay:
        rad = max(2.7 * r, 3.6 * tepe, 28) * kat
        return {"radius": round(rad, 1), "height": round(rad * 0.42, 1), "lookY": round(tepe * 0.42, 1), "fov": 30}
    rad = max(5.0 * r, 5.0 * tepe, 40) * kat
    return {"radius": round(rad, 1), "height": round(rad * 0.38, 1), "lookY": round(tepe * bak, 1), "fov": 30}


def taban(b, pay=3):
    x0, x1, z0, z1, _ = kutu(b)
    w = 2 * math.ceil(max(abs(x0), abs(x1)) + pay)
    d = 2 * math.ceil(max(abs(z0), abs(z1)) + pay)
    return {"w": w, "d": d, "color": SNOW}


def tekli(slug, n, title_tr, b, aciklama, altyazi, done=("DONE!", "BİTTİ!"), kat=1.0, ekstra=None):
    model = {
        "title": f"ONLY {n} BRICKS" if not (ekstra and "title" in ekstra) else ekstra.pop("title"),
        "title_tr": title_tr,
        "doneText": done[0], "doneText_tr": done[1],
        "baseplate": taban(b),
        "camera": kamera(b, kat),
        "description": {"tr": aciklama[0], "en": aciklama[1]},
        "bricks": b,
        "captions": altyazi,
    }
    if ekstra:
        model.update(ekstra)
    yaz(slug, model)


# ---------------------------------------------------------------- 1) Zencefilli kurabiye ev (40)
def zencefil_ev():
    pal = {
        "G": parca(GINGER, "Gingerbread wall", "Zencefil duvar"),
        "D": parca(DWOOD, "Door", "Kapı"),
        "W": parca(GOLD, "Window", "Pencere", glow=True),
        "I": parca(WHITE, "Icing", "Krema"),
        "R": parca("#7b3f12", "Roof", "Çatı"),
    }
    v = ascii_voksel([
        ("b", ["........", ".GGGGGG.", ".G....G.", ".G....G.", ".G....G.", ".GGDDGG.", "........"]),
        ("b", ["........", ".GGGGGG.", ".W....W.", ".G....G.", ".W....W.", ".WGDDGW.", "........"]),
        ("p", ["........", ".IIIIII.", ".I....I.", ".I....I.", ".I....I.", ".IIIIII.", "........"]),
        ("b", ["RRRRRRRR", "RRRRRRRR", ".G....G.", ".G....G.", ".G....G.", "RRRRRRRR", "RRRRRRRR"], "x"),
        ("b", ["........", "........", "RRRRRRRR", ".G....G.", "RRRRRRRR", "........", "........"], "x"),
        ("b", ["........", "........", "........", "RRRRRRRR", "........", "........", "........"], "x"),
    ], pal)
    ekler = []
    for k, (i, j) in enumerate(((1, 0), (6, 0), (2, 6), (5, 6))):
        ekler.append(P("round-plate", i - 4, j - 3, 4.0, (RED, GREEN, PINK)[k % 3], "Gumdrop", "Şekerleme"))
    son = P("round-brick", 0, 0, 6.4, CANDY, "Candy top", "Tepe şekeri", glow=True)
    b = birlestir(v, 40, ekler, son, maxl=8)
    tekli("zencefil-ev-40", 40, "SADECE 40 PARÇA", b, (
        "Bu 40 parçalık model; zencefilli kurabiye duvarları, beyaz kremalı kenarları, ışıklı pencereleri ve renkli şekerlemelerle süslü çatısıyla küçük bir Noel kurabiye evini anlatıyor. Son parça olan kırmızı tepe şekeri yerine oturduğunda pencereler ışıl ışıl yanıyor ve ev yemeye kıyılmayacak kadar tatlı görünüyor.",
        "This 40-piece model shows a small Christmas gingerbread house with cookie walls, white icing edges, glowing windows and a roof decorated with colorful gumdrops. When the red candy top, the very last piece, clicks into place, the windows light up and the house looks too sweet to eat."),
        [C("A gingerbread house. Forty bricks.", "Zencefilli kurabiye ev. Kırk parça.", at=0.15),
         C("Cookie walls first…", "Önce kurabiye duvarlar…", brick=1),
         C("…a line of icing…", "…bir sıra krema…", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Icing")) + 1),
         C("…and a sweet roof with gumdrops.", "…ve şekerlemeli tatlı bir çatı.", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Roof")) + 1, dur=4),
         C("Would you eat it?", "Sen olsan yer miydin?", finale=2.2)])


# ---------------------------------------------------------------- 2) Noel Baba (35)
def noel_baba():
    pal = {
        "K": parca(BLACK, "Boot", "Çizme"), "R": parca(RED, "Red suit", "Kırmızı kıyafet"),
        "B": parca(BLACK, "Belt", "Kemer"), "Y": parca(GOLD, "Buckle", "Toka", glow=True, tek=True),
        "W": parca(WHITE, "White fur", "Beyaz kürk"), "M": parca(BLACK, "Mitten", "Eldiven"),
        "S": parca(SKIN, "Face", "Yüz"), "F": parca(WHITE, "Beard", "Sakal"),
        "E": parca(BLACK, "Eye", "Göz", tek=True), "T": parca(WHITE, "Hat trim", "Şapka kenarı"),
        "H": parca(RED, "Hat", "Şapka"),
    }
    v = ascii_voksel([
        ("b", [".KK.KK.", ".KK.KK."]),
        ("b", [".RR.RR.", ".RR.RR."]),
        ("p", [".BBBBB.", ".BBYBB."]),
        ("b", [".RRRRR.", ".RRWRR."]),
        ("b", ["MRRRRRM", "MRRWRRM"]),
        ("b", ["RRRRRRR", "RRRWRRR"]),
        ("b", ["..SSS..", "..FFF.."]),
        ("b", ["..SSS..", "..ESE.."]),
        ("p", ["..TTT..", "..TTT.."]),
        ("b", ["..HHH..", "..HHH.."]),
        ("b", ["...H...", "......."]),
    ], pal)
    son = P("round-plate", 0, -1, 11.6, WHITE, "Pompom", "Ponpon", glow=True)
    b = birlestir(v, 35, [], son)
    tekli("noel-baba-35", 35, "SADECE 35 PARÇA", b, (
        "Bu 35 parçalık model; siyah çizmeleri, altın tokalı kemeri, beyaz kürklü kırmızı kıyafeti ve gür sakalıyla Noel Baba'yı anlatıyor. Son parça olan şapkanın ponponu takıldığında ponpon parlıyor ve Noel Baba hediye dağıtmaya hazır hale geliyor.",
        "This 35-piece model shows Santa Claus with black boots, a belt with a golden buckle, a red suit with white fur and a big beard. When the pompom on his hat, the very last piece, is added, it starts to glow and Santa is ready to deliver the gifts."),
        [C("Santa Claus. Thirty-five bricks.", "Noel Baba. Otuz beş parça.", at=0.15),
         C("Boots first…", "Önce çizmeler…", brick=1),
         C("…a golden buckle…", "…altın bir toka…", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Buckle")) + 1),
         C("…and the most important part: the beard.", "…ve en önemli kısım: sakal.", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Beard")) + 1, dur=4),
         C("Ho ho ho!", "Ho ho ho!", finale=2.2)])


# ---------------------------------------------------------------- 3) Noel çelengi (24)
def celenk():
    pal = {"G": parca(DGREEN, "Wreath", "Çelenk"), "g": parca(GREEN, "Wreath", "Çelenk"),
           "B": parca(RED, "Berry", "Kırmızı meyve", glow=True, tek=True), "R": parca(RED, "Bow", "Fiyonk")}
    hucre, yc = {}, 3.6
    for L in range(7):
        for i in range(-4, 4):
            dx, dy = i + 0.5, L * 1.2 + 0.6 - yc
            d = math.hypot(dx, dy)
            if 2.05 <= d <= 3.65:
                ang = math.atan2(dy, dx)
                ch = "R" if L == 0 else ("B" if (L, i) in ((5, -3), (5, 2), (2, -4), (2, 3)) else ("G" if (L + i) % 2 else "g"))
                hucre[(L, i + 4, 0)] = pal[ch]
    v = {"hucre": hucre, "tip": ["b"] * 7, "y": [round(1.2 * L, 2) for L in range(7)], "yon": ["x"] * 7, "ox": -4, "oz": 0}
    ekler = [P("round-plate", -2, 0, 1.2, RED, "Bow loop", "Fiyonk halkası"), P("round-plate", 1, 0, 1.2, RED, "Bow loop", "Fiyonk halkası")]
    son = P("round-brick", -0.5, 1, 0, GOLD, "Golden bell", "Altın çan", glow=True)
    b = birlestir(v, 24, ekler, son)
    tekli("celenk-24", 24, "SADECE 24 PARÇA", b, (
        "Bu 24 parçalık model; iki tonlu yeşil dalları, kırmızı meyveleri ve altındaki kırmızı fiyonkuyla kapıya asılan klasik bir Noel çelengini anlatıyor. Son parça olan altın çan yerine oturduğunda kırmızı meyveler ve çan parlamaya başlıyor.",
        "This 24-piece model shows a classic Christmas wreath with two-tone green branches, red berries and a red bow at the bottom, just like the ones on front doors. When the golden bell, the very last piece, clicks into place, the berries and the bell start to glow."),
        [C("A Christmas wreath. Twenty-four bricks.", "Bir Noel çelengi. Yirmi dört parça.", at=0.15),
         C("A bow at the bottom…", "Altta bir fiyonk…", brick=1),
         C("…a ring of green…", "…yeşil bir halka…", brick=5),
         C("…and a few red berries.", "…ve birkaç kırmızı meyve.", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Berry")) + 1),
         C("Ready for the front door.", "Kapıya asılmaya hazır.", finale=2.2)],
        kat=1.05)


# ---------------------------------------------------------------- 4) Şömine (60'ın altında → 56)
def somine():
    pal = {"S": parca("#8d99ae", "Stone", "Taş"), "K": parca("#2b2d42", "Firebox wall", "Ocak duvarı"),
           "M": parca("#6b3e26", "Mantel", "Şömine rafı")}
    v = ascii_voksel([
        ("b", [".SSKKKKSS.", ".SS....SS."]),
        ("b", [".SSKKKKSS.", ".SS....SS."]),
        ("b", [".SSSSSSSS.", ".SSSSSSSS."]),
        ("p", ["MMMMMMMMMM", "MMMMMMMMMM"]),
        ("b", [".SSSSSSSS.", ".........."]),
        ("b", [".SSSSSSSS.", ".........."]),
        ("p", [".MMMMMMMM.", ".........."]),
    ], pal)
    X = lambda i: i - 5
    ekler = [
        P("plate", X(0), 1, 0, "#6c757d", "Hearth 4×1", "Ocak taşı 4×1", w=4),
        P("plate", X(4), 1, 0, "#6c757d", "Hearth 2×1", "Ocak taşı 2×1", w=2),
        P("plate", X(6), 1, 0, "#6c757d", "Hearth 4×1", "Ocak taşı 4×1", w=4),
        P("plate", X(3), 0, 0, BROWN, "Log 2×1", "Kütük 2×1", w=2),
        P("plate", X(5), 0, 0, BROWN, "Log 2×1", "Kütük 2×1", w=2),
        P("round-brick", X(3), 0, 0.4, ORANGE, "Flame", "Alev", glow=True),
        P("round-brick", X(5), 0, 0.4, ORANGE, "Flame", "Alev", glow=True),
    ]
    for i in (1, 8):
        ekler.append(P("brick", X(i), 1, 1.2, RED, "Stocking 1×1", "Çorap 1×1"))
        ekler.append(P("plate", X(i), 1, 2.4, WHITE, "Stocking cuff 1×1", "Çorap kenarı 1×1"))
    for i in (2, 7):
        ekler.append(P("round-brick", X(i), 0, 3.2, WHITE, "Candle", "Mum"))
        ekler.append(P("round-plate", X(i), 0, 4.4, GOLD, "Candle flame", "Mum alevi", glow=True))
    for i in (3, 6):
        ekler.append(P("round-plate", X(i), 0, 3.2, GREEN, "Garland", "Girlanda"))
    ekler.append(P("round-brick", X(4), 0, 3.2, DGREEN, "Wreath", "Çelenk"))
    ekler.append(P("round-plate", X(4), 0, 4.4, RED, "Wreath bow", "Çelenk fiyonku"))
    son = P("round-brick", X(4), 0, 1.6, "#ffb703", "Fire", "Ateş", glow=True)
    b = birlestir(v, 56, ekler, son)
    tekli("somine-56", 56, "60 PARÇANIN ALTINDA?", b, (
        "Bu 56 parçalık model; taş duvarları, ahşap rafı, kütükleri, asılı Noel çoraplarını, mumlarını ve küçük çelengiyle sıcacık bir Noel şöminesini anlatıyor. Son parça olan ateş yerine oturduğunda alevler, mumlar ve ateş parlıyor ve şömine 60 parçanın altında, dört parça eksikle tamamlanıyor.",
        "This 56-piece model shows a cozy Christmas fireplace with stone walls, a wooden mantel, logs, hanging stockings, candles and a small wreath. When the fire, the very last piece, is added, the flames and candles light up and the fireplace is finished under 60 pieces, with four to spare."),
        [C("A fireplace. Under sixty bricks. Can it be done?", "Bir şömine. Altmış parçanın altında. Olur mu?", at=0.15, dur=3.0),
         C("Stone walls and a firebox…", "Taş duvarlar ve bir ocak…", brick=1),
         C("…a wooden mantel…", "…ahşap bir raf…", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Mantel")) + 1),
         C("…stockings, candles, a wreath. Getting close…", "…çoraplar, mumlar, bir çelenk. Yaklaşıyoruz…", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Stocking")) + 1, dur=4),
         C("Fifty-six. Four bricks to spare.", "Elli altı. Dört parça arttı bile.", finale=2.1, dur=2.9)],
        done=("MADE IT!", "BAŞARDIK!"), ekstra={"title": "UNDER 60 BRICKS?", "counterMax": 60, "counterColors": True})


# ---------------------------------------------------------------- 5) Elf (20)
def elf():
    b = [
        P("plate", -1, -1, 0, GREEN, "Shoe 1×2", "Ayakkabı 1×2", d=2),
        P("plate", 1, -1, 0, GREEN, "Shoe 1×2", "Ayakkabı 1×2", d=2),
        P("brick", -1, -1, 0.4, RED, "Striped leg 1×2", "Çizgili bacak 1×2", d=2),
        P("brick", 1, -1, 0.4, WHITE, "Striped leg 1×2", "Çizgili bacak 1×2", d=2),
        P("plate", -1, -1, 1.6, BLACK, "Belt 3×2", "Kemer 3×2", w=3, d=2),
        P("brick", -1, -1, 2.0, GREEN, "Tunic 3×2", "Tunik 3×2", w=3, d=2),
        P("brick", -2, 0, 2.0, GREEN, "Arm 1×1", "Kol 1×1"),
        P("brick", 2, 0, 2.0, GREEN, "Arm 1×1", "Kol 1×1"),
        P("brick", -1, -1, 3.2, SKIN, "Head 3×1", "Kafa 3×1", w=3),
        P("brick", -1, 0, 3.2, BLACK, "Eye 1×1", "Göz 1×1"),
        P("brick", 0, 0, 3.2, "#ffb4a2", "Nose 1×1", "Burun 1×1"),
        P("brick", 1, 0, 3.2, BLACK, "Eye 1×1", "Göz 1×1"),
        P("round-plate", -2, 0, 3.2, SKIN, "Hand", "El"),
        P("round-plate", 2, 0, 3.2, SKIN, "Hand", "El"),
        P("plate", -2, -1, 3.2, SKIN, "Pointy ear 1×1", "Sivri kulak 1×1"),
        P("plate", 2, -1, 3.2, SKIN, "Pointy ear 1×1", "Sivri kulak 1×1"),
        P("plate", -1, -1, 4.4, RED, "Hat brim 3×2", "Şapka kenarı 3×2", w=3, d=2),
        P("brick", 0, -1, 4.8, GREEN, "Hat 1×2", "Şapka 1×2", d=2),
        P("round-brick", 0, -1, 6.0, GREEN, "Hat tip", "Şapka ucu"),
        P("round-plate", 0, -1, 7.2, GOLD, "Bell", "Çıngırak", glow=True),
    ]
    tekli("elf-20", 20, "SADECE 20 PARÇA", b, (
        "Bu 20 parçalık model; yeşil ayakkabıları, çizgili bacakları, yeşil tuniği, sivri kulakları ve kırmızı kenarlı şapkasıyla Noel Baba'nın atölyesinde çalışan neşeli bir elfi anlatıyor. Son parça olan şapkanın çıngırağı takıldığında çıngırak parlıyor ve elf işe koyulmaya hazır oluyor.",
        "This 20-piece model shows a cheerful elf from Santa's workshop, with green shoes, striped legs, a green tunic, pointy ears and a hat with a red brim. When the little bell on the hat, the very last piece, is added, it starts to glow and the elf is ready to get to work."),
        [C("One of Santa's elves. Twenty bricks.", "Noel Baba'nın elflerinden biri. Yirmi parça.", at=0.15),
         C("Striped legs, of course.", "Çizgili bacaklar, tabii ki.", brick=3),
         C("A happy face…", "Mutlu bir yüz…", brick=9),
         C("…and pointy ears.", "…ve sivri kulaklar.", brick=15),
         C("Back to work!", "Hadi işbaşına!", finale=2.2)], kat=1.1)


# ---------------------------------------------------------------- 6) Fındıkkıran asker (30)
def findikkiran():
    pal = {"K": parca(BLACK, "Boot", "Çizme"), "W": parca(WHITE, "Trousers", "Pantolon"),
           "S": parca(SKIN, "Hand", "El"), "R": parca(RED, "Jacket", "Ceket"),
           "Y": parca(GOLD, "Gold button", "Altın düğme", glow=True, tek=True), "G": parca(GOLD, "Gold trim", "Altın şerit"),
           "s": parca(SKIN, "Face", "Yüz"), "F": parca(WHITE, "Beard", "Sakal"), "m": parca(BLACK, "Mouth", "Ağız", tek=True),
           "E": parca(BLACK, "Eye", "Göz", tek=True), "H": parca(BLACK, "Tall hat", "Uzun şapka"), "B": parca(BLUE, "Hat band", "Şapka bandı")}
    v = ascii_voksel([
        ("b", [".K.K.", ".K.K."]),
        ("b", ["SW.WS", "SW.WS"]),
        ("b", ["RRRRR", "RRYRR"]),
        ("b", ["RRRRR", "RRYRR"]),
        ("p", ["GGGGG", "GGGGG"]),
        ("b", [".sss.", ".FmF."]),
        ("b", [".sss.", ".EsE."]),
        ("p", [".BBB.", ".BBB."]),
        ("b", [".HHH.", ".HHH."]),
        ("b", [".HHH.", ".HHH."]),
        ("p", [".GGG.", ".GGG."]),
    ], pal)
    son = P("round-brick", 0, -1, 10.8, RED, "Plume", "Tüy süs", glow=True)
    b = birlestir(v, 30, [], son)
    tekli("findikkiran-30", 30, "SADECE 30 PARÇA", b, (
        "Bu 30 parçalık model; siyah çizmeleri, beyaz pantolonu, altın düğmeli kırmızı ceketi, beyaz sakalı ve uzun siyah şapkasıyla klasik bir Noel fındıkkıran askerini anlatıyor. Son parça olan kırmızı tüy süs şapkanın tepesine takıldığında düğmeler ve tüy parlıyor.",
        "This 30-piece model shows a classic Christmas nutcracker soldier with black boots, white trousers, a red jacket with golden buttons, a white beard and a tall black hat. When the red plume, the very last piece, is added on top of the hat, the buttons and the plume start to glow."),
        [C("A nutcracker soldier. Thirty bricks.", "Bir fındıkkıran asker. Otuz parça.", at=0.15),
         C("Boots and white trousers…", "Çizmeler ve beyaz pantolon…", brick=1),
         C("…a red jacket with gold buttons…", "…altın düğmeli kırmızı bir ceket…", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Jacket")) + 1, dur=4),
         C("…and a very tall hat.", "…ve upuzun bir şapka.", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Tall hat")) + 1),
         C("Standing guard for Christmas.", "Noel için nöbette.", finale=2.2)])


# ---------------------------------------------------------------- 7) Kutup ayısı (40)
def kutup_ayisi():
    pal = {"W": parca(WHITE, "Fur", "Kürk"), "w": parca("#e9ecef", "Paw", "Pati"), "N": parca(BLACK, "Nose", "Burun", tek=True),
           "E": parca(BLACK, "Eye", "Göz", tek=True), "A": parca("#e9ecef", "Ear", "Kulak", tek=True)}
    v = ascii_voksel([
        ("b", [".ww..ww...", "..........", "..........", ".ww..ww..."]),
        ("b", [".WWWWWWWW.", ".WWWWWWWW.", ".WWWWWWWW.", ".WWWWWWWW."]),
        ("b", [".WWWWWWWW.", "WWWWWWWWWN", "WWWWWWWWWN", ".WWWWWWWW."]),
        ("b", ["..........", "..WWWWWEW.", "..WWWWWEW.", ".........."]),
        ("p", ["..........", ".......A..", ".......A..", ".........."]),
    ], pal)
    ekler = [P("plate", -6, -2, 0, ICE, "Ice 2×4", "Buz 2×4", w=2, d=4), P("plate", 5, -2, 0, ICE, "Ice 2×4", "Buz 2×4", w=2, d=4)]
    son = P("plate", 5, 0, 0.4, ORANGE, "Fish 2×1", "Balık 2×1", w=2, glow=True)
    b = birlestir(v, 40, ekler, son)
    tekli("kutup-ayisi-40", 40, "SADECE 40 PARÇA", b, (
        "Bu 40 parçalık model; bembeyaz kürkü, kalın patileri, siyah burnu ve minik kulaklarıyla buzların üzerinde duran sevimli bir kutup ayısını anlatıyor. Son parça olan balık ayının önüne konduğunda balık parlıyor ve kutup ayısının akşam yemeği hazır oluyor.",
        "This 40-piece model shows a cute polar bear standing on the ice, with snow-white fur, thick paws, a black nose and tiny ears. When the fish, the very last piece, is placed in front of the bear, it starts to shine and the polar bear's dinner is served."),
        [C("A polar bear. Forty bricks.", "Bir kutup ayısı. Kırk parça.", at=0.15),
         C("Four big paws…", "Dört kocaman pati…", brick=1),
         C("…a fluffy white body…", "…pofuduk beyaz bir gövde…", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Fur")) + 1),
         C("…and a black nose.", "…ve siyah bir burun.", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Nose")) + 1),
         C("Dinner time!", "Yemek vakti!", finale=2.2)])


# ---------------------------------------------------------------- 8) Kar küreme aracı (45)
def kar_kureme():
    pal = {"K": parca(BLACK, "Wheel", "Tekerlek", tek=True), "C": parca(DGREY, "Chassis", "Şasi"),
           "Y": parca("#ffbe0b", "Body", "Gövde"), "G": parca(ICE, "Window", "Cam", glass=False),
           "O": parca(ORANGE, "Plow blade", "Kar küreği"), "A": parca(DGREY, "Plow arm", "Kürek kolu"),
           "L": parca(GOLD, "Headlight", "Far", glow=True, tek=True), "S": parca(WHITE, "Snow load", "Kar yükü"),
           "T": parca("#ffbe0b", "Cab roof", "Kabin tavanı")}
    v = ascii_voksel([
        ("b", ["..........O", "..KK..KK..O", "..........O", "..........O", "..........O", "..KK..KK..O", "..........O"], "x"),
        ("p", ["..........O", ".CCCCCCCC.O", ".CCCCCCCC.O", ".CCCCCCCCAO", ".CCCCCCCC.O", ".CCCCCCCC.O", "..........O"], "x"),
        ("b", ["...........", ".YYYYYYYY..", ".YYYYYYYYL.", ".YYYYYYYY..", ".YYYYYYYYL.", ".YYYYYYYY..", "..........."], "x"),
        ("b", ["...........", ".SSSSYYGY..", ".SSSSYYYG..", ".SSSSYYYG..", ".SSSSYYYG..", ".SSSSYYGY..", "..........."], "z"),
        ("p", ["...........", "......TTT..", "......TTT..", "......TTT..", "......TTT..", "......TTT..", "..........."], "x"),
    ], pal)
    son = P("round-brick", 2, 0, 5.2, ORANGE, "Warning light", "İkaz lambası", glow=True)
    b = birlestir(v, 45, [], son, maxl=8)
    tekli("kar-kureme-45", 45, "SADECE 45 PARÇA", b, (
        "Bu 45 parçalık model; sarı gövdesi, büyük siyah tekerlekleri, ışıklı farları, arkasındaki kar yükü ve önündeki turuncu küreğiyle karlı yolları açan bir kar küreme aracını anlatıyor. Son parça olan turuncu ikaz lambası kabinin tepesine takıldığında lamba ve farlar yanıyor ve araç yola çıkmaya hazır oluyor.",
        "This 45-piece model shows a snowplow clearing snowy roads, with a yellow body, big black wheels, glowing headlights, a load of snow in the back and an orange plow blade in front. When the orange warning light, the very last piece, is added on top of the cab, the light and headlights turn on and the truck is ready to hit the road."),
        [C("A snowplow. Forty-five bricks.", "Bir kar küreme aracı. Kırk beş parça.", at=0.15),
         C("Wheels and a big plow blade…", "Tekerlekler ve kocaman bir kürek…", brick=1),
         C("…a yellow body…", "…sarı bir gövde…", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Body")) + 1),
         C("…and a load of snow in the back.", "…ve arkada bir yük kar.", brick=next(k for k, p in enumerate(b) if p["name"].startswith("Snow load")) + 1),
         C("Roads are clear!", "Yollar açıldı!", finale=2.2)])


# ---------------------------------------------------------------- 9) Tahmin: kar küresi
def kar_kuresi():
    hucre = {}
    R, cy = 4.6, 1.2
    pal = {"glass": parca("#dff3ff", "Glass dome", "Cam kubbe", glass=True), "base": parca(DWOOD, "Wooden base", "Ahşap kaide"),
           "gold": parca(GOLD, "Gold ring", "Altın halka")}
    for L in range(8):
        y = 1.6 + L * 1.2 + 0.6
        for i in range(-5, 5):
            for j in range(-5, 5):
                d = math.sqrt((i + 0.5) ** 2 + (y - cy - 1.6) ** 2 * 0.0 + (j + 0.5) ** 2 + (y - 1.6) ** 2)
                if R - 1.0 < d <= R:
                    hucre[(L + 2, i + 5, j + 5)] = pal["glass"]
    for i in range(-5, 5):
        for j in range(-5, 5):
            rr = math.hypot(i + 0.5, j + 0.5)
            if rr <= 5.0:
                hucre[(0, i + 5, j + 5)] = pal["base"]
            if 3.4 <= rr <= 4.8:
                hucre[(1, i + 5, j + 5)] = pal["gold"]
    tipler = ["b", "p"] + ["b"] * 8
    ys = [0.0, 1.2] + [round(1.6 + 1.2 * L, 2) for L in range(8)]
    v = {"hucre": hucre, "tip": tipler, "y": ys, "yon": [None] * 10, "ox": -5, "oz": -5}
    ic = [P("plate", -2, -2, 1.2, SNOW, "Snow floor 4×4", "Kar zemini 4×4", w=4, d=4)]
    ic += [P("brick", -2, -1, 1.6, RED, "House 2×2", "Ev 2×2", w=2, d=2), P("plate", -2, -1, 2.8, WHITE, "House roof 2×2", "Ev çatısı 2×2", w=2, d=2),
           P("round-plate", -1.5, 0, 1.6, GOLD, "House light", "Ev ışığı", glow=True)]
    ic += [P("brick", 1, -1, 1.6, BROWN, "Tree trunk 1×1", "Ağaç gövdesi 1×1"), P("plate", 0, -2, 2.8, DGREEN, "Branches 3×3", "Dallar 3×3", w=3, d=3),
           P("round-brick", 1, -1, 3.2, GREEN, "Treetop", "Ağaç tepesi")]
    ic += [P("round-brick", 0, 1, 1.6, WHITE, "Snowman", "Kardan adam"), P("round-plate", 0, 1, 2.8, WHITE, "Snowman head", "Kardan adam kafası"),
           P("round-plate", 0, 1, 3.2, BLACK, "Hat", "Şapka")]
    b = ayarla(v, None, maxl=6, oran=0.0) + ic
    b.sort(key=lambda p: (0 if not p.get("glass") else 1, round(p["y"], 2), p["z"], p["x"]))
    b.append(P("star", -0.5, 0, max(p["y"] for p in b) + 1.2, GOLD, "Top star", "Tepe yıldızı", glow=True))
    n = len(b)
    yaz(f"tahmin-kar-kuresi-{n}", {
        "mode": "guess",
        "title": "GUESS THE BRICKS", "title_tr": "PARÇALARI TAHMİN ET",
        "guess": {"show": 15, "count": 5.0},
        "baseplate": taban(b, 3),
        "camera": kamera(b, 1.0),
        "description": {
            "tr": f"Bu {n} parçalık model; ahşap kaidesi, altın halkası ve şeffaf cam kubbesi içinde minik bir ev, karlı bir ağaç ve küçük bir kardan adam bulunan bir kar küresini anlatıyor. Videonun sonunda her parça tek tek sayılıyor ve tahminini yorumlara yazanlar doğru cevabı görüyor.",
            "en": f"This {n}-piece model shows a snow globe with a wooden base, a golden ring and a clear glass dome, with a tiny house, a snowy tree and a little snowman inside. At the end of the video every piece is counted one by one, so everyone who commented a guess can see the right answer.",
        },
        "bricks": b,
        "captions": [
            C("How many bricks are in this snow globe?", "Bu kar küresinde kaç parça var?", at=0.15, dur=4.3),
            C("Comment your guess before the reveal!", "Cevap gelmeden tahminini yorumlara yaz!", at=4.6, dur=5),
            C("Don't forget the glass… every piece counts.", "Camı unutma… her parça sayılır.", at=9.8, dur=5),
            C("Okay. Let's count.", "Tamam. Sayalım.", at=15, dur=4.4),
            C("Were you close?", "Yaklaşabildin mi?", finale=1.0, dur=4),
        ],
    })


# ---------------------------------------------------------------- 10) Tahmin: ren geyiği ahırı
def geyik_ahiri():
    pal = {"W": parca(WOOD, "Barn wall", "Ahır duvarı"), "w": parca(DWOOD, "Beam", "Kiriş"),
           "R": parca("#9b2226", "Roof", "Çatı"), "S": parca(WHITE, "Roof snow", "Çatı karı"),
           "L": parca(GOLD, "Window", "Pencere", glow=True, tek=True)}
    v = ascii_voksel([
        ("b", ["wWWWWWWWw", "W.......W", "W.......W", "W.......W", "w.......w"]),
        ("b", ["wWWLWLWWw", "W.......W", "L.......L", "W.......W", "w.......w"]),
        ("b", ["wWWWWWWWw", "W.......W", "W.......W", "W.......W", "wwwwwwwww"]),
        ("b", ["RRRRRRRRR", "R.......R", "R.......R", "R.......R", "RRRRRRRRR"]),
        ("b", ["SSSSSSSSS", "SRRRRRRRS", "SR.....RS", "SRRRRRRRS", "SSSSSSSSS"]),
        ("b", [".........", ".SSSSSSS.", ".SRRRRRS.", ".SSSSSSS.", "........."]),
        ("b", [".........", ".........", "..SSSSS..", ".........", "........."]),
    ], pal)
    ox = -4
    ekler = []
    # saman balyaları ve yemlik
    for (x, z) in ((-3, -1), (-2, -1), (2, -1)):
        ekler.append(P("brick", x, z, 0, "#e9c46a", "Hay bale 1×1", "Saman balyası 1×1"))
    ekler.append(P("plate", -3, -1, 1.2, "#e9c46a", "Hay 2×1", "Saman 2×1", w=2))
    # küçük ren geyiği
    rg = [P("brick", -1, 0, 0, BROWN, "Reindeer leg 1×1", "Geyik bacağı 1×1"), P("brick", 1, 0, 0, BROWN, "Reindeer leg 1×1", "Geyik bacağı 1×1"),
          P("brick", -1, 0, 1.2, BROWN, "Reindeer body 3×1", "Geyik gövdesi 3×1", w=3), P("brick", 1, 0, 2.4, BROWN, "Reindeer head 1×1", "Geyik kafası 1×1"),
          P("plate", 1, 0, 3.6, TAN, "Antlers 1×1", "Boynuz 1×1"), P("round-plate", 2, 0, 2.4, RED, "Red nose", "Kırmızı burun", glow=True)]
    ekler += rg
    # çit ve fener
    for x in (-6, -3, 3, 6):
        ekler.append(P("brick", x, 4, 0, BROWN, "Fence post 1×1", "Çit direği 1×1"))
    for x in (-6, 3):
        ekler.append(P("plate", x, 4, 1.2, BROWN, "Fence rail 4×1", "Çit kirişi 4×1", w=4))
    for y in (0, 1.2):
        ekler.append(P("round-brick", 5, 2, y, BLACK, "Lantern post", "Fener direği"))
    ekler.append(P("round-plate", 5, 2, 2.4, GOLD, "Lantern", "Fener", glow=True))
    ekler.append(P("star", 0, 0, 8.4 - 0.0, GOLD, "Barn star", "Ahır yıldızı", glow=True))
    b = ayarla(v, None, maxl=6, oran=0.15) + ekler
    b.sort(key=lambda p: (round(p["y"], 2), p["z"], p["x"]))
    n = len(b)
    yaz(f"tahmin-geyik-ahiri-{n}", {
        "mode": "guess",
        "title": "GUESS THE BRICKS", "title_tr": "PARÇALARI TAHMİN ET",
        "guess": {"show": 15, "count": 5.0},
        "baseplate": taban(b, 3),
        "camera": kamera(b, 1.0),
        "description": {
            "tr": f"Bu {n} parçalık model; ahşap duvarları, ışıklı pencereleri ve karlı kırmızı çatısıyla bir ahırı, içindeki saman balyalarını, kırmızı burunlu küçük bir ren geyiğini, çiti ve yanan feneri anlatıyor. Videonun sonunda her parça tek tek sayılıyor ve tahminini yorumlara yazanlar doğru cevabı görüyor.",
            "en": f"This {n}-piece model shows a barn with wooden walls, glowing windows and a snowy red roof, with hay bales inside, a little red-nosed reindeer, a fence and a glowing lantern. At the end of the video every piece is counted one by one, so everyone who commented a guess can see the right answer.",
        },
        "bricks": b,
        "captions": [
            C("How many bricks did this reindeer stable take?", "Bu ren geyiği ahırı kaç parça?", at=0.15, dur=4.3),
            C("Comment your guess before the reveal!", "Cevap gelmeden tahminini yorumlara yaz!", at=4.6, dur=5),
            C("Look inside… the hay, the little reindeer…", "İçine bak… saman, minik ren geyiği…", at=9.8, dur=5),
            C("Okay. Let's count.", "Tamam. Sayalım.", at=15, dur=4.4),
            C("Were you close?", "Yaklaşabildin mi?", finale=1.0, dur=4),
        ],
    })


# ---------------------------------------------------------------- Şekil fonksiyonundan voksel
def sekil_voksel(f, xr, yr, zr, tip0=None):
    """f(x, y, z) → parça ya da None; hücre merkezleri dünya koordinatında. Katmanlar tuğla (1.2)."""
    hucre = {}
    nL = yr
    for L in range(nL):
        y = L * 1.2 + 0.6
        for i in range(xr[0], xr[1]):
            for j in range(zr[0], zr[1]):
                p = f(i + 0.5, y, j + 0.5)
                if p:
                    hucre[(L, i - xr[0], j - zr[0])] = p
    return {"hucre": hucre, "tip": ["b"] * nL, "y": [round(1.2 * L, 2) for L in range(nL)], "yon": [None] * nL,
            "ox": xr[0], "oz": zr[0]}


def uydur(yap, hedef, maxl=4, s0=0.3, adim=0.02, pay=1.25):
    """Ölçeği büyüterek hedef parça sayısına ulaşılabilen ilk şekli bulur."""
    s = s0
    while s < 20:
        v = yap(s)
        smin, smax = aralik(v, maxl)
        if smax >= hedef * pay and smin <= hedef:
            return v
        if smin > hedef:
            raise ValueError(f"ölçek {s}: en az {smin} parça, hedef {hedef}")
        s += adim
    raise ValueError("uygun ölçek yok")


# ---------------------------------------------------------------- 11) Baston şeker 5 vs 50 vs 500
def baston_yap(s):
    red, white = parca(CANDY, "Red stripe", "Kırmızı şerit"), parca(WHITE, "White stripe", "Beyaz şerit")
    Hs, Rh, r = 7.0 * s, 2.2 * s, 0.85 * s
    pts = []
    for k in range(60):
        pts.append((0.0, Hs * k / 59))
    for k in range(1, 61):
        a = math.pi - math.pi * k / 60
        pts.append((Rh + Rh * math.cos(a), Hs + Rh * math.sin(a)))
    for k in range(1, 15):
        pts.append((2 * Rh, Hs - 1.4 * s * k / 14))
    uz = [0.0]
    for a, b_ in zip(pts, pts[1:]):
        uz.append(uz[-1] + math.dist(a, b_))
    def f(x, y, z):
        x -= Rh * 0.5
        best, bi = 1e9, 0
        for q, (px, py) in enumerate(pts):
            d = (x - px) ** 2 + (y - py - r) ** 2 + z * z
            if d < best:
                best, bi = d, q
        if best <= r * r:
            return red if int((uz[bi] + 0.35 * z) / (1.25 * max(s, 0.8))) % 2 == 0 else white
        return None
    m = int(Rh * 2 + r + 4)
    return sekil_voksel(f, (-m, m), int((Hs + Rh + 2 * r) / 1.2) + 2, (-int(r) - 2, int(r) + 2))


def baston():
    g5 = [P("brick", 0, 0, 0, CANDY, "Red stripe 1×1", "Kırmızı şerit 1×1"), P("brick", 0, 0, 1.2, WHITE, "White stripe 1×1", "Beyaz şerit 1×1"),
          P("brick", 0, 0, 2.4, CANDY, "Red stripe 1×1", "Kırmızı şerit 1×1"), P("brick", 0, 0, 3.6, WHITE, "Hook 2×1", "Kanca 2×1", w=2),
          P("brick", 1, 0, 2.4 + 0.0, CANDY, "Hook tip 1×1", "Kanca ucu 1×1")]
    g5[-1]["y"] = 2.4
    g5 = [g5[0], g5[1], g5[2], g5[4], g5[3]]
    g5[3]["x"] = 1; g5[3]["y"] = 2.4
    g50 = ayarla(uydur(baston_yap, 50), 50)
    g500 = ayarla(uydur(baston_yap, 500, maxl=4, s0=1.0, adim=0.05), 500)
    for g in (g50, g500):
        g.sort(key=lambda p: (round(p["y"], 2), p["z"], p["x"]))
    gs = (g5, g50, g500)
    b5, b50, b500 = (kutu(g) for g in gs)
    kaydir(g5, -14, 3); kaydir(g50, -7.5, 1); kaydir(g500, 5, 0)
    hepsi = g5 + g50 + g500
    cam = kamera(hepsi, 0.92, bak=0.42)
    cam.update({"mode": "sway", "swayDeg": 7})
    yaz("baston-5-50-500", {
        "mode": "compare",
        "title": "5 vs 50 vs 500", "title_tr": "5'e karşı 50'ye karşı 500",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.4,
        "baseplate": taban(hepsi, 2),
        "camera": cam,
        "finaleLength": 6,
        "description": {
            "tr": "Bu videoda aynı Noel baston şekeri üç farklı parça bütçesiyle yan yana kuruluyor: 5, 50 ve 500 parça. 5 parçalık olan birkaç saniyede biterken 500 parçalık olan kıvrımlı kancası ve kırmızı-beyaz şeritleriyle en sona kalıyor.",
            "en": "In this video the same Christmas candy cane is built side by side with three brick budgets: 5, 50 and 500 pieces. The 5-piece one is done in seconds, while the 500-piece one finishes last with a smooth hook and red and white stripes.",
        },
        "groups": [
            {"label": "5", "label_tr": "5 parçalık", "offset": [0, 0], "duration": 4, "bricks": g5},
            {"label": "50", "label_tr": "50 parçalık", "offset": [0, 0], "duration": 16, "bricks": g50},
            {"label": "500", "label_tr": "500 parçalık", "offset": [0, 0], "duration": 34, "bricks": g500},
        ],
        "captions": [
            C("Same candy cane. Three budgets.", "Aynı baston şeker. Üç bütçe.", at=0.15, dur=3),
            C("Five bricks… it's a hook. Sort of.", "Beş parça… bir kanca. Sayılır.", groupDone=0, dur=4),
            C("Fifty bricks gets real stripes.", "Elli parçayla gerçek şeritler geliyor.", groupDone=1, dur=5),
            C("And five hundred? A smooth curve, all the way round.", "Peki beş yüz? Baştan sona yumuşacık bir kıvrım.", at=27, dur=6),
            C("Which one would you eat first?", "İlk hangisini yerdin?", finale=2.4, dur=3.6),
        ],
    })


# ---------------------------------------------------------------- 12) Penguen 5 vs 50 vs 500
def penguen_yap(s):
    blk, wht, org = parca(BLACK, "Black feathers", "Siyah tüy"), parca(WHITE, "White belly", "Beyaz karın"), parca(ORANGE, "Beak and feet", "Gaga ve ayak")
    eye = parca("#111111", "Eye", "Göz", tek=True)
    cyb, ryb, rxb, rzb = 3.2 * s, 3.0 * s, 2.0 * s, 1.8 * s
    cyh, rh = 7.0 * s, 1.7 * s
    def f(x, y, z):
        if y < 0.6 + 0.01 and 0 < z < rzb + 0.8 and abs(x) < rxb * 0.8 and abs(x) > 0.2 * s:
            return org
        eb = (x / rxb) ** 2 + ((y - cyb) / ryb) ** 2 + (z / rzb) ** 2
        eh = (x ** 2 + (y - cyh) ** 2 + z ** 2) / (rh * rh)
        if eh <= 1:
            if s > 1.6 and z > rh * 0.55 and abs(abs(x) - 0.65 * s) < 0.55 and abs(y - (cyh + 0.35 * s)) < 0.6:
                return eye
            if z > rh * 0.45 and y < cyh + 0.15 * s and abs(x) < rh * 0.7:
                return wht
            return blk
        if z > rh * 0.6 and abs(x) < 0.5 * s + 0.4 and abs(y - (cyh - 0.1 * s)) < 0.5 * s + 0.3 and z < rh + 1.0 * s + 0.4:
            return org
        if eb <= 1:
            if z > 0.2 * rzb and (x / (rxb * 0.75)) ** 2 + ((y - cyb + 0.2 * s) / (ryb * 0.85)) ** 2 < 1:
                return wht
            return blk
        fl = ((abs(x) - rxb) / (0.45 * s + 0.35)) ** 2 + ((y - cyb) / (1.8 * s)) ** 2 + (z / (0.9 * s + 0.3)) ** 2
        if fl <= 1:
            return blk
        return None
    m = int(rxb + 2)
    return sekil_voksel(f, (-m - 1, m + 1), int((cyh + rh) / 1.2) + 2, (-int(rzb) - 2, int(rzb + 2 * s) + 3))


def penguen():
    g5 = [P("plate", -1, -1, 0, ORANGE, "Feet 2×2", "Ayak 2×2", w=2, d=2), P("brick", -1, -1, 0.4, BLACK, "Body 2×1", "Gövde 2×1", w=2),
          P("brick", -1, 0, 0.4, WHITE, "Belly 2×1", "Karın 2×1", w=2), P("brick", -1, -1, 1.6, BLACK, "Head 2×2", "Kafa 2×2", w=2, d=2),
          P("plate", -0.5, 1, 2.0, ORANGE, "Beak 1×1", "Gaga 1×1")]
    g50 = ayarla(uydur(penguen_yap, 50, s0=0.5), 50)
    g500 = ayarla(uydur(penguen_yap, 500, s0=1.0, adim=0.04), 500)
    for g in (g50, g500):
        g.sort(key=lambda p: (round(p["y"], 2), p["z"], p["x"]))
    kaydir(g5, -14, 2); kaydir(g50, -7.5, 0); kaydir(g500, 5, 0)
    hepsi = g5 + g50 + g500
    cam = kamera(hepsi, 0.92, bak=0.42)
    cam.update({"mode": "sway", "swayDeg": 7})
    yaz("penguen-5-50-500", {
        "mode": "compare",
        "title": "5 vs 50 vs 500", "title_tr": "5'e karşı 50'ye karşı 500",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.4,
        "baseplate": taban(hepsi, 2),
        "camera": cam,
        "finaleLength": 6,
        "description": {
            "tr": "Bu videoda aynı penguen üç farklı parça bütçesiyle yan yana kuruluyor: 5, 50 ve 500 parça. 5 parçalık olan birkaç saniyede biterken 500 parçalık olan yuvarlak gövdesi, beyaz karnı, kanatları ve turuncu gagasıyla en sona kalıyor.",
            "en": "In this video the same penguin is built side by side with three brick budgets: 5, 50 and 500 pieces. The 5-piece one is done in seconds, while the 500-piece one finishes last with a round body, a white belly, flippers and an orange beak.",
        },
        "groups": [
            {"label": "5", "label_tr": "5 parçalık", "offset": [0, 0], "duration": 4, "bricks": g5},
            {"label": "50", "label_tr": "50 parçalık", "offset": [0, 0], "duration": 16, "bricks": g50},
            {"label": "500", "label_tr": "500 parçalık", "offset": [0, 0], "duration": 34, "bricks": g500},
        ],
        "captions": [
            C("Same penguin. Three budgets.", "Aynı penguen. Üç bütçe.", at=0.15, dur=3),
            C("Five bricks… honestly, kind of cute.", "Beş parça… dürüst olmak gerekirse, biraz tatlı.", groupDone=0, dur=4),
            C("Fifty bricks gives him a belly and flippers.", "Elli parçayla karnı ve kanatları oluyor.", groupDone=1, dur=5),
            C("And five hundred? A round, waddling penguin.", "Peki beş yüz? Yuvarlak, paytak paytak bir penguen.", at=27, dur=6),
            C("Which one is your favorite?", "Senin favorin hangisi?", finale=2.4, dur=3.6),
        ],
    })


# ---------------------------------------------------------------- 13) Noel Baba'nın atölyesi 10 / 100 / 1.000 (+ uzun video)
def atolye_10():
    return [
        P("plate", -2, -2, 0, GREY, "Floor 4×4", "Zemin 4×4", w=4, d=4),
        P("brick", -2, -2, 0.4, "#2d6a4f", "Wall 1×4", "Duvar 1×4", d=4),
        P("brick", 1, -2, 0.4, "#2d6a4f", "Wall 1×4", "Duvar 1×4", d=4),
        P("brick", -1, -2, 0.4, "#2d6a4f", "Wall 2×1", "Duvar 2×1", w=2),
        P("brick", -1, 1, 0.4, DWOOD, "Door 2×1", "Kapı 2×1", w=2),
        P("plate", -2, -2, 1.6, "#b3261e", "Roof 4×4", "Çatı 4×4", w=4, d=4),
        P("plate", -2, -1, 2.0, WHITE, "Roof snow 4×2", "Çatı karı 4×2", w=4, d=2),
        P("brick", 0, -2, 2.0, "#7d2e1f", "Chimney 1×1", "Baca 1×1"),
        P("brick", 2, 1, 0, RED, "Gift 1×1", "Hediye 1×1"),
        P("plate", -1, 2, 0, GOLD, "Workshop sign 2×1", "Atölye tabelası 2×1", w=2, glow=True),
    ]


def atolye_govde(W, D, kat, pencereler, kapi_genislik, cati_kat):
    """Duvar + çatı vokselleri; (hücre sözlüğü, katman tipleri, y'ler) döndürür."""
    duvar_p = parca("#2d6a4f", "Wall", "Duvar"); kose = parca("#1b4332", "Corner post", "Köşe direği")
    pen = parca(GOLD, "Window", "Pencere", glow=True, tek=True); kapi = parca(DWOOD, "Door", "Kapı")
    cat = parca("#b3261e", "Roof", "Çatı"); kar = parca(WHITE, "Roof snow", "Çatı karı"); trim = parca("#ffd23f", "Gold trim", "Altın süs")
    zem = parca(GREY, "Floor", "Zemin")
    hucre, tip, ys, y = {}, [], [], 0.0
    gx, gz = W + 2, D + 2
    tip.append("p"); ys.append(0.0)
    for i in range(1, W + 1):
        for j in range(1, D + 1):
            hucre[(0, i, j)] = zem
    y = 0.4
    kc = (W + 1) // 2
    for L in range(kat):
        tip.append("b"); ys.append(round(y, 2))
        LL = len(tip) - 1
        for i in range(1, W + 1):
            for j in range(1, D + 1):
                if i in (1, W) or j in (1, D):
                    p = kose if (i in (1, W) and j in (1, D)) else duvar_p
                    if j == D and abs(i - kc - 0.5) < kapi_genislik / 2 and L < min(3, kat - 1):
                        p = kapi
                    elif L % 3 == 1 and p is duvar_p and ((j in (1, D) and i % 3 == 0) or (i in (1, W) and j % 3 == 0)):
                        p = pen
                    hucre[(LL, i, j)] = p
        y += 1.2
    tip.append("p"); ys.append(round(y, 2))
    LL = len(tip) - 1
    for i in range(1, W + 1):
        for j in range(1, D + 1):
            if i in (1, W) or j in (1, D):
                hucre[(LL, i, j)] = trim
    y += 0.4
    # çatı (z yönünde kademeli, x boyunca mahya), bir hücre saçak
    for k in range(cati_kat):
        zf, zb = k, gz - 1 - k
        if zf > zb:
            break
        tip.append("b"); ys.append(round(y, 2))
        LL = len(tip) - 1
        for i in range(0, gx):
            for j in sorted({zf, zb}):
                hucre[(LL, i, j)] = kar if (k == cati_kat - 1 or zf + 1 > zb - 1) else cat
            if i in (1, W):
                for j in range(zf + 1, zb):
                    hucre[(LL, i, j)] = duvar_p
        y += 1.2
    return {"hucre": hucre, "tip": tip, "y": ys, "yon": [None] * len(tip), "ox": -(gx // 2), "oz": -(gz // 2), "tepe": y}


def oyuncak_ekle(b, x, z, tur, y=0):
    if tur == "tren":
        b += [P("brick", x, z, y, RED, "Toy train 2×1", "Oyuncak tren 2×1", w=2), P("brick", x + 2, z, y, BLUE, "Toy wagon 1×1", "Oyuncak vagon 1×1"),
              P("round-brick", x, z, y + 1.2, BLACK, "Train chimney", "Tren bacası")]
    elif tur == "ayi":
        b += [P("brick", x, z, y, TAN, "Teddy body 1×1", "Oyuncak ayı gövdesi 1×1"), P("round-brick", x, z, y + 1.2, TAN, "Teddy head", "Oyuncak ayı kafası")]
    elif tur == "hediye":
        renk = (RED, BLUE, GREEN, PINK, GOLD)[(int(x * 3 + z * 7) % 5)]
        b += [P("brick", x, z, y, renk, "Gift 1×1", "Hediye 1×1"), P("round-plate", x, z, y + 1.2, GOLD if renk != GOLD else RED, "Bow", "Fiyonk")]
    elif tur == "elf":
        b += [P("brick", x, z, y, GREEN, "Elf body 1×1", "Elf gövdesi 1×1"), P("brick", x, z, y + 1.2, SKIN, "Elf head 1×1", "Elf kafası 1×1"),
              P("round-plate", x, z, y + 2.4, RED, "Elf hat", "Elf şapkası")]
    elif tur == "baston":
        b += [P("round-brick", x, z, y, CANDY, "Candy cane post", "Baston direk"), P("round-brick", x, z, y + 1.2, WHITE, "Candy cane post", "Baston direk"),
              P("round-plate", x, z, y + 2.4, CANDY, "Candy cane top", "Baston tepesi")]


def atolye_100():
    v = atolye_govde(6, 6, 3, None, 2, 4)
    ekler = []
    oyuncak_ekle(ekler, 5, -3, "hediye"); oyuncak_ekle(ekler, 5, -1, "hediye"); oyuncak_ekle(ekler, -6, 2, "elf")
    oyuncak_ekle(ekler, -6, -2, "baston"); oyuncak_ekle(ekler, 5, 2, "baston")
    agac(ekler, -6, -5, 2)
    lamba(ekler, 4, 5)
    for z in (5, 6):
        ekler.append(P("plate", -1, z, 0, GREY, "Path stone 2×1", "Yol taşı 2×1", w=2))
    son = P("plate", -1, 4, 0, GOLD, "Workshop sign 2×1", "Atölye tabelası 2×1", w=2, glow=True)
    son["y"] = round(0.4 + 1.2 * 3 + 0.4, 2)
    son["z"] = 3
    return birlestir(v, 100, ekler, son, maxl=4)


def atolye_1000():
    v = atolye_govde(16, 12, 7, None, 4, 8)
    ekler = []
    # içeride görünmeyen kısımlar yerine bahçe: oyuncak tezgâhları, elfler, hediye yığınları, kızak
    for k, x in enumerate(range(-14, 15, 4)):
        oyuncak_ekle(ekler, x, 11, ("elf", "hediye", "ayi", "tren", "hediye", "elf", "ayi", "hediye")[k % 8])
    for k, z in enumerate(range(-8, 9, 3)):
        oyuncak_ekle(ekler, -15, z, ("hediye", "elf", "ayi", "hediye", "tren", "elf")[k % 6])
        oyuncak_ekle(ekler, 14, z, ("ayi", "hediye", "elf", "tren", "hediye", "ayi")[k % 6])
    for x in (-5, 4):
        oyuncak_ekle(ekler, x, 9, "baston")
    for x, z in ((-13, -11), (13, -11), (-13, 14), (13, 14)):
        agac(ekler, x, z, 3)
    for x, z in ((-9, 13), (8, 13)):
        lamba(ekler, x, z)
    # kızak
    for zz in (-1, 1):
        ekler.append(P("plate", 17, zz + 13, 0, GOLD, "Sleigh runner 1×6", "Kızak ayağı 1×6", d=6) if False else P("plate", -4 + 0, zz + 14, 0, GOLD, "Sleigh runner 6×1", "Kızak ayağı 6×1", w=6))
    ekler.append(P("brick", -4, 13, 0.4, RED, "Sleigh body 6×3", "Kızak gövdesi 6×3", w=6, d=3))
    ekler.append(P("brick", -4, 13, 1.6, RED, "Sleigh back 1×3", "Kızak arkalığı 1×3", d=3))
    ekler.append(P("brick", -2, 13, 1.6, TAN, "Gift sack 2×2", "Hediye çuvalı 2×2", w=2, d=2))
    for z in range(6, 13):
        ekler.append(P("plate", -2, z + 0, 0, GREY, "Path stone 4×1", "Yol taşı 4×1", w=4)) if z < 8 else None
    son = P("star", -0.5, 0, round(v["tepe"], 2), GOLD, "Workshop star", "Atölye yıldızı", glow=True)
    return birlestir(v, 1000, ekler, son, maxl=4)


def atolyeler():
    a10, a100, a1000 = atolye_10(), atolye_100(), atolye_1000()
    ortak = {"description": {
        "tr": "Bu videoda Noel Baba'nın atölyesi üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık atölye sadece duvar, kapı ve çatıdan oluşurken 1.000 parçalık atölye ışıklı pencereleri, karlı çatısı, çalışan elfleri, oyuncakları, hediye yığınları ve kızağıyla bütün bir Kuzey Kutbu köyüne dönüşüyor.",
        "en": "In this video Santa's workshop is built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece workshop is just walls, a door and a roof, while the 1,000-piece one turns into a whole North Pole village with glowing windows, a snowy roof, busy elves, toys, piles of gifts and Santa's sleigh.",
    }}
    s10, s100, s1000 = (kaydir([dict(p) for p in a10], -16, 16), kaydir([dict(p) for p in a100], 16, 16),
                        kaydir([dict(p) for p in a1000], 0, -8))
    yaz("atolye-10-100-1000", {
        "mode": "compare",
        "title": "10 vs 100 vs 1,000", "title_tr": "10'a karşı 100'e karşı 1.000",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.0,
        "baseplate": {"w": 52, "d": 52, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 9, "radius": 168, "height": 92, "lookY": 6, "fov": 30},
        "finaleLength": 4.5,
        **ortak,
        "groups": [
            {"label": "10", "label_tr": "10 parçalık", "offset": [0, 0], "duration": 5, "bricks": s10},
            {"label": "100", "label_tr": "100 parçalık", "offset": [0, 0], "duration": 12, "bricks": s100},
            {"label": "1,000", "label_tr": "1.000 parçalık", "offset": [0, 0], "duration": 21, "bricks": s1000},
        ],
        "captions": [
            C("Santa's workshop. Ten, a hundred, a thousand.", "Noel Baba'nın atölyesi. On, yüz, bin.", at=0.15, dur=3),
            C("Ten bricks… the elves will need more room.", "On parça… elflere daha çok yer lazım.", groupDone=0, dur=4),
            C("A hundred adds windows, a sign, a candy cane gate.", "Yüz parça pencere, tabela ve baston şeker kapı ekliyor.", groupDone=1, dur=5),
            C("And a thousand? A whole North Pole village.", "Peki bin? Koca bir Kuzey Kutbu köyü.", at=20, dur=6),
            C("Watch the full build on my channel.", "Tam yapımı kanalımda izle.", finale=1.2, dur=3.3),
        ],
    })

    def ilk(g, ad):
        return next(k for k, p in enumerate(g) if p["name"].startswith(ad)) + 1
    altyazi = {
        "atolye-10": [C("Ten bricks. Walls, a door, a roof… and a tiny sign.", "On parça. Duvarlar, kapı, çatı… ve minicik bir tabela.", brick=1, dur=5),
                      C("Santa's smallest workshop.", "Noel Baba'nın en küçük atölyesi.", finale=0.4, dur=3)],
        "atolye-100": [C("A hundred bricks. Now the workshop gets real walls.", "Yüz parça. Atölye artık gerçek duvarlara kavuşuyor.", brick=1, dur=6),
                       C("Glowing windows for late-night toy making.", "Gece oyuncak yapımı için ışıklı pencereler.", brick=ilk(a100, "Window"), dur=4),
                       C("A red roof, covered in snow.", "Karla kaplı kırmızı bir çatı.", brick=ilk(a100, "Roof"), dur=4),
                       C("Gifts, an elf, candy canes and a tree outside.", "Dışarıda hediyeler, bir elf, baston şekerler ve bir ağaç.", brick=ilk(a100, "Gift"), dur=5),
                       C("And the sign goes up last.", "Ve tabela en son asılıyor.", finale=0.4, dur=4)],
        "atolye-1000": [C("And now… a thousand bricks. Let's build the real thing.", "Ve şimdi… bin parça. Gerçeğini yapalım.", brick=1, dur=6),
                        C("A big stone floor first.", "Önce kocaman bir taş zemin.", brick=2, dur=4),
                        C("Six rows of walls. Every window will glow at the end.", "Altı sıra duvar. Sonunda her pencere yanacak.", brick=ilk(a1000, "Wall"), dur=6),
                        C("Halfway there. Five hundred bricks in.", "Yolun yarısındayız. Beş yüz parça oldu.", brick=500, dur=5),
                        C("Now the roof, row by row.", "Şimdi çatı, sıra sıra.", brick=ilk(a1000, "Roof"), dur=5),
                        C("The elves get to work: toys, teddy bears, trains…", "Elfler işbaşında: oyuncaklar, ayıcıklar, trenler…", brick=ilk(a1000, "Elf"), dur=6),
                        C("Santa's sleigh is parked outside.", "Noel Baba'nın kızağı dışarıda bekliyor.", brick=ilk(a1000, "Sleigh"), dur=5),
                        C("Last brick… the star on top. And now — the lights.", "Son parça… tepedeki yıldız. Ve şimdi — ışıklar.", brick=1000, dur=5)],
    }
    for ad, g, n in (("atolye-10", a10, 10), ("atolye-100", a100, 100), ("atolye-1000", a1000, 1000)):
        yaz(ad, {
            "title": f"{n:,} BRICKS", "title_tr": f"{n:,} PARÇA".replace(",", "."),
            "doneText": "DONE!", "doneText_tr": "BİTTİ!",
            "baseplate": taban(g, 2),
            "camera": kamera(g), "cameraYatay": kamera(g, yatay=True),
            **ortak,
            "bricks": g,
            "captions": altyazi[ad],
        })
    yaz("atolye-karsilastirma-yatay", {
        "mode": "compare",
        "title": "10 vs 100 vs 1,000", "title_tr": "10'a karşı 100'e karşı 1.000",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 99,
        "baseplate": {"w": 52, "d": 52, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 10, "radius": 120, "height": 70, "lookY": 0, "fov": 30},
        "cameraYatay": {"mode": "sway", "swayDeg": 10, "radius": 112, "height": 64, "lookY": 3, "fov": 30},
        "finaleLength": 8,
        **ortak,
        "groups": [
            {"label": "10", "label_tr": "10 parçalık", "offset": [0, 0], "duration": 5, "bricks": s10},
            {"label": "100", "label_tr": "100 parçalık", "offset": [0, 0], "duration": 12, "bricks": s100},
            {"label": "1,000", "label_tr": "1.000 parçalık", "offset": [0, 0], "duration": 21, "bricks": s1000},
        ],
        "captions": [
            C("Santa's workshop, three ways. Ten bricks, a hundred, and a thousand.", "Noel Baba'nın atölyesi, üç farklı şekilde. On parça, yüz ve bin.", at=0.15, dur=3),
            C("Same idea, very different results.", "Aynı fikir, bambaşka sonuçlar.", at=3.4, dur=4),
            C("Let's build all three, starting small.", "Üçünü de kuralım, küçükten başlayarak.", at=8, dur=5),
            C("Stay until the end — the big one lights up.", "Sona kadar kal — büyük olanın ışıkları yanacak.", at=14, dur=6),
            C("Ten, a hundred, a thousand. Which one would you work in?", "On, yüz, bin. Sen hangisinde çalışırdın?", finale=0.6, dur=3.6),
            C("Tell me what I should build next!", "Sırada ne yapayım, yorumlarda söyle!", finale=4.3, dur=3.7),
        ],
    })


# ---------------------------------------------------------------- 14) Noel sabahı hediyeleri 10 / 100 / 1.000
def koni_agac(s, ox=0, oz=0):
    """Voksel Noel ağacı (koni) + süsler; ölçek s."""
    yesil, koyu = parca(GREEN, "Branches", "Dallar"), parca(DGREEN, "Branches", "Dallar")
    gov = parca(BROWN, "Trunk", "Gövde")
    sus = [parca(c, "Ornament", "Süs", glow=True, tek=True) for c in (RED, GOLD, BLUE, PINK)]
    Ht, Rb = 9.5 * s, 3.6 * s
    def f(x, y, z):
        r = math.hypot(x, z)
        if y < 1.2 * s + 0.6 and r < 0.75 * s + 0.3:
            return gov
        if y >= 1.2 * s:
            rr = Rb * (1 - (y - 1.2 * s) / (Ht - 1.2 * s))
            if r <= rr:
                if r > rr - 1.05 and (int(x * 3.1 + y * 5.3 + z * 7.7) % 7 == 0):
                    return sus[int(x * 1.7 + y * 2.3 + z * 1.1) % 4]
                return koyu if int(y / 1.2) % 2 else yesil
        return None
    m = int(Rb) + 2
    return sekil_voksel(f, (-m + ox, m + ox), int(Ht / 1.2) + 1, (-m + oz, m + oz))


def hediye_kutusu(b, x, z, y, w, d, h, k):
    renk = (RED, BLUE, GREEN, PINK, GOLD, "#8338ec", ORANGE)[k % 7]
    kur = GOLD if renk not in (GOLD, ORANGE) else RED
    for L in range(h):
        b.append(P("brick", x, z, y + 1.2 * L, renk, f"Gift box {w}×{d}", f"Hediye kutusu {w}×{d}", w=w, d=d))
    b.append(P("plate", x, z, y + 1.2 * h, kur, f"Ribbon {w}×{d}", f"Kurdele {w}×{d}", w=w, d=d))
    b.append(P("round-plate", x + (w - 1) / 2, z + (d - 1) / 2, y + 1.2 * h + 0.4, kur, "Bow", "Fiyonk", glow=True))


def hediyeler_10():
    b = [P("brick", 0, 0, 0, BROWN, "Tree trunk 1×1", "Ağaç gövdesi 1×1"),
         P("plate", -1, -1, 1.2, DGREEN, "Branches 3×3", "Dallar 3×3", w=3, d=3),
         P("round-brick", 0, 0, 1.6, GREEN, "Treetop", "Ağaç tepesi")]
    hediye_kutusu(b, -2, 2, 0, 1, 1, 1, 0)  # 3 parça
    hediye_kutusu(b, 1, 2, 0, 1, 1, 1, 1)   # 3 parça
    b = b[:9]
    b.append(P("star", 0, 0, 2.8, GOLD, "Tree star", "Ağaç yıldızı", glow=True))
    assert len(b) == 10, len(b)
    return b


def hediyeler_n(hedef, s, kutular):
    v = koni_agac(s)
    ek = []
    for k, (x, z, w, d, h) in enumerate(kutular):
        hediye_kutusu(ek, x, z, 0, w, d, h, k)
    son = P("star", -0.5, -0.5, round(int(9.5 * s / 1.2 + 1) * 1.2, 2), GOLD, "Tree star", "Ağaç yıldızı", glow=True)
    # ağacın tepesini bul
    tepe = max(L for (L, i, j) in v["hucre"]) + 1
    son["y"] = round(1.2 * tepe, 2)
    return birlestir(v, hedef, ek, son, maxl=4)


def hediyeler():
    g10 = hediyeler_10()
    k100 = [(-4, 3, 2, 2, 1), (2, 3, 2, 1, 1), (3, 0, 1, 2, 1), (-5, -1, 1, 1, 1), (0, 4, 1, 1, 1), (-2, 4, 1, 1, 2)]
    g100 = hediyeler_n(100, 1.2, k100)
    k1000 = []
    k = 0
    for ang in range(0, 360, 18):
        a = math.radians(ang)
        rr = 8.5 + (k % 3) * 2.2
        w, d, h = (2, 2, 2) if k % 4 == 0 else (2, 1, 1) if k % 4 == 1 else (1, 2, 1) if k % 4 == 2 else (3, 2, 1)
        k1000.append((round(math.cos(a) * rr - w / 2), round(math.sin(a) * rr - d / 2), w, d, h))
        k += 1
    for ang in range(9, 360, 24):
        a = math.radians(ang)
        k1000.append((round(math.cos(a) * 14.5), round(math.sin(a) * 14.5), 2, 2, 1 + (ang // 24) % 2))
    # çakışanları ayıkla
    dolu, temiz = set(), []
    for (x, z, w, d, h) in k1000:
        hc = {(x + i, z + j) for i in range(w) for j in range(d)}
        if hc & dolu:
            continue
        dolu |= {(x + i + a, z + j + c) for i in range(w) for j in range(d) for a in (-1, 0, 1) for c in (-1, 0, 1)}
        temiz.append((x, z, w, d, h))
    g1000 = hediyeler_n(1000, 2.35, temiz)
    s10, s100, s1000 = kaydir(g10, -16, 15), kaydir(g100, 15, 15), kaydir(g1000, 0, -8)
    yaz("hediyeler-10-100-1000", {
        "mode": "compare",
        "title": "10 vs 100 vs 1,000", "title_tr": "10'a karşı 100'e karşı 1.000",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.0,
        "baseplate": {"w": 52, "d": 52, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 9, "radius": 168, "height": 92, "lookY": 8, "fov": 30},
        "finaleLength": 4.5,
        "description": {
            "tr": "Bu videoda Noel sabahı ağacın altındaki hediyeler üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık sahnede minik bir ağaç ve iki hediye varken 1.000 parçalık sahnede süslerle dolu kocaman bir Noel ağacı ve etrafını saran onlarca renkli hediye kutusu yer alıyor.",
            "en": "In this video the gifts under the tree on Christmas morning are built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece scene has a tiny tree and two gifts, while the 1,000-piece scene has a huge Christmas tree full of ornaments surrounded by dozens of colorful gift boxes.",
        },
        "groups": [
            {"label": "10", "label_tr": "10 parçalık", "offset": [0, 0], "duration": 5, "bricks": s10},
            {"label": "100", "label_tr": "100 parçalık", "offset": [0, 0], "duration": 12, "bricks": s100},
            {"label": "1,000", "label_tr": "1.000 parçalık", "offset": [0, 0], "duration": 21, "bricks": s1000},
        ],
        "captions": [
            C("Christmas morning. Ten, a hundred, a thousand.", "Noel sabahı. On, yüz, bin.", at=0.15, dur=3),
            C("Ten bricks: a tiny tree, two little gifts.", "On parça: minik bir ağaç, iki küçük hediye.", groupDone=0, dur=4),
            C("A hundred: ornaments and a pile of presents.", "Yüz: süsler ve bir yığın hediye.", groupDone=1, dur=5),
            C("And a thousand? The best Christmas morning ever.", "Peki bin? Gelmiş geçmiş en güzel Noel sabahı.", at=20, dur=6),
            C("Which gift would you open first?", "İlk hangi hediyeyi açardın?", finale=1.2, dur=3.3),
        ],
    })


MODELLER = {
    "zencefil-ev-40": zencefil_ev, "noel-baba-35": noel_baba, "celenk-24": celenk, "somine-56": somine,
    "elf-20": elf, "findikkiran-30": findikkiran, "kutup-ayisi-40": kutup_ayisi, "kar-kureme-45": kar_kureme,
    "tahmin-kar-kuresi": kar_kuresi, "tahmin-geyik-ahiri": geyik_ahiri,
    "baston-5-50-500": baston, "penguen-5-50-500": penguen, "atolye": atolyeler, "hediyeler-10-100-1000": hediyeler,
}

if __name__ == "__main__":
    for s in sys.argv[1:] or list(MODELLER):
        MODELLER[s]()
