"""BRIXFORGE model oluşturucu.

Elle ya da prosedürel olarak tasarlanan modelleri modeller/*.json dosyalarına yazar.
Kullanım:  python3 modeller/olustur.py            (hepsi)
           python3 modeller/olustur.py geyik-30   (tek model)

Koordinatlar: x, z = parçanın sol-ön köşesi (stud birimi), y = alt yüksekliği.
Yükseklikler: brick 1.2, plate 0.4, round-plate 0.4, round-brick 1.2.
"""
import json
import math
import os
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
H = {"brick": 1.2, "plate": 0.4, "round-plate": 0.4, "round-brick": 1.2, "star": 1.9}

WHITE, SNOW = "#f4f7fb", "#eef4ff"
BROWN, DARK, TAN = "#7a4a2a", "#3b2414", "#c8a26b"
RED, GOLD, GREEN, DGREEN = "#d62828", "#ffd23f", "#23893f", "#1f7a3a"
BLUE, BLACK, ORANGE = "#3a86ff", "#1b1b1b", "#ff8c1a"


def P(t, x, z, y, color, name, name_tr, w=1, d=1, glow=False):
    p = {"type": t, "w": w, "d": d, "x": x, "z": z, "y": round(y, 2), "color": color, "name": name, "name_tr": name_tr}
    if t in ("round-plate", "round-brick", "star"):
        p.pop("w"), p.pop("d")
    if glow:
        p["glow"] = True
    return p


def yaz(slug, model):
    model = {"slug": slug, **model}
    head = {k: v for k, v in model.items() if k not in ("bricks", "groups", "captions")}
    s = json.dumps(head, ensure_ascii=False, indent=2)[:-2]
    if "bricks" in model:
        s += ',\n  "bricks": [\n' + ",\n".join("    " + json.dumps(b, ensure_ascii=False) for b in model["bricks"]) + "\n  ]"
    if "groups" in model:
        gs = []
        for g in model["groups"]:
            gh = {k: v for k, v in g.items() if k != "bricks"}
            gj = json.dumps(gh, ensure_ascii=False)[:-1]
            gj += ', "bricks": [\n' + ",\n".join("      " + json.dumps(b, ensure_ascii=False) for b in g["bricks"]) + "\n    ]}"
            gs.append("    " + gj)
        s += ',\n  "groups": [\n' + ",\n".join(gs) + "\n  ]"
    s += ',\n  "captions": [\n' + ",\n".join("    " + json.dumps(c, ensure_ascii=False) for c in model.get("captions", [])) + "\n  ]\n}\n"
    json.loads(s)
    with open(os.path.join(DIR, slug + ".json"), "w") as f:
        f.write(s)
    n = len(model["bricks"]) if "bricks" in model else [len(g["bricks"]) for g in model["groups"]]
    print(f"{slug}: {n} parça")


def C(text, tr, **k):
    return {**k, "text": text, "tr": tr}


# ---------------------------------------------------------------- Geyik (30)
def geyik():
    b = []
    legs = [(-2, -1), (-2, 0), (1, -1), (1, 0)]
    for x, z in legs:
        b.append(P("plate", x, z, 0, DARK, "Hoof 1×1", "Toynak 1×1"))
    for x, z in legs:
        b.append(P("brick", x, z, 0.4, BROWN, "Leg 1×1", "Bacak 1×1"))
    for x, z in legs:
        b.append(P("brick", x, z, 1.6, BROWN, "Leg 1×1", "Bacak 1×1"))
    b.append(P("brick", -2, -1, 2.8, BROWN, "Body 4×2", "Gövde 4×2", w=4, d=2))
    b.append(P("brick", -2, -1, 4.0, BROWN, "Body 4×2", "Gövde 4×2", w=4, d=2))
    b.append(P("plate", 1, -1, 5.2, RED, "Collar 1×2", "Tasma 1×2", d=2))
    b.append(P("round-plate", -2, -0.5, 5.2, WHITE, "Tail", "Kuyruk"))
    b.append(P("round-plate", 0, -0.5, 5.2, GOLD, "Bell", "Çan", glow=True))
    b.append(P("brick", 1, -1, 5.6, BROWN, "Neck 1×2", "Boyun 1×2", d=2))
    b.append(P("brick", 1, -1, 6.8, BROWN, "Neck 1×2", "Boyun 1×2", d=2))
    b.append(P("brick", 1, -1, 8.0, BROWN, "Head 2×2", "Kafa 2×2", w=2, d=2))
    b.append(P("plate", 1, -1, 9.2, BROWN, "Head top 2×2", "Kafa üstü 2×2", w=2, d=2))
    b.append(P("brick", 3, -1, 8.0, "#b98a5a", "Snout 1×2", "Burun kemiği 1×2", d=2))
    b.append(P("round-plate", 2, -1, 9.6, BLACK, "Eye", "Göz"))
    b.append(P("round-plate", 2, 0, 9.6, BLACK, "Eye", "Göz"))
    b.append(P("brick", 1, -1, 9.6, TAN, "Antler 1×1", "Boynuz 1×1"))
    b.append(P("brick", 1, 0, 9.6, TAN, "Antler 1×1", "Boynuz 1×1"))
    b.append(P("plate", 1, -2, 10.8, TAN, "Antler bar 1×4", "Boynuz kolu 1×4", d=4))
    b.append(P("brick", 1, -2, 11.2, TAN, "Antler tip 1×1", "Boynuz ucu 1×1"))
    b.append(P("brick", 1, 1, 11.2, TAN, "Antler tip 1×1", "Boynuz ucu 1×1"))
    b.append(P("round-plate", 3, -0.5, 9.2, RED, "Red nose", "Kırmızı burun", glow=True))
    assert len(b) == 30, len(b)
    yaz("geyik-30", {
        "title": "ONLY 30 BRICKS", "title_tr": "SADECE 30 PARÇA",
        "doneText": "DONE!", "doneText_tr": "BİTTİ!",
        "baseplate": {"w": 10, "d": 8, "color": SNOW},
        "camera": {"radius": 54, "height": 20, "lookY": 6.5, "fov": 30},
        "description": {
            "tr": "Bu 30 parçalık model; koyu toynakları, kahverengi gövdesi, kırmızı tasması ve iki dallı boynuzlarıyla karlı bir zeminde duran sevimli bir ren geyiğini anlatıyor. Son parça olan kırmızı burun takıldığında burnu parlıyor ve geyik Noel gecesine hazır hale geliyor.",
            "en": "This 30-piece model shows a cute reindeer standing on a snowy base, with dark hooves, a brown body, a red collar and branching antlers. When the red nose, the very last piece, is added, it starts to glow and the reindeer is ready for Christmas Eve.",
        },
        "bricks": b,
        "captions": [
            C("One reindeer. Thirty bricks.", "Bir ren geyiği. Otuz parça.", at=0.15),
            C("Four legs…", "Dört bacak…", brick=1),
            C("…a body, so far so good.", "…bir gövde, şimdilik her şey yolunda.", brick=13),
            C("The antlers take the most bricks.", "En çok parçayı boynuzlar alıyor.", brick=25),
            C("And the last brick… had to be the nose.", "Ve son parça… tabii ki burun.", brick=30, dur=2.0),
            C("Ready for Christmas Eve.", "Noel gecesine hazır.", finale=2.2),
        ],
    })


# ---------------------------------------------------------------- Kızak (47 / 50)
def kizak():
    b = []
    for z in (-2, 1):
        b.append(P("plate", -4, z, 0, GOLD, "Runner 8×1", "Kızak ayağı 8×1", w=8))
    for z in (-2, 1):
        b.append(P("brick", 3, z, 0.4, GOLD, "Runner curl 1×1", "Ayak kıvrımı 1×1"))
    for z in (-2, 1):
        b.append(P("round-plate", 3, z, 1.6, GOLD, "Curl cap", "Kıvrım başlığı"))
    for x, z in ((-3, -2), (-3, 1), (1, -2), (1, 1)):
        b.append(P("brick", x, z, 0.4, "#8b1e2d", "Support 1×1", "Destek 1×1"))
    b.append(P("plate", -4, -2, 1.6, RED, "Floor 6×4", "Taban 6×4", w=6, d=4))
    for z in (-2, 1):
        b.append(P("brick", -4, z, 2.0, RED, "Side 5×1", "Yan duvar 5×1", w=5))
    b.append(P("brick", 1, -2, 2.0, RED, "Front 1×4", "Ön panel 1×4", d=4))
    for z in (-2, 1):
        b.append(P("brick", -4, z, 3.2, RED, "Side 5×1", "Yan duvar 5×1", w=5))
    b.append(P("brick", 1, -2, 3.2, RED, "Front 1×4", "Ön panel 1×4", d=4))
    b.append(P("plate", 1, -2, 4.4, GOLD, "Front trim 1×4", "Ön süs 1×4", d=4))
    for z in (-2, 1):
        b.append(P("plate", -4, z, 4.4, GOLD, "Side trim 5×1", "Yan süs 5×1", w=5))
    for y in (2.0, 3.2, 4.4):
        b.append(P("brick", -4, -1, y, RED, "Backrest 1×2", "Arkalık 1×2", d=2))
    b.append(P("plate", -3, -1, 2.0, "#8b1e2d", "Seat 2×2", "Koltuk 2×2", w=2, d=2))
    b.append(P("brick", -3, -1, 2.4, "#8b1e2d", "Seat 2×2", "Koltuk 2×2", w=2, d=2))
    b.append(P("brick", -1, -1, 2.0, TAN, "Sack 2×2", "Çuval 2×2", w=2, d=2))
    b.append(P("brick", -1, -1, 3.2, TAN, "Sack 2×2", "Çuval 2×2", w=2, d=2))
    for (x, z), col, n, ntr in (((-1, -1), RED, "Red gift", "Kırmızı hediye"), ((0, -1), BLUE, "Blue gift", "Mavi hediye"),
                                ((-1, 0), GREEN, "Green gift", "Yeşil hediye"), ((0, 0), "#ff8fab", "Pink gift", "Pembe hediye")):
        b.append(P("brick", x, z, 4.4, col, n + " 1×1", ntr + " 1×1"))
    for x, z in ((-1, -1), (0, -1), (-1, 0), (0, 0)):
        b.append(P("round-plate", x, z, 5.6, GOLD, "Bow", "Fiyonk"))
    for z in (-2, 1):
        b.append(P("round-brick", 1, z, 4.8, GOLD, "Lantern", "Fener", glow=True))
    for z in (-1, 0):
        b.append(P("round-plate", -4, z, 5.6, GOLD, "Backrest cap", "Arkalık başlığı"))
    for x in (-3, -1):
        for z in (-2, 1):
            b.append(P("round-plate", x, z, 4.8, GOLD, "Bell", "Çan", glow=True))
    b.append(P("plate", -3, -1, 3.6, RED, "Cushion 2×2", "Minder 2×2", w=2, d=2))
    b.append(P("brick", 5, 2, 0, GREEN, "Gift box 2×2", "Hediye kutusu 2×2", w=2, d=2))
    b.append(P("plate", 5, 2, 1.2, RED, "Ribbon 2×2", "Kurdele 2×2", w=2, d=2))
    b.append(P("round-plate", 5.5, 2.5, 1.6, GOLD, "Golden bow", "Altın fiyonk", glow=True))
    assert len(b) == 47, len(b)
    yaz("kizak-47", {
        "title": "UNDER 50 BRICKS?", "title_tr": "50 PARÇANIN ALTINDA?",
        "doneText": "MADE IT!", "doneText_tr": "BAŞARDIK!",
        "counterMax": 50, "counterColors": True,
        "baseplate": {"w": 14, "d": 10, "color": SNOW},
        "camera": {"radius": 52, "height": 22, "lookY": 0.5, "fov": 30},
        "description": {
            "tr": "Bu 47 parçalık model; altın kızak ayakları, kırmızı gövdesi, minderli koltuğu ve hediyelerle dolu çuvalıyla Noel Baba'nın kızağını anlatıyor. Son parça olan altın fiyonk yerine oturduğunda fenerler ve çanlar parlıyor ve kızak 50 parçanın altında, üç parça eksikle tamamlanıyor.",
            "en": "This 47-piece model shows Santa's sleigh with golden runners, a red body, a cushioned seat and a sack full of gifts. When the golden bow, the very last piece, clicks into place, the lanterns and bells light up and the sleigh is finished under 50 pieces, with three to spare.",
        },
        "bricks": b,
        "captions": [
            C("Santa's sleigh. Under fifty bricks. Can it be done?", "Noel Baba'nın kızağı. Elli parçanın altında. Olur mu?", at=0.15, dur=3.0),
            C("Runners first…", "Önce kızak ayakları…", brick=1),
            C("…then the body.", "…sonra gövde.", brick=11),
            C("A seat for Santa.", "Noel Baba için bir koltuk.", brick=24),
            C("A sack full of gifts. Getting close…", "Hediyelerle dolu bir çuval. Yaklaşıyoruz…", brick=26, dur=4),
            C("Forty-seven. Three bricks to spare.", "Kırk yedi. Üç parça arttı bile.", finale=2.1, dur=2.9),
        ],
    })


# ---------------------------------------------------------------- Hediye kutusu (15)
def hediye():
    b = [P("plate", -2, -2, 0, RED, "Base 4×4", "Taban 4×4", w=4, d=4)]
    for y in (0.4, 1.6):
        b.append(P("brick", -2, -2, y, RED, "Wall 1×4", "Duvar 1×4", d=4))
        b.append(P("brick", 1, -2, y, RED, "Wall 1×4", "Duvar 1×4", d=4))
        b.append(P("brick", -1, -2, y, RED, "Wall 2×1", "Duvar 2×1", w=2))
        b.append(P("brick", -1, 1, y, RED, "Wall 2×1", "Duvar 2×1", w=2))
    b.append(P("plate", -2, -2, 2.8, GREEN, "Lid 4×4", "Kapak 4×4", w=4, d=4))
    b.append(P("plate", -0.5, -2, 3.2, GOLD, "Ribbon 1×4", "Kurdele 1×4", d=4))
    b.append(P("plate", -2, -0.5, 3.6, GOLD, "Ribbon 4×1", "Kurdele 4×1", w=4))
    b.append(P("round-plate", -1.5, -0.5, 4.0, GOLD, "Bow loop", "Fiyonk halkası"))
    b.append(P("round-plate", 0.5, -0.5, 4.0, GOLD, "Bow loop", "Fiyonk halkası"))
    b.append(P("round-brick", -0.5, -0.5, 4.0, GOLD, "Bow knot", "Fiyonk düğümü", glow=True))
    assert len(b) == 15, len(b)
    yaz("hediye-15", {
        "title": "ONLY 15 BRICKS", "title_tr": "SADECE 15 PARÇA",
        "doneText": "DONE!", "doneText_tr": "BİTTİ!",
        "baseplate": {"w": 8, "d": 8, "color": SNOW},
        "camera": {"radius": 40, "height": 16, "lookY": 2.6, "fov": 30},
        "description": {
            "tr": "Bu 15 parçalık model; kırmızı duvarları, yeşil kapağı ve çapraz altın kurdelesiyle karlı bir zeminde duran küçük bir Noel hediye kutusunu anlatıyor. Son parça olan fiyonk düğümü takıldığında fiyonk parlıyor ve hediye açılmayı bekliyor.",
            "en": "This 15-piece model shows a small Christmas gift box on a snowy base, with red walls, a green lid and a crossed golden ribbon. When the bow knot, the very last piece, is added, the bow starts to shine and the gift is ready to be opened.",
        },
        "bricks": b,
        "captions": [
            C("A gift box. Fifteen bricks.", "Bir hediye kutusu. On beş parça.", at=0.15),
            C("A base, four walls…", "Bir taban, dört duvar…", brick=1),
            C("…a lid…", "…bir kapak…", brick=10),
            C("…a ribbon, and a bow on top.", "…bir kurdele ve üstüne fiyonk.", brick=11),
            C("Happy holidays!", "Mutlu yıllar!", finale=2.2),
        ],
    })



# ---------------------------------------------------------------- Tahmin sahnesi (44)
def tahmin():
    b = []
    # kardan adam
    b.append(P("brick", -1, -1, 0, WHITE, "Snowman body 2×2", "Kardan adam gövdesi 2×2", w=2, d=2))
    b.append(P("brick", -1, -1, 1.2, WHITE, "Snowman body 2×2", "Kardan adam gövdesi 2×2", w=2, d=2))
    b.append(P("plate", -1, -1, 2.4, RED, "Scarf 2×2", "Atkı 2×2", w=2, d=2))
    b.append(P("brick", -1, -1, 2.8, WHITE, "Snowman head 2×2", "Kardan adam kafası 2×2", w=2, d=2))
    b.append(P("plate", -0.5, 1, 3.2, ORANGE, "Carrot nose", "Havuç burun"))
    b.append(P("plate", -1, -1, 4.0, BLACK, "Hat brim 2×2", "Şapka siperi 2×2", w=2, d=2))
    b.append(P("round-brick", -0.5, -0.5, 4.4, BLACK, "Top hat", "Silindir şapka"))
    # lamba direği
    for y in (0, 1.2, 2.4):
        b.append(P("round-brick", 4, -3, y, BLACK, "Lamp post", "Lamba direği"))
    b.append(P("round-plate", 4, -3, 3.6, GOLD, "Lamp", "Lamba", glow=True))
    b.append(P("round-plate", 4, -3, 4.0, BLACK, "Lamp cap", "Lamba başlığı"))
    # çit
    for x in (-5, -2, 1, 4):
        b.append(P("brick", x, -5, 0, BROWN, "Fence post 1×1", "Çit direği 1×1"))
    for x in (-5, -2, 1):
        b.append(P("plate", x, -5, 1.2, BROWN, "Fence rail 3×1", "Çit kirişi 3×1", w=3))
    for x in (-5, -2, 1, 4):
        b.append(P("round-plate", x, -5, 1.6 if x != 4 else 1.2, WHITE, "Snow cap", "Kar başlığı"))
    # ağaç
    b.append(P("brick", -5, 2, 0, BROWN, "Tree trunk 1×1", "Ağaç gövdesi 1×1"))
    b.append(P("plate", -6, 1, 1.2, DGREEN, "Branches 3×3", "Dallar 3×3", w=3, d=3))
    b.append(P("plate", -6, 1, 1.6, GREEN, "Branches 3×3", "Dallar 3×3", w=3, d=3))
    b.append(P("brick", -5, 2, 2.0, GREEN, "Treetop 1×1", "Ağaç tepesi 1×1"))
    b.append(P("round-plate", -5, 2, 3.2, WHITE, "Snow on top", "Tepedeki kar"))
    # kartopları
    b.append(P("round-plate", 2, 2, 0, WHITE, "Snowball", "Kartopu"))
    b.append(P("round-plate", 3, 2, 0, WHITE, "Snowball", "Kartopu"))
    b.append(P("round-plate", 2.5, 2, 0.4, WHITE, "Snowball", "Kartopu"))
    # bank
    b.append(P("brick", 2, -2, 0, DARK, "Bench leg 1×1", "Bank ayağı 1×1"))
    b.append(P("brick", 4, -2, 0, DARK, "Bench leg 1×1", "Bank ayağı 1×1"))
    b.append(P("plate", 2, -2, 1.2, BROWN, "Bench seat 3×1", "Bank oturağı 3×1", w=3))
    # hediyeler
    for (x, z), col in (((-4, 0), RED), ((-3, 1), BLUE), ((-4, 3), "#ff8fab")):
        b.append(P("brick", x, z, 0, col, "Gift 1×1", "Hediye 1×1"))
    for x, z in ((-4, 0), (-3, 1), (-4, 3)):
        b.append(P("round-plate", x, z, 1.2, GOLD, "Bow", "Fiyonk"))
    # yol
    for z in (2, 3):
        b.append(P("plate", -1, z, 0, "#9aa5b1", "Path stone 2×1", "Yol taşı 2×1", w=2))
    for z in (4,):
        b.append(P("plate", -1, z, 0, "#9aa5b1", "Path stone 2×1", "Yol taşı 2×1", w=2))
    b.append(P("plate", 0, 1, 0, "#9aa5b1", "Path stone 1×1", "Yol taşı 1×1"))
    assert len(b) == 44, len(b)
    yaz("tahmin-44", {
        "mode": "guess",
        "title": "GUESS THE BRICKS", "title_tr": "PARÇALARI TAHMİN ET",
        "guess": {"show": 15, "count": 4.5},
        "baseplate": {"w": 14, "d": 12, "color": SNOW},
        "camera": {"radius": 48, "height": 20, "lookY": -1.5, "fov": 30},
        "description": {
            "tr": "Bu 44 parçalık model; kırmızı atkılı kardan adamı, yanan sokak lambası, karlı çiti, küçük ağacı, kartopları ve hediyeleriyle sakin bir kış bahçesini anlatıyor. Videonun sonunda her parça tek tek sayılıyor ve tahminini yorumlara yazanlar doğru cevabı görüyor.",
            "en": "This 44-piece model shows a quiet winter garden with a snowman in a red scarf, a glowing street lamp, a snowy fence, a small tree, snowballs and gifts. At the end of the video every piece is counted one by one, so everyone who commented a guess can see the right answer.",
        },
        "bricks": b,
        "captions": [
            C("How many bricks do you think this took?", "Sence bu kaç parça?", at=0.15, dur=4.3),
            C("Comment your guess before the reveal!", "Cevap gelmeden tahminini yorumlara yaz!", at=4.6, dur=5),
            C("Look at the details… the fence, the lamp, the tiny snowballs.", "Detaylara bak… çit, lamba, minik kartopları.", at=9.8, dur=5),
            C("Okay. Let's count.", "Tamam. Sayalım.", at=15, dur=4.4),
            C("Were you close?", "Yaklaşabildin mi?", finale=1.0, dur=4),
        ],
    })


# ---------------------------------------------------------------- Prosedürel yardımcılar
def katmanlar(toplar, y0=0.0, adim=1.2):
    """Topları (merkez y, yarıçap) 1×1 tuğla katmanlarına böler: [(y, [(i, j), ...]), ...]"""
    tepe = max(c + r for c, r in toplar)
    out, L = [], 0
    while y0 + L * adim < tepe:
        yc = y0 + L * adim + adim / 2
        cells = set()
        for c, R in toplar:
            r2 = R * R - (yc - c) ** 2
            if r2 <= 0:
                continue
            m = int(R) + 1
            for i in range(-m, m):
                for j in range(-m, m):
                    if (i + 0.5) ** 2 + (j + 0.5) ** 2 <= r2:
                        cells.add((i, j))
        if cells:
            out.append((y0 + L * adim, sorted(cells, key=lambda c: (c[1], c[0]))))
        L += 1
    return out


def kardan_adam_buyuk(hedef, R1, R2, R3, ox=0):
    """1×1 tuğlalardan küre katmanlı kardan adam; hedef parça sayısına iç parçaları çıkararak ya da kar ekleyerek ulaşır."""
    c1 = R1; c2 = c1 + R1 + R2 - 0.6; c3 = c2 + R2 + R3 - 0.5
    lay = katmanlar([(c1, R1), (c2, R2), (c3, R3)])
    # yüzey / iç ayrımı
    full = {(round(y, 2), i, j) for y, cs in lay for i, j in cs}
    def ic(y, i, j):
        return all((y, i + a, j + b_) in full for a, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1))) and \
               (round(y + 1.2, 2), i, j) in full and (round(y - 1.2, 2), i, j) in full
    neck = None
    for y, cs in lay:  # boyun: orta ve baş topu arasındaki en dar katman
        if c2 < y + 0.6 < c3 and (neck is None or len(cs) < neck[1]):
            neck = (y, len(cs))
    b = []
    for y, cs in lay:
        zmax = {}
        for i, j in cs:
            zmax[i] = max(zmax.get(i, -99), j)
        for i, j in cs:
            col, n, ntr = WHITE, "Snow brick 1×1", "Kar tuğlası 1×1"
            front = j == zmax[i] and i in (-1, 0)
            if neck and abs(y - neck[0]) < 0.01:
                col, n, ntr = RED, "Scarf brick 1×1", "Atkı tuğlası 1×1"
            elif front and c1 + 0.3 < y + 0.6 < c2 + R2 * 0.6 and i == -1 and int(y / 1.2) % 2 == 0:
                col, n, ntr = BLACK, "Coal button 1×1", "Kömür düğme 1×1"
            elif front and abs(y + 0.6 - (c3 + 0.4)) < 0.6:
                col, n, ntr = BLACK, "Coal eye 1×1", "Kömür göz 1×1"
            b.append(P("brick", i + ox, j, y, col, n, ntr))
    # burun ve kollar
    hy = max(y for y, _ in lay if y < c3) if False else min((y for y, _ in lay), key=lambda y: abs(y + 0.6 - c3))
    front_j = max(j for y, cs in lay if abs(y - hy) < 0.01 for i, j in cs if i in (-1, 0))
    b.append(P("brick", -0.5 + ox, front_j + 1, hy, ORANGE, "Carrot nose 1×1", "Havuç burun 1×1"))
    b.append(P("plate", -0.5 + ox, front_j + 2, hy + 0.4, ORANGE, "Carrot tip 1×1", "Havuç ucu 1×1"))
    ay = min((y for y, _ in lay), key=lambda y: abs(y + 0.6 - c2))
    side = max(i for y, cs in lay if abs(y - ay) < 0.01 for i, j in cs)
    for k in range(int(R2) + 1):
        b.append(P("brick", side + 1 + k + ox, 0, ay + 0.0 + (k > 0) * 1.2 * (k // 2), BROWN, "Arm 1×1", "Kol 1×1"))
        b.append(P("brick", -side - 2 - k + ox, 0, ay + (k > 0) * 1.2 * (k // 2), BROWN, "Arm 1×1", "Kol 1×1"))
    # şapka
    top = max(y for y, _ in lay) + 1.2
    hr = max(1.5, R3 * 0.9)
    m = int(hr) + 1
    brim = [(i, j) for i in range(-m, m) for j in range(-m, m) if (i + .5) ** 2 + (j + .5) ** 2 <= hr * hr]
    for i, j in brim:
        b.append(P("plate", i + ox, j, top, BLACK, "Hat brim 1×1", "Şapka siperi 1×1"))
    crown = [(i, j) for i in range(-m, m) for j in range(-m, m) if (i + .5) ** 2 + (j + .5) ** 2 <= (hr * 0.65) ** 2]
    for L in range(2):
        for i, j in crown:
            col = RED if L == 0 else BLACK
            b.append(P("brick", i + ox, j, top + 0.4 + 1.2 * L, col, "Hat band 1×1" if L == 0 else "Hat 1×1",
                       "Şapka bandı 1×1" if L == 0 else "Şapka 1×1"))
    # hedefe ayarla: önce görünmeyen iç tuğlaları çıkar, sonra zemine kar topu ekle
    inner = [k for k, p in enumerate(b) if p["name"] == "Snow brick 1×1" and ic(p["y"], p["x"] - ox, p["z"])]
    while len(b) > hedef and inner:
        b.pop(inner.pop())
    ring, r = [], R1 + 1.5
    for a in range(400):
        ang = a * 2.39996
        rr = r + (a % 5) * 0.9
        cell = (round(math.cos(ang) * rr - 0.5), round(math.sin(ang) * rr - 0.5))
        if cell not in ring:
            ring.append(cell)
    k = 0
    while len(b) < hedef:
        i, j = ring[k]; k += 1
        b.insert(0, P("round-plate", i + ox, j, 0, WHITE, "Snowball", "Kartopu"))
    assert len(b) == hedef, (len(b), hedef)
    b.sort(key=lambda p: (round(p["y"], 2), p["z"], p["x"]))
    return b


def kardan_adam_5(ox=0):
    return [
        P("brick", -1 + ox, -1, 0, WHITE, "Snowman body 2×2", "Kardan adam gövdesi 2×2", w=2, d=2),
        P("brick", -1 + ox, -1, 1.2, WHITE, "Snowman body 2×2", "Kardan adam gövdesi 2×2", w=2, d=2),
        P("round-brick", -0.5 + ox, -0.5, 2.4, WHITE, "Snowman head", "Kardan adam kafası"),
        P("plate", -0.5 + ox, 0.5, 2.8, ORANGE, "Carrot nose 1×1", "Havuç burun 1×1"),
        P("round-plate", -0.5 + ox, -0.5, 3.6, BLACK, "Hat", "Şapka"),
    ]


def kardan_adamlar():
    g5, g50, g500 = kardan_adam_5(), kardan_adam_buyuk(50, 1.7, 1.25, 0.95), kardan_adam_buyuk(500, 4.2, 3.1, 2.3)
    yaz("kardan-adam-5-50-500", {
        "mode": "compare",
        "title": "5 vs 50 vs 500", "title_tr": "5'e karşı 50'ye karşı 500",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.4,
        "baseplate": {"w": 30, "d": 14, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 9, "radius": 96, "height": 24, "lookY": 7.5, "fov": 30},
        "finaleLength": 6,
        "description": {
            "tr": "Bu videoda aynı kardan adam üç farklı parça bütçesiyle yan yana kuruluyor: 5, 50 ve 500 parça. 5 parçalık olan birkaç saniyede biterken 500 parçalık olan yuvarlak hatları, atkısı, şapkası ve kollarıyla en sona kalıyor.",
            "en": "In this video the same snowman is built side by side with three brick budgets: 5, 50 and 500 pieces. The 5-piece one is done in seconds, while the 500-piece one finishes last with round curves, a scarf, a hat and arms.",
        },
        "groups": [
            {"label": "5", "label_tr": "5 parçalık", "offset": [-9, 2], "duration": 4, "bricks": g5},
            {"label": "50", "label_tr": "50 parçalık", "offset": [-3.5, 0], "duration": 16, "bricks": g50},
            {"label": "500", "label_tr": "500 parçalık", "offset": [5.5, 0], "duration": 34, "bricks": g500},
        ],
        "captions": [
            C("Same snowman. Three budgets.", "Aynı kardan adam. Üç bütçe.", at=0.15, dur=3),
            C("Five bricks… done. He's trying his best.", "Beş parça… bitti. Elinden geleni yapıyor.", groupDone=0, dur=4),
            C("Fifty bricks gives him a face, a hat, and a scarf.", "Elli parçayla yüzü, şapkası ve atkısı oluyor.", groupDone=1, dur=5),
            C("And five hundred? Curves, arms… the full snowman.", "Peki beş yüz? Yuvarlak hatlar, kollar… tam bir kardan adam.", at=27, dur=6),
            C("Which one wins? Tell me in the comments.", "Hangisi kazandı? Yorumlarda söyle.", finale=2.4, dur=3.6),
        ],
    })


def duvar(b, x0, z0, w, d, y, katman, col, pencere=(), kapi=(), pcol=GOLD):
    """Çevre duvarı: 1×2 tuğlalar (şaşırtmalı), pencere hücreleri ışıklı 1×1, kapı hücreleri koyu 1×1."""
    kenarlar = [
        ([(x, z0) for x in range(x0, x0 + w)], "x"),
        ([(x, z0 + d - 1) for x in range(x0, x0 + w)], "x"),
        ([(x0, z) for z in range(z0 + 1, z0 + d - 1)], "z"),
        ([(x0 + w - 1, z) for z in range(z0 + 1, z0 + d - 1)], "z"),
    ]
    for cells, ax in kenarlar:
        run = []
        def bosalt(run):
            k = 0
            if katman % 2 and len(run) > 1:
                b.append(P("brick", run[0][0], run[0][1], y, col, "Wall 1×1", "Duvar 1×1")); k = 1
            while k + 1 < len(run):
                c = run[k]
                b.append(P("brick", c[0], c[1], y, col, "Wall 2×1" if ax == "x" else "Wall 1×2",
                           "Duvar 2×1" if ax == "x" else "Duvar 1×2", w=2 if ax == "x" else 1, d=2 if ax == "z" else 1))
                k += 2
            if k < len(run):
                b.append(P("brick", run[k][0], run[k][1], y, col, "Wall 1×1", "Duvar 1×1"))
        for c in cells:
            if c in pencere:
                bosalt(run); run = []
                b.append(P("brick", c[0], c[1], y, pcol, "Window 1×1", "Pencere 1×1", glow=True))
            elif c in kapi:
                bosalt(run); run = []
                b.append(P("brick", c[0], c[1], y, "#5a3418", "Door 1×1", "Kapı 1×1"))
            else:
                run.append(c)
        bosalt(run)


def cati(b, x0, z0, w, d, y, parca=4):
    """Kademeli üçgen çatı (z yönünde), sıralar 1×parca tuğlalar + üstlerinde kar plakaları."""
    k = 0
    while True:
        zf, zb = z0 + k, z0 + d - 1 - k
        if zf > zb:
            break
        for z in sorted({zf, zb}):
            x = x0
            while x < x0 + w:
                L = min(parca, x0 + w - x)
                b.append(P("brick", x, z, y + 1.2 * k, "#b3261e", f"Roof {L}×1", f"Çatı {L}×1", w=L))
                x += L
        for z in sorted({zf, zb}):
            x = x0
            while x < x0 + w:
                L = min(parca, x0 + w - x)
                b.append(P("plate", x, z, y + 1.2 * k + 1.2, WHITE, f"Roof snow {L}×1", f"Çatı karı {L}×1", w=L))
                x += L
        k += 1
    return y + 1.2 * k + 0.4


def agac(b, x, z, boy=3):
    b.append(P("brick", x, z, 0, BROWN, "Tree trunk 1×1", "Ağaç gövdesi 1×1"))
    y = 1.2
    for k in range(boy):
        s = boy - k
        b.append(P("plate", x - s + 1, z - s + 1, y, DGREEN if k % 2 == 0 else GREEN, f"Branches {2*s-1}×{2*s-1}",
                   f"Dallar {2*s-1}×{2*s-1}", w=2 * s - 1, d=2 * s - 1))
        y += 0.4
        b.append(P("plate", x - s + 1, z - s + 1, y, WHITE, f"Snow {2*s-1}×{2*s-1}", f"Kar {2*s-1}×{2*s-1}", w=2 * s - 1, d=2 * s - 1)) if k == 0 else None
        y += 0.4 if k == 0 else 0
    b.append(P("round-brick", x, z, y, GREEN, "Treetop", "Ağaç tepesi"))
    b.append(P("round-plate", x, z, y + 1.2, GOLD, "Tree star", "Ağaç yıldızı", glow=True))


def lamba(b, x, z):
    for y in (0, 1.2, 2.4):
        b.append(P("round-brick", x, z, y, BLACK, "Lamp post", "Lamba direği"))
    b.append(P("round-plate", x, z, 3.6, GOLD, "Lamp", "Lamba", glow=True))
    b.append(P("round-plate", x, z, 4.0, BLACK, "Lamp cap", "Lamba başlığı"))


def ev_10(ox=0, oz=0):
    b = [
        P("plate", -2, -2, 0, "#9aa5b1", "Floor 4×4", "Zemin 4×4", w=4, d=4),
        P("brick", -2, -2, 0.4, "#e9d8a6", "Wall 1×4", "Duvar 1×4", d=4),
        P("brick", 1, -2, 0.4, "#e9d8a6", "Wall 1×4", "Duvar 1×4", d=4),
        P("brick", -1, -2, 0.4, "#e9d8a6", "Wall 2×1", "Duvar 2×1", w=2),
        P("brick", -1, 1, 0.4, "#5a3418", "Door 2×1", "Kapı 2×1", w=2),
        P("plate", -2, -2, 1.6, "#b3261e", "Roof 4×4", "Çatı 4×4", w=4, d=4),
        P("plate", -2, -1, 2.0, "#b3261e", "Roof 4×2", "Çatı 4×2", w=4, d=2),
        P("plate", -2, -1, 2.4, WHITE, "Roof snow 4×2", "Çatı karı 4×2", w=4, d=2),
        P("brick", 0, -2, 2.0, "#7d2e1f", "Chimney 1×1", "Baca 1×1"),
        P("round-plate", -0.5, 2, 0, GOLD, "Door lamp", "Kapı lambası", glow=True),
    ]
    for p in b:
        p["x"] += ox; p["z"] += oz
    return b


def ev_100(ox=0, oz=0):
    b = [P("plate", -3, -3, 0, "#9aa5b1", "Floor 6×6", "Zemin 6×6", w=6, d=6)]
    pen = {(-2, -3), (1, -3), (-2, 2), (1, 2), (-3, -1), (-3, 0), (2, -1), (2, 0)}
    for L in range(3):
        duvar(b, -3, -3, 6, 6, 0.4 + 1.2 * L, L, "#e9d8a6",
              pencere=pen if L == 1 else (), kapi={(-1, 2), (0, 2)} if L < 2 else ())
    b.append(P("plate", -3, -3, 4.0, "#7d5a3c", "Ceiling 6×6", "Tavan 6×6", w=6, d=6))
    tepe = cati(b, -4, -4, 8, 8, 4.4, parca=4)
    for y in (tepe - 0.4 - 2.4, tepe - 0.4 - 1.2):
        b.append(P("brick", 1, -2, y + 1.2, "#7d2e1f", "Chimney 1×1", "Baca 1×1"))
    agac(b, -5, 4, 2)
    lamba(b, 4, 4)
    for z in (3, 4, 5):
        b.append(P("plate", -1, z, 0, "#9aa5b1", "Path stone 2×1", "Yol taşı 2×1", w=2))
    ring = [(x, -6) for x in range(-6, 6)] + [(6, z) for z in range(-6, 6)] + [(x, 5) for x in range(1, 6)] + [(-6, z) for z in range(-5, 3)]
    k = 0
    while len(b) < 99:
        x, z = ring[k]; k += 1
        b.append(P("round-plate", x, z, 0, WHITE, "Snowball", "Kartopu"))
    b.append(P("round-plate", 1, -2, b[-1]["y"] if False else 0, GOLD, "Chimney light", "Baca ışığı", glow=True))
    b[-1]["y"] = round(max(p["y"] for p in b if p["name"] == "Chimney 1×1") + 1.2, 2)
    assert len(b) == 100, len(b)
    for p in b:
        p["x"] += ox; p["z"] += oz
    return b


def ev_1000(ox=0, oz=0):
    b = []
    W, D = 14, 10
    x0, z0 = -7, -5
    # yol ve zemin plakaları
    for x in range(x0, x0 + W, 2):
        for z in range(z0, z0 + D, 2):
            b.append(P("plate", x, z, 0, "#9aa5b1", "Floor 2×2", "Zemin 2×2", w=2, d=2))
    for z in range(5, 11):
        b.append(P("plate", -1, z, 0, "#9aa5b1", "Path stone 2×1", "Yol taşı 2×1", w=2))
    # üç kat duvar
    for kat in range(3):
        for L in range(3):
            y = 0.4 + kat * 4.0 + 1.2 * L
            pen = set()
            if L == 1:
                for x in (-5, -4, -1, 0, 3, 4):
                    pen |= {(x, z0), (x, z0 + D - 1)}
                for z in (-3, -2, 1, 2):
                    pen |= {(x0, z), (x0 + W - 1, z)}
            kapi = {(-1, z0 + D - 1), (0, z0 + D - 1)} if kat == 0 and L < 2 else set()
            if kat == 0 and L < 2:
                pen -= kapi
            duvar(b, x0, z0, W, D, y, L + kat, "#e9d8a6" if kat < 2 else "#d9c48f", pencere=pen, kapi=kapi)
        yk = 0.4 + kat * 4.0 + 3.6
        for x in range(x0, x0 + W, 2):
            for z in range(z0, z0 + D, 2):
                b.append(P("plate", x, z, yk, "#7d5a3c", "Floor 2×2", "Kat döşemesi 2×2", w=2, d=2))
    tepe = cati(b, x0 - 1, z0 - 1, W + 2, D + 2, 12.4, parca=4)
    # baca
    for k in range(4):
        for x in (3, 4):
            b.append(P("brick", x, -2, 12.4 + 1.2 * (k + 2), "#7d2e1f", "Chimney 1×1", "Baca 1×1"))
    # bahçe
    for x, z in ((-11, -7), (11, -7), (-11, 6), (11, 6), (-12, 0), (12, 0)):
        agac(b, x, z, 3)
    for x, z in ((-4, 9), (3, 9), (-9, 9), (8, 9)):
        lamba(b, x, z)
    # çit
    for x in range(-13, 14, 3):
        b.append(P("brick", x, -10, 0, BROWN, "Fence post 1×1", "Çit direği 1×1"))
        b.append(P("round-plate", x, -10, 1.6, WHITE, "Snow cap", "Kar başlığı"))
    for x in range(-13, 11, 3):
        b.append(P("plate", x, -10, 1.2, BROWN, "Fence rail 3×1", "Çit kirişi 3×1", w=3))
    # kardan adamlar
    for sx in (-6, 6):
        b.append(P("brick", sx - 1, 7, 0, WHITE, "Snowman body 2×2", "Kardan adam gövdesi 2×2", w=2, d=2))
        b.append(P("brick", sx - 1, 7, 1.2, WHITE, "Snowman body 2×2", "Kardan adam gövdesi 2×2", w=2, d=2))
        b.append(P("plate", sx - 1, 7, 2.4, RED, "Scarf 2×2", "Atkı 2×2", w=2, d=2))
        b.append(P("round-brick", sx - 0.5, 7.5, 2.8, WHITE, "Snowman head", "Kardan adam kafası"))
        b.append(P("round-plate", sx - 0.5, 7.5, 4.0, BLACK, "Hat", "Şapka"))
    # hediyeler
    for k, (x, z) in enumerate(((-10, 3), (-9, 4), (9, 3), (10, 4), (-10, -3), (10, -3))):
        b.append(P("brick", x, z, 0, (RED, BLUE, "#ff8fab", GREEN, GOLD, RED)[k], "Gift 1×1", "Hediye 1×1"))
        b.append(P("round-plate", x, z, 1.2, GOLD, "Bow", "Fiyonk"))
    # kar: kalan sayıyı zemine yayılan kar toplarıyla tamamla (yapı alanı dışında)
    dolu = set()
    for p in b:
        if p["y"] < 0.01:
            for i in range(p.get("w", 1)):
                for j in range(p.get("d", 1)):
                    dolu.add((int(math.floor(p["x"])) + i, int(math.floor(p["z"])) + j))
    for x, z in ((-11, -7), (11, -7), (-11, 6), (11, 6), (-12, 0), (12, 0)):
        for i in range(-2, 3):
            for j in range(-2, 3):
                dolu.add((x + i, z + j))
    bos = [(x, z) for z in range(-13, 13) for x in range(-15, 15)
           if (x, z) not in dolu and not (x0 - 1 <= x < x0 + W + 1 and z0 - 1 <= z < z0 + D + 1)]
    bos.sort(key=lambda c: ((c[0] * 7919 + c[1] * 104729) % 1009))
    hedef = 999
    k = 0
    while len(b) < hedef:
        x, z = bos[k]; k += 1
        b.append(P("round-plate", x, z, 0, WHITE, "Snowball", "Kartopu"))
    b.append(P("star", 3.5, -2, 12.4 + 1.2 * 6, GOLD, "Chimney star", "Baca yıldızı", glow=True))
    assert len(b) == 1000, len(b)
    for p in b:
        p["x"] += ox; p["z"] += oz
    return b


def evler():
    g10, g100, g1000 = ev_10(-14, 12), ev_100(12, 12), ev_1000(0, -6)
    ortak = {
        "description": {
            "tr": "Bu videoda aynı kış evi üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık ev sadece duvar, kapı ve çatıdan oluşurken 1.000 parçalık ev üç katı, ışıklı pencereleri, karlı çatısı, ağaçları, lambaları ve kardan adamlarıyla bütün bir kış sokağına dönüşüyor.",
            "en": "In this video the same winter house is built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece house is just walls, a door and a roof, while the 1,000-piece one turns into a whole winter street with three floors, glowing windows, a snowy roof, trees, lamps and snowmen.",
        },
    }
    yaz("ev-10-100-1000", {
        "mode": "compare",
        "title": "10 vs 100 vs 1,000", "title_tr": "10'a karşı 100'e karşı 1.000",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.0,
        "baseplate": {"w": 40, "d": 40, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 9, "radius": 132, "height": 74, "lookY": 6, "fov": 30},
        "finaleLength": 4.5,
        **ortak,
        "groups": [
            {"label": "10", "label_tr": "10 parçalık", "offset": [0, 0], "duration": 5, "bricks": g10},
            {"label": "100", "label_tr": "100 parçalık", "offset": [0, 0], "duration": 12, "bricks": g100},
            {"label": "1,000", "label_tr": "1.000 parçalık", "offset": [0, 0], "duration": 21, "bricks": g1000},
        ],
        "captions": [
            C("Ten bricks. A hundred. A thousand.", "On parça. Yüz. Bin.", at=0.15, dur=3),
            C("Ten bricks gets you… a house. Technically.", "On parçayla… bir ev. Teknik olarak.", groupDone=0, dur=4),
            C("A hundred adds windows, a roof, a chimney.", "Yüz parça pencere, çatı ve baca ekliyor.", groupDone=1, dur=5),
            C("And a thousand? A whole winter street.", "Peki bin? Koca bir kış sokağı.", at=20, dur=6),
            C("Watch the full build on my channel.", "Tam yapımı kanalımda izle.", finale=1.2, dur=3.3),
        ],
    })
    # Uzun video için ayrı yapımlar (16:9, her biri kendi bölümü) + giriş/kapanış karşılaştırması
    def ilk(g, ad):
        return next(k for k, p in enumerate(g) if p["name"].startswith(ad)) + 1
    e10, e100, e1000 = ev_10(), ev_100(), ev_1000()
    altyazi = {
        "ev-10": [
            C("Ten bricks. Walls, a roof, a door. That's it.", "On parça. Duvarlar, çatı, kapı. Hepsi bu.", brick=1, dur=5),
            C("It's a house. Barely.", "Bir ev. Zar zor.", finale=0.4, dur=3),
        ],
        "ev-100": [
            C("A hundred bricks. Now we can add windows, a proper roof, and a chimney.",
              "Yüz parça. Artık pencere, gerçek bir çatı ve baca ekleyebiliriz.", brick=1, dur=6),
            C("Glowing windows on every side.", "Her yanda ışıklı pencereler.", brick=ilk(e100, "Window"), dur=4),
            C("Notice how the roof finally gets an angle.", "Çatının sonunda nasıl eğim kazandığına bak.", brick=ilk(e100, "Roof"), dur=5),
            C("A tree, a lamp, a path… and some snow.", "Bir ağaç, bir lamba, bir yol… ve biraz kar.", brick=ilk(e100, "Tree trunk"), dur=5),
            C("A hundred bricks. Now it feels like home.", "Yüz parça. Şimdi bir ev gibi hissettiriyor.", finale=0.4, dur=4),
        ],
        "ev-1000": [
            C("And now… a thousand. This is where it gets fun.", "Ve şimdi… bin. Asıl eğlence burada başlıyor.", brick=1, dur=6),
            C("Three floors, so the walls come first.", "Üç kat var, o yüzden önce duvarlar.", brick=ilk(e1000, "Wall"), dur=5),
            C("Every window will light up at the end.", "Sonunda her pencere yanacak.", brick=ilk(e1000, "Window"), dur=5),
            C("We're halfway there. Five hundred bricks in.", "Yolun yarısındayız. Beş yüz parça oldu.", brick=500, dur=5),
            C("A snowy roof, row by row.", "Karlı çatı, sıra sıra.", brick=ilk(e1000, "Roof"), dur=5),
            C("Now the street: trees, lamps, a fence, two snowmen.", "Şimdi sokak: ağaçlar, lambalar, bir çit, iki kardan adam.", brick=ilk(e1000, "Tree trunk"), dur=6),
            C("And snow on every edge.", "Ve her köşeye kar.", brick=ilk(e1000, "Snowball"), dur=5),
            C("Last few bricks… and now — the lights.", "Son birkaç parça… ve şimdi — ışıklar.", brick=995, dur=5),
        ],
    }
    for ad, g, n, cam, camy, bp in (
            ("ev-10", e10, 10, {"radius": 46, "height": 20, "lookY": 1.5, "fov": 30}, {"radius": 27, "height": 12, "lookY": 1.2, "fov": 30}, (10, 10)),
            ("ev-100", e100, 100, {"radius": 64, "height": 30, "lookY": 3, "fov": 30}, {"radius": 38, "height": 18, "lookY": 3.2, "fov": 30}, (14, 14)),
            ("ev-1000", e1000, 1000, {"radius": 92, "height": 46, "lookY": 4, "fov": 30}, {"radius": 76, "height": 36, "lookY": 6.5, "fov": 30}, (32, 28))):
        yaz(ad, {
            "title": f"{n:,} BRICKS", "title_tr": f"{n:,} PARÇA".replace(",", "."),
            "doneText": "DONE!", "doneText_tr": "BİTTİ!",
            "baseplate": {"w": bp[0], "d": bp[1], "color": SNOW},
            "camera": cam, "cameraYatay": camy,
            **ortak,
            "bricks": g,
            "captions": altyazi[ad],
        })
    yaz("ev-karsilastirma-yatay", {
        "mode": "compare",
        "title": "10 vs 100 vs 1,000", "title_tr": "10'a karşı 100'e karşı 1.000",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 99,
        "baseplate": {"w": 40, "d": 40, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 10, "radius": 92, "height": 54, "lookY": 0, "fov": 30},
        "cameraYatay": {"mode": "sway", "swayDeg": 10, "radius": 86, "height": 50, "lookY": 3, "fov": 30},
        "finaleLength": 8,
        **ortak,
        "groups": [
            {"label": "10", "label_tr": "10 parçalık", "offset": [0, 0], "duration": 5, "bricks": g10},
            {"label": "100", "label_tr": "100 parçalık", "offset": [0, 0], "duration": 12, "bricks": g100},
            {"label": "1,000", "label_tr": "1.000 parçalık", "offset": [0, 0], "duration": 21, "bricks": g1000},
        ],
        "captions": [
            C("Three winter houses. Ten bricks, a hundred, and a thousand.", "Üç kış evi. On parça, yüz ve bin.", at=0.15, dur=3),
            C("Same idea, very different results.", "Aynı fikir, bambaşka sonuçlar.", at=3.4, dur=4),
            C("Let's build all three, starting small.", "Üçünü de kuralım, küçükten başlayarak.", at=8, dur=5),
            C("And stay until the end — the big one lights up.", "Sona kadar kal — büyük olanın ışıkları yanacak.", at=14, dur=6),
            C("Ten, a hundred, a thousand. Which one would you live in?", "On, yüz, bin. Sen hangisinde yaşardın?", finale=0.6, dur=3.6),
            C("Tell me what I should build next!", "Sırada ne yapayım, yorumlarda söyle!", finale=4.3, dur=3.7),
        ],
    })


MODELLER = {"geyik-30": geyik, "kizak-47": kizak, "hediye-15": hediye, "tahmin-44": tahmin,
            "kardan-adam-5-50-500": kardan_adamlar, "ev-10-100-1000": evler}

if __name__ == "__main__":
    secim = sys.argv[1:] or list(MODELLER)
    for s in secim:
        MODELLER[s]()
