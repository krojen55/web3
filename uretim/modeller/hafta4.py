"""BRIXFORGE — 4. hafta ve son 2 gün (11–19 Ocak 2027): araçlar, uzay, kale, dinozor + dağ kulübesi.

Kullanım:  python3 modeller/hafta4.py            (hepsi)
           python3 modeller/hafta4.py robot-25
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from olustur import P, yaz, C, agac, lamba, WHITE, SNOW, BROWN, DARK, TAN, RED, GOLD, GREEN, DGREEN, BLUE, BLACK, ORANGE
from hafta1 import (parca, ascii_voksel, ayarla, birlestir, kaydir, kutu, kamera, taban, tekli, sekil_voksel, uydur,
                    SKIN, PINK, GREY, DGREY, ICE, WOOD, DWOOD, CANDY)
from hafta2 import ilk, sirala, kulube_govde, PURPLE, TEAL, SILVER, NAVY, CREAM
from hafta3 import yan_yana, kucuk_karsilastirma, buyuk_karsilastirma, tahmin, ICE2, ICED, FROST

LIME, SEA, SAND, ROCK, STEEL = "#8ac926", "#1d70a2", "#e9d8a6", "#6c757d", "#adb5bd"


def bitir(b, son):
    sirala(b)
    b.append(son)
    return b


# ---------------------------------------------------------------- 1) Yarış arabası (30)
def yaris_arabasi():
    pal = {"W": parca(BLACK, "Wheel", "Tekerlek"), "C": parca(DGREY, "Chassis", "Şasi"), "B": parca(RED, "Car body", "Araba gövdesi"),
           "S": parca(WHITE, "Racing stripe", "Yarış şeridi"), "G": parca(ICE2, "Windshield", "Ön cam"), "K": parca(BLACK, "Cockpit", "Kokpit"),
           "R": parca(RED, "Rear wing", "Arka kanat"), "L": parca(GOLD, "Headlight", "Far", glow=True, tek=True)}
    v = ascii_voksel([
        ("b", ["WW....WW", "........", "........", "WW....WW"], "x"),
        ("p", ["CCCCCCCC", "CCCCCCCC", "CCCCCCCC", "CCCCCCCC"], "x"),
        ("b", ["BBBBBBBL", "SSSSSSSB", "SSSSSSSB", "BBBBBBBL"], "x"),
        ("b", ["R.BKGB..", "R.BKGB..", "R.BKGB..", "R.BKGB.."], "x"),
        ("p", ["RR......", "RR......", "RR......", "RR......"], "x"),
    ], pal)
    son = P("round-plate", 3, 1, 3.6, GOLD, "Number badge", "Numara rozeti", glow=True)
    son["x"] = -1; son["z"] = 0; son["y"] = 2.8
    b = birlestir(v, 30, [], son)
    tekli("yaris-arabasi-30", 30, "SADECE 30 PARÇA", b, (
        "Bu 30 parçalık model; siyah tekerlekleri, koyu şasisi, beyaz yarış şeritli kırmızı gövdesi, kokpiti, ön camı ve arka kanadıyla bir yarış arabasını anlatıyor. Son parça olan numara rozeti takıldığında farlar yanıyor ve araba piste çıkmaya hazır hale geliyor.",
        "This 30-piece model shows a race car with black wheels, a dark chassis, a red body with white racing stripes, a cockpit, a windshield and a rear wing. When the number badge, the very last piece, is added, the headlights turn on and the car is ready for the track."),
        [C("A race car. Thirty bricks.", "Bir yarış arabası. Otuz parça.", at=0.15),
         C("Wheels first…", "Önce tekerlekler…", brick=1),
         C("…racing stripes…", "…yarış şeritleri…", brick=ilk(b, "Racing stripe"), dur=3),
         C("…and a big rear wing.", "…ve kocaman bir arka kanat.", brick=ilk(b, "Rear wing"), dur=4),
         C("Ready, set… GO!", "Hazır, işaret… BAŞLA!", finale=2.2)])


# ---------------------------------------------------------------- 2) Robot (25)
def robot():
    b = [
        P("brick", -2, 0, 0, DGREY, "Foot 2×2", "Ayak 2×2", w=2, d=2), P("brick", 1, 0, 0, DGREY, "Foot 2×2", "Ayak 2×2", w=2, d=2),
        P("brick", -2, 0, 1.2, STEEL, "Leg 1×1", "Bacak 1×1"), P("brick", 2, 0, 1.2, STEEL, "Leg 1×1", "Bacak 1×1"),
        P("plate", -2, 0, 2.4, DGREY, "Hip 5×2", "Kalça 5×2", w=5, d=2),
        P("brick", -2, 0, 2.8, BLUE, "Body 5×2", "Gövde 5×2", w=5, d=2),
        P("brick", -2, 0, 4.0, BLUE, "Chest 5×2", "Göğüs 5×2", w=5, d=2),
        P("round-plate", -1, 2, 4.0, GOLD, "Button", "Düğme", glow=True), P("round-plate", 1, 2, 4.0, CANDY, "Button", "Düğme", glow=True),
        P("brick", -3, 0, 4.0, STEEL, "Arm 1×1", "Kol 1×1"), P("brick", 3, 0, 4.0, STEEL, "Arm 1×1", "Kol 1×1"),
        P("brick", -3, 0, 2.8, STEEL, "Arm 1×1", "Kol 1×1"), P("brick", 3, 0, 2.8, STEEL, "Arm 1×1", "Kol 1×1"),
        P("round-plate", -3, 0, 2.4, DGREY, "Claw", "Kıskaç"), P("round-plate", 3, 0, 2.4, DGREY, "Claw", "Kıskaç"),
        P("plate", -2, 0, 5.2, DGREY, "Neck 5×2", "Boyun 5×2", w=5, d=2),
        P("brick", -1, 0, 5.6, STEEL, "Head 3×2", "Kafa 3×2", w=3, d=2),
        P("brick", -1, 0, 6.8, STEEL, "Head 3×2", "Kafa 3×2", w=3, d=2),
        P("round-plate", -1, 2, 6.8, TEAL, "Eye", "Göz", glow=True), P("round-plate", 1, 2, 6.8, TEAL, "Eye", "Göz", glow=True),
        P("plate", -1, 2, 5.6, DARK, "Mouth 3×1", "Ağız 3×1", w=3),
        P("plate", -1, 0, 8.0, DGREY, "Head top 3×2", "Kafa üstü 3×2", w=3, d=2),
        P("round-brick", 0, 1, 8.4, STEEL, "Antenna", "Anten"),
        P("brick", -2, 0, 1.2, STEEL, "Leg 1×1", "Bacak 1×1"),
    ]
    b.pop()
    b.append(P("brick", -1, 1, 1.2, DGREY, "Battery 3×1", "Pil 3×1", w=3))
    b = bitir(b, P("round-plate", 0, 1, 9.6, CANDY, "Antenna light", "Anten ışığı", glow=True))
    assert len(b) == 25, len(b)
    tekli("robot-25", 25, "SADECE 25 PARÇA", b, (
        "Bu 25 parçalık model; koyu gri ayakları, mavi gövdesi, ışıklı düğmeleri, kıskaçlı kolları, turkuaz gözleri ve tepesindeki anteniyle sevimli bir robotu anlatıyor. Son parça olan anten ışığı takıldığında gözleri ve düğmeleri parlıyor ve robot çalışmaya başlıyor.",
        "This 25-piece model shows a cute robot with dark grey feet, a blue body, glowing buttons, arms with claws, teal eyes and an antenna on top. When the antenna light, the very last piece, is added, its eyes and buttons light up and the robot powers on."),
        [C("A robot. Twenty-five bricks.", "Bir robot. Yirmi beş parça.", at=0.15),
         C("Big feet for balance…", "Denge için büyük ayaklar…", brick=1),
         C("…a blue body with buttons…", "…düğmeli mavi bir gövde…", brick=ilk(b, "Body"), dur=4),
         C("…and a face.", "…ve bir yüz.", brick=ilk(b, "Eye"), dur=3),
         C("Beep boop. Hello!", "Bip bup. Merhaba!", finale=2.2)])


# ---------------------------------------------------------------- 3) Astronot (20)
def astronot():
    b = [
        P("brick", -1, 0, 0, WHITE, "Boot 1×1", "Bot 1×1"), P("brick", 1, 0, 0, WHITE, "Boot 1×1", "Bot 1×1"),
        P("brick", -1, 0, 1.2, WHITE, "Leg 1×1", "Bacak 1×1"), P("brick", 1, 0, 1.2, WHITE, "Leg 1×1", "Bacak 1×1"),
        P("plate", -1, 0, 2.4, DGREY, "Belt 3×1", "Kemer 3×1", w=3),
        P("brick", -1, 0, 2.8, WHITE, "Suit 3×1", "Uzay giysisi 3×1", w=3),
        P("brick", -1, -1, 2.8, STEEL, "Oxygen pack 3×1", "Oksijen tüpü 3×1", w=3),
        P("brick", -1, 0, 4.0, WHITE, "Suit 3×1", "Uzay giysisi 3×1", w=3),
        P("brick", -1, -1, 4.0, STEEL, "Oxygen pack 3×1", "Oksijen tüpü 3×1", w=3),
        P("round-plate", 0, 1, 4.0, CANDY, "Control panel", "Kontrol paneli", glow=True),
        P("brick", -2, 0, 4.0, WHITE, "Arm 1×1", "Kol 1×1"), P("brick", 2, 0, 4.0, WHITE, "Arm 1×1", "Kol 1×1"),
        P("round-plate", -2, 0, 3.6, DGREY, "Glove", "Eldiven"), P("round-plate", 2, 0, 3.6, DGREY, "Glove", "Eldiven"),
        P("plate", -1, 0, 5.2, DGREY, "Collar 3×1", "Yaka 3×1", w=3),
        P("brick", -1, 0, 5.6, WHITE, "Helmet 3×1", "Kask 3×1", w=3),
        P("plate", -1, 1, 5.6, GOLD, "Visor 3×1", "Vizör 3×1", w=3, glow=True),
        P("plate", -1, 0, 6.8, WHITE, "Helmet top 3×1", "Kask üstü 3×1", w=3),
        P("plate", 1, 0, 7.2, CANDY, "Flag 1×1", "Bayrak 1×1"),
    ]
    b[-1]["x"] = 3; b[-1]["y"] = 5.2
    b = bitir(b, P("star", 0, 0, 7.6, GOLD, "Star", "Yıldız", glow=True))
    assert len(b) == 20, len(b)
    tekli("astronot-20", 20, "SADECE 20 PARÇA", b, (
        "Bu 20 parçalık model; beyaz uzay giysisi, oksijen tüpleri, kontrol paneli, gri eldivenleri ve altın vizörlü kaskıyla bir astronotu anlatıyor. Son parça olan yıldız kaskının üstünde parladığında vizör ışıl ışıl yanıyor ve astronot uzay yürüyüşüne hazır hale geliyor.",
        "This 20-piece model shows an astronaut with a white space suit, oxygen tanks, a control panel, grey gloves and a helmet with a gold visor. When the star, the very last piece, shines above the helmet, the visor lights up and the astronaut is ready for a spacewalk."),
        [C("An astronaut. Only twenty bricks.", "Bir astronot. Sadece yirmi parça.", at=0.15),
         C("Moon boots first…", "Önce ay botları…", brick=1),
         C("…oxygen, very important…", "…oksijen, çok önemli…", brick=ilk(b, "Oxygen"), dur=4),
         C("…and a golden visor.", "…ve altın bir vizör.", brick=ilk(b, "Visor"), dur=3),
         C("One small step…", "Küçük bir adım…", finale=2.2)])


# ---------------------------------------------------------------- 4) Ejderha (40)
def ejderha_yap(s):
    gov, kar, kan, boy = parca(GREEN, "Dragon scales", "Ejderha pulu"), parca(LIME, "Belly", "Karın"), parca(DGREEN, "Wing", "Kanat"), parca(GOLD, "Horn", "Boynuz")
    goz = parca(GOLD, "Eye", "Göz", glow=True, tek=True)
    def f(x, y, z):
        eb = (x / (1.6 * s)) ** 2 + ((y - 2.2 * s) / (1.5 * s)) ** 2 + (z / (2.4 * s)) ** 2
        # boyun ve kafa (önde yukarı)
        nz, ny = z - 2.0 * s, y - 3.6 * s
        boyun = abs(x) < 0.7 * s + 0.3 and 0 < nz < 1.4 * s and abs(ny - nz * 0.9) < 0.8 * s + 0.3
        eh = (x / (1.1 * s + 0.2)) ** 2 + ((y - 5.2 * s) / (1.0 * s + 0.2)) ** 2 + ((z - 3.6 * s) / (1.4 * s + 0.2)) ** 2
        if eh <= 1:
            if y > 5.4 * s and abs(abs(x) - 0.5 * s) < 0.4 and z > 3.9 * s:
                return goz
            return gov
        if y > 5.8 * s and y < 7.0 * s and abs(abs(x) - 0.6 * s) < 0.35 and abs(z - 3.0 * s) < 0.4:
            return boy
        if boyun:
            return gov
        if eb <= 1:
            return kar if (y < 1.6 * s and abs(x) < 0.9 * s) else gov
        # kanatlar
        for sx in (-1, 1):
            wx = sx * x - 1.2 * s
            if 0 < wx < 3.0 * s and 3.0 * s < y < 3.0 * s + 2.4 * s * (1 - wx / (3.4 * s)) and abs(z + 0.2 * s) < 1.6 * s * (1 - wx / (3.6 * s)) + 0.3:
                return kan
        # kuyruk
        t = (-z - 2.0 * s) / (3.2 * s)
        if 0 <= t <= 1:
            r = (0.8 * s + 0.3) * (1 - t * 0.7)
            if x * x + (y - 1.6 * s + 1.0 * s * t) ** 2 <= r * r:
                return gov
        for sx in (-1, 1):
            for sz in (-1, 1):
                if abs(x - sx * 1.0 * s) < 0.45 * s + 0.3 and abs(z - sz * 1.2 * s) < 0.45 * s + 0.3 and y < 1.2 * s:
                    return kan
        return None
    m = int(4.6 * s) + 2
    return sekil_voksel(lambda x, y, z: f(-z, y, x), (-int(5.4 * s) - 2, int(5.2 * s) + 2), int(7.2 * s / 1.2) + 2, (-m, m))


def ejderha():
    v = uydur(ejderha_yap, 39, s0=0.5)
    b = ayarla(v, 39)
    x0, x1, z0, z1, tepe = kutu(b)
    b = bitir(b, P("round-brick", x1 + 1, round((z0 + z1) / 2), 4.8, ORANGE, "Fire breath", "Ateş nefesi", glow=True))
    tekli("ejderha-40", 40, "SADECE 40 PARÇA", b, (
        "Bu 40 parçalık model; yeşil pulları, açık yeşil karnı, koyu yeşil kanatları, altın boynuzları ve uzun kuyruğuyla küçük bir ejderhayı anlatıyor. Son parça olan ateş nefesi ağzından çıktığında gözleri parlıyor ve ejderha uçmaya hazır hale geliyor.",
        "This 40-piece model shows a little dragon with green scales, a light green belly, dark green wings, golden horns and a long tail. When the fire breath, the very last piece, comes out of its mouth, its eyes glow and the dragon is ready to fly."),
        [C("A dragon. Forty bricks.", "Bir ejderha. Kırk parça.", at=0.15),
         C("Strong legs and a long tail…", "Güçlü bacaklar ve uzun bir kuyruk…", brick=1, dur=4),
         C("…wings…", "…kanatlar…", brick=ilk(b, "Wing"), dur=3),
         C("…golden horns.", "…altın boynuzlar.", brick=34, dur=3),
         C("Careful… it's hot!", "Dikkat… sıcak!", finale=2.2)], kat=1.05)


# ---------------------------------------------------------------- 5) T-Rex (45)
def trex_yap(s):
    gov, kar, dis = parca("#6a994e", "T-Rex skin", "T-Rex derisi"), parca("#a7c957", "Belly", "Karın"), parca(WHITE, "Teeth", "Dişler", tek=True)
    goz = parca(GOLD, "Eye", "Göz", glow=True, tek=True)
    def f(x, y, z):
        # gövde eğik (önde yüksek)
        eb = (x / (1.5 * s)) ** 2 + ((y - 3.4 * s - 0.25 * z) / (1.4 * s)) ** 2 + (z / (2.4 * s)) ** 2
        eh = (x / (1.2 * s)) ** 2 + ((y - 5.6 * s) / (1.1 * s)) ** 2 + ((z - 2.8 * s) / (1.8 * s)) ** 2
        if eh <= 1:
            if z > 3.6 * s and abs(y - 5.0 * s) < 0.35 and abs(x) < 1.0 * s:
                return dis
            if y > 5.9 * s and abs(abs(x) - 0.7 * s) < 0.35 and abs(z - 2.6 * s) < 0.5:
                return goz
            return gov
        if eb <= 1:
            return kar if (z > 0.5 * s and y < 3.6 * s) else gov
        # bacaklar
        for sx in (-1, 1):
            if abs(x - sx * 1.0 * s) < 0.5 * s + 0.3 and abs(z + 0.2 * s) < 0.6 * s + 0.3 and y < 2.4 * s:
                return gov
            if abs(x - sx * 1.0 * s) < 0.5 * s + 0.3 and 0 < z + 0.2 * s < 1.4 * s and y < 0.6:
                return kar
            # küçük kollar
            if abs(x - sx * 1.1 * s) < 0.35 * s + 0.2 and abs(z - 1.8 * s) < 0.4 * s + 0.3 and abs(y - 3.8 * s) < 0.6:
                return gov
        t = (-z - 1.8 * s) / (3.6 * s)
        if 0 <= t <= 1:
            r = (1.0 * s + 0.3) * (1 - t * 0.75)
            if x * x + (y - 3.0 * s + 1.4 * s * t) ** 2 <= r * r:
                return gov
        return None
    m = int(2.0 * s) + 2
    return sekil_voksel(lambda x, y, z: f(-z, y, x), (-int(5.6 * s) - 2, int(5.0 * s) + 2), int(7.0 * s / 1.2) + 2, (-m, m))


def trex():
    v = uydur(trex_yap, 44, s0=0.5)
    b = ayarla(v, 44)
    x0, x1, z0, z1, tepe = kutu(b)
    b = bitir(b, P("round-plate", round((x0 + x1) / 2), round((z0 + z1) / 2), round(tepe, 2), GOLD, "Meteor", "Meteor", glow=True))
    tekli("t-rex-45", 45, "SADECE 45 PARÇA", b, (
        "Bu 45 parçalık model; yeşil derisi, açık yeşil karnı, güçlü bacakları, minik kolları, uzun kuyruğu ve beyaz dişleriyle bir T-Rex'i anlatıyor. Son parça olan meteor gökyüzünden düştüğünde gözleri parlıyor ve T-Rex bütün gücüyle kükrüyor.",
        "This 45-piece model shows a T-Rex with green skin, a light green belly, strong legs, tiny arms, a long tail and white teeth. When the meteor, the very last piece, falls from the sky, its eyes light up and the T-Rex roars with all its might."),
        [C("A T-Rex. Forty-five bricks.", "Bir T-Rex. Kırk beş parça.", at=0.15),
         C("Big legs, long tail…", "Kocaman bacaklar, uzun bir kuyruk…", brick=1, dur=4),
         C("…those tiny arms…", "…o minik kollar…", brick=22, dur=3),
         C("…and a lot of teeth.", "…ve bir sürü diş.", brick=38, dur=3),
         C("ROAR!", "KÜKREEE!", finale=2.2)], kat=1.05)


# ---------------------------------------------------------------- 6) Yel değirmeni (35)
def yel_degirmeni():
    pal = {"S": parca(ROCK, "Stone base", "Taş temel"), "W": parca(CREAM, "Tower", "Kule"), "D": parca(DWOOD, "Door", "Kapı"),
           "N": parca(GOLD, "Window", "Pencere", glow=True, tek=True), "R": parca(CANDY, "Roof", "Çatı")}
    v = ascii_voksel([
        ("p", ["SSSS", "SSSS", "SSSS", "SSSS"]),
        ("b", ["WWWW", "W..W", "W..W", "WDDW"]),
        ("b", ["WWWW", "N..N", "W..W", "WWWW"]),
        ("b", [".WW.", "W..W", "W..W", ".NW."]),
        ("b", [".WW.", ".WW.", ".WW.", ".WW."]),
        ("b", ["....", ".RR.", ".RR.", "...."]),
    ], pal)
    ek = []
    cy, cz = 6.0, 2
    ek.append(P("round-brick", -0.5 + 0.5, cz, cy - 0.6, DWOOD, "Hub", "Göbek"))
    ek[-1]["x"] = 0
    for dx, dy, w, h in ((1, 0, 4, 1), (-4, 0, 4, 1)):
        ek.append(P("plate", dx, cz + 1, cy - 0.2, WOOD, "Sail 4×1", "Kanat 4×1", w=4))
    ek.append(P("brick", 0, cz + 1, cy + 0.6, WOOD, "Sail 1×1", "Kanat 1×1"))
    ek.append(P("brick", 0, cz + 1, cy + 1.8, WOOD, "Sail 1×1", "Kanat 1×1"))
    ek.append(P("brick", 0, cz + 1, cy - 1.8, WOOD, "Sail 1×1", "Kanat 1×1"))
    ek.append(P("brick", 0, cz + 1, cy - 3.0, WOOD, "Sail 1×1", "Kanat 1×1"))
    for x, z in ((-5, -3), (4, -3)):
        ek += [P("round-plate", x, z, 0, CANDY, "Tulip", "Lale"), P("round-plate", x + 1, z + 4, 0, GOLD, "Tulip", "Lale")]
    son = P("round-plate", 0, cz + 2, cy - 0.2, GOLD, "Wind spark", "Rüzgâr pırıltısı", glow=True)
    b = birlestir(v, 35, ek, son)
    tekli("yel-degirmeni-35", 35, "SADECE 35 PARÇA", b, (
        "Bu 35 parçalık model; taş temeli, krem rengi kulesi, ahşap kapısı, ışıklı pencereleri, kırmızı çatısı, dört ahşap kanadı ve etrafındaki lalelerle bir yel değirmenini anlatıyor. Son parça olan rüzgâr pırıltısı yerine oturduğunda pencereler yanıyor ve değirmen dönmeye hazır hale geliyor.",
        "This 35-piece model shows a windmill with a stone base, a cream tower, a wooden door, glowing windows, a red roof, four wooden sails and tulips around it. When the wind sparkle, the very last piece, is added, the windows light up and the windmill is ready to spin."),
        [C("A windmill. Thirty-five bricks.", "Bir yel değirmeni. Otuz beş parça.", at=0.15),
         C("A stone base…", "Taş bir temel…", brick=1),
         C("…a round tower…", "…yuvarlak bir kule…", brick=ilk(b, "Tower"), dur=3),
         C("…and four big sails.", "…ve dört büyük kanat.", brick=ilk(b, "Sail"), dur=4),
         C("Let the wind blow!", "Rüzgâr essin!", finale=2.2)])


# ---------------------------------------------------------------- 7) Kale kulesi (50'nin altında → 47)
def kale_kulesi():
    pal = {"S": parca(ROCK, "Stone", "Taş"), "D": parca(DWOOD, "Door", "Kapı"), "N": parca(GOLD, "Window", "Pencere", glow=True, tek=True),
           "B": parca(STEEL, "Battlement", "Mazgal")}
    v = ascii_voksel([
        ("b", ["SSSS", "S..S", "S..S", "SDDS"]),
        ("b", ["SSSS", "S..S", "S..S", "SDDS"]),
        ("b", ["SSSS", "N..S", "S..N", "SSSS"]),
        ("b", ["SSSS", "S..S", "S..S", "SNSS"]),
        ("p", ["SSSS", "SSSS", "SSSS", "SSSS"]),
        ("b", ["B.B.", "...B", "B...", ".B.B"]),
    ], pal)
    ek = [P("round-brick", 0, 0, 0, DGREY, "Flag pole", "Bayrak direği")]
    ek[0]["x"] = 1; ek[0]["z"] = 1; ek[0]["y"] = 5.2
    ek.append(P("plate", 2, 1, 6.0, CANDY, "Flag 1×1", "Bayrak 1×1"))
    son = P("round-plate", 1, 1, 6.4, GOLD, "Flag top", "Bayrak tepesi", glow=True)
    son["x"] = -1; son["z"] = -1
    b = birlestir(v, 47, ek, son)
    tekli("kale-kulesi-47", 47, "50 PARÇANIN ALTINDA?", b, (
        "Bu 47 parçalık model; gri taş duvarları, ahşap kapısı, ışıklı pencereleri, mazgallı tepesi ve kırmızı bayrağıyla bir kale kulesini anlatıyor. Son parça olan bayrak tepesi yerine oturduğunda pencereler yanıyor ve kule 50 parçanın altında, üç parça eksikle tamamlanıyor.",
        "This 47-piece model shows a castle tower with grey stone walls, a wooden door, glowing windows, battlements on top and a red flag. When the flag top, the very last piece, is added, the windows light up and the tower is finished under 50 pieces, with three to spare."),
        [C("A castle tower. Under fifty bricks?", "Bir kale kulesi. Elli parçanın altında?", at=0.15, dur=3),
         C("Stone walls and a big door…", "Taş duvarlar ve büyük bir kapı…", brick=1, dur=4),
         C("…windows for the archers…", "…okçular için pencereler…", brick=ilk(b, "Window"), dur=4),
         C("…battlements on top. Close…", "…tepede mazgallar. Yaklaştık…", brick=ilk(b, "Battlement"), dur=4),
         C("Forty-seven. Three to spare!", "Kırk yedi. Üç parça arttı!", finale=2.1, dur=2.9)],
        done=("MADE IT!", "BAŞARDIK!"), ekstra={"title": "UNDER 50 BRICKS?", "counterMax": 50, "counterColors": True})


# ---------------------------------------------------------------- 8) İtfaiye aracı (60'ın altında → 57)
def itfaiye():
    pal = {"W": parca(BLACK, "Wheel", "Tekerlek"), "C": parca(DGREY, "Chassis", "Şasi"), "R": parca(RED, "Fire truck body", "İtfaiye gövdesi"),
           "G": parca(ICE2, "Windshield", "Ön cam"), "S": parca(WHITE, "White stripe", "Beyaz şerit"), "L": parca(STEEL, "Ladder", "Merdiven"),
           "H": parca(GOLD, "Headlight", "Far", glow=True, tek=True), "B": parca(BLUE, "Siren", "Siren", glow=True, tek=True)}
    v = ascii_voksel([
        ("b", ["WW..WW.WW", ".........", "WW..WW.WW"], "x"),
        ("p", ["CCCCCCCCC", "CCCCCCCCC", "CCCCCCCCC"], "x"),
        ("b", ["RRRRRRRRH", "RRRRRRRRR", "RRRRRRRRH"], "x"),
        ("b", ["SSSSSSRGG", "RRRRRRRGG", "SSSSSSRGG"], "x"),
        ("p", ["RRRRRRRRR", "RRRRRRRRR", "RRRRRRRRR"], "x"),
        ("b", ["......B.B", ".LLLLLL..", "........."], "x"),
    ], pal)
    son = P("round-plate", 0, 0, 6.0, GOLD, "Fire bell", "İtfaiye çanı", glow=True)
    son["x"] = -2; son["z"] = -1; son["y"] = 5.2
    b = birlestir(v, 57, [], son)
    tekli("itfaiye-57", 57, "60 PARÇANIN ALTINDA?", b, (
        "Bu 57 parçalık model; siyah tekerlekleri, koyu şasisi, beyaz şeritli kırmızı gövdesi, ön camı, gümüş merdiveni ve mavi sirenleriyle bir itfaiye aracını anlatıyor. Son parça olan itfaiye çanı takıldığında farlar ve sirenler yanıyor ve araç 60 parçanın altında, üç parça eksikle tamamlanıyor.",
        "This 57-piece model shows a fire truck with black wheels, a dark chassis, a red body with white stripes, a windshield, a silver ladder and blue sirens. When the fire bell, the very last piece, is added, the headlights and sirens light up and the truck is finished under 60 pieces, with three to spare."),
        [C("A fire truck. Under sixty bricks?", "Bir itfaiye aracı. Altmış parçanın altında?", at=0.15, dur=3),
         C("Six big wheels…", "Altı büyük tekerlek…", brick=1),
         C("…a red body with stripes…", "…şeritli kırmızı bir gövde…", brick=ilk(b, "Fire truck body"), dur=4),
         C("…ladder and sirens. Close…", "…merdiven ve sirenler. Yaklaştık…", brick=ilk(b, "Ladder"), dur=4),
         C("Fifty-seven. Three to spare!", "Elli yedi. Üç parça arttı!", finale=2.1, dur=2.9)],
        done=("MADE IT!", "BAŞARDIK!"), ekstra={"title": "UNDER 60 BRICKS?", "counterMax": 60, "counterColors": True})


# ---------------------------------------------------------------- 9) Fener (15)
def fener_lamba():
    b = [
        P("plate", -1, -1, 0, DARK, "Base 3×3", "Taban 3×3", w=3, d=3),
        P("round-brick", -1, -1, 0.4, DARK, "Frame post", "Çerçeve direği"), P("round-brick", 1, -1, 0.4, DARK, "Frame post", "Çerçeve direği"),
        P("round-brick", -1, 1, 0.4, DARK, "Frame post", "Çerçeve direği"), P("round-brick", 1, 1, 0.4, DARK, "Frame post", "Çerçeve direği"),
        P("round-brick", 0, 0, 0.4, CREAM, "Candle", "Mum"),
        P("round-brick", -1, -1, 1.6, DARK, "Frame post", "Çerçeve direği"), P("round-brick", 1, -1, 1.6, DARK, "Frame post", "Çerçeve direği"),
        P("round-brick", -1, 1, 1.6, DARK, "Frame post", "Çerçeve direği"), P("round-brick", 1, 1, 1.6, DARK, "Frame post", "Çerçeve direği"),
        P("plate", -1, -1, 2.8, DARK, "Lantern top 3×3", "Fener tepesi 3×3", w=3, d=3),
        P("plate", 0, 0, 3.2, DARK, "Cap 1×1", "Başlık 1×1"),
        P("round-plate", 0, 0, 3.6, GOLD, "Handle", "Kulp"),
        P("round-plate", 2, 2, 0, WHITE, "Snow", "Kar"),
    ]
    b.append(P("round-brick", 0, 0, 1.6, GOLD, "Flame", "Alev", glow=True))
    assert len(b) == 15, len(b)
    tekli("fener-15", 15, "SADECE 15 PARÇA", b, (
        "Bu 15 parçalık model; koyu metal çerçevesi, dört köşe direği, krem rengi mumu ve altın kulpuyla eski usul bir feneri anlatıyor. Son parça olan alev mumun üstüne yerleştiğinde fener ışıl ışıl yanıyor ve karlı geceyi aydınlatıyor.",
        "This 15-piece model shows an old-style lantern with a dark metal frame, four corner posts, a cream candle and a golden handle. When the flame, the very last piece, lands on the candle, the lantern lights up and brightens the snowy night."),
        [C("A lantern. Only fifteen bricks.", "Bir fener. Sadece on beş parça.", at=0.15),
         C("A frame…", "Bir çerçeve…", brick=1),
         C("…a candle inside…", "…içinde bir mum…", brick=ilk(b, "Candle"), dur=3),
         C("…a handle to carry it.", "…taşımak için bir kulp.", brick=ilk(b, "Handle"), dur=3),
         C("Let there be light.", "Işık olsun.", finale=2.2)])


# ---------------------------------------------------------------- 10) Tahmin: tren istasyonu
def tren_istasyonu():
    v = kulube_govde(10, 5, 3, 4, "#bc6c25", "#7f4f24", "#264653")
    b = ayarla(v, None, maxl=6, oran=0.0)
    ek = []
    for x in range(-12, 12, 4):
        ek.append(P("plate", x, 6, 0, DGREY, "Rail 4×1", "Ray 4×1", w=4))
        ek.append(P("plate", x, 8, 0, DGREY, "Rail 4×1", "Ray 4×1", w=4))
    ek += [P("plate", -6, 4, 0, STEEL, "Platform 12×1", "Peron 12×1", w=12)]
    ek[-1]["w"] = 12
    for x in (-4, 3):
        lamba(ek, x, 4)
    ek += [P("brick", -9, 4, 0, WOOD, "Bench 2×1", "Bank 2×1", w=2), P("round-plate", 6, 4, 0.4, GOLD, "Suitcase", "Valiz"),
           P("brick", 7, 4, 0.4, NAVY, "Traveler 1×1", "Yolcu 1×1"), P("round-brick", 7, 4, 1.6, SKIN, "Traveler head", "Yolcu kafası")]
    for x, z in ((-11, -4), (10, -4)):
        agac(ek, x, z, 3)
    b += ek
    sirala(b)
    tepe = max(p["y"] for p in b)
    b.append(P("plate", -1, 3, round(tepe - 1.6, 2), WHITE, "Station clock 2×1", "İstasyon saati 2×1", w=2, glow=True))
    tahmin("tahmin-tren-istasyonu", b, "tren istasyonunda", "train station", (
        "turuncu tuğla duvarları, ışıklı pencereleri, karla kaplı çatısı, peronu, rayları, lambaları, bankı, valizli yolcusu, istasyon saati ve çam ağaçlarıyla karlı bir kasabadaki tren istasyonunu anlatıyor.",
        "a train station in a snowy town with orange brick walls, glowing windows, a snow-covered roof, a platform, rails, lamps, a bench, a traveler with a suitcase, a station clock and pine trees."),
        ("Count the rails too… every piece counts.", "Rayları da say… her parça sayılır."))


# ---------------------------------------------------------------- 11) Tahmin: uzay istasyonu
def uzay_istasyonu():
    b = []
    mod, pan, pen = WHITE, "#1d3557", GOLD
    for k, x in enumerate(range(-6, 7, 3)):
        for y in (0, 1.2):
            b.append(P("brick", x, -1, 2.4 + y, mod, "Module 3×2", "Modül 3×2", w=3, d=2))
        b.append(P("round-plate", x + 1, 1, 3.6, pen, "Porthole", "Lomboz", glow=True))
    for x in (-10, 8):
        for z in (-4, -2, 0, 2):
            b.append(P("plate", x, z, 3.2, pan, "Solar panel 2×2", "Güneş paneli 2×2", w=2, d=2))
        b.append(P("plate", x + (2 if x < 0 else -2), -1, 3.2, STEEL, "Truss 2×1", "Kiriş 2×1", w=2))
    for x in (-3, 2):
        b += [P("round-brick", x, -1, 1.2, STEEL, "Support", "Destek"), P("round-brick", x, -1, 0, STEEL, "Support", "Destek")]
    b += [P("brick", -1, -4, 2.4, mod, "Dock 2×3", "Kenetlenme 2×3", w=2, d=3), P("round-brick", -0.5, -5, 3.6, CANDY, "Capsule", "Kapsül")]
    b[-1]["x"] = 0
    b += [P("plate", -1, 1, 4.8, STEEL, "Antenna base 2×1", "Anten tabanı 2×1", w=2), P("round-brick", 0, 1, 5.2, STEEL, "Antenna", "Anten")]
    for x, z in ((-12, 6), (11, -7), (-8, -8), (9, 7), (0, 9)):
        b.append(P("round-plate", x, z, 0, GOLD, "Star", "Yıldız", glow=True))
    sirala(b)
    b.append(P("star", -0.5, 1, 6.4, GOLD, "Beacon", "Işık", glow=True))
    b[-1]["x"] = 0
    tahmin("tahmin-uzay-istasyonu", b, "uzay istasyonunda", "space station", (
        "beyaz modülleri, ışıklı lombozları, iki yanındaki mavi güneş panelleri, kirişleri, kenetlenmiş kapsülü, anteni ve etrafındaki yıldızlarla uzayda süzülen bir uzay istasyonunu anlatıyor.",
        "a space station floating in space with white modules, glowing portholes, blue solar panels on both sides, trusses, a docked capsule, an antenna and stars all around."),
        ("Count the solar panels too… every piece counts.", "Güneş panellerini de say… her parça sayılır."), bak=0.4)


# ---------------------------------------------------------------- 12) Tahmin: kulübe verandası
def veranda():
    b = []
    for x in range(-5, 5, 2):
        b.append(P("plate", x, 0, 0, WOOD, "Porch floor 2×4", "Veranda zemini 2×4", w=2, d=4))
    for x in (-5, 4):
        for z in (0, 3):
            for y in (0.4, 1.6, 2.8):
                b.append(P("round-brick", x, z, y, DWOOD, "Porch post", "Veranda direği"))
    for y in (0.4, 1.6, 2.8, 4.0):
        b.append(P("brick", -5, -1, y, "#8b5a2b", "Log wall 4×1", "Kütük duvar 4×1", w=4))
        b.append(P("brick", 1, -1, y, "#8b5a2b", "Log wall 4×1", "Kütük duvar 4×1", w=4))
    b.append(P("brick", -1, -1, 0.4, DWOOD, "Door 2×1", "Kapı 2×1", w=2))
    b.append(P("brick", -1, -1, 1.6, DWOOD, "Door 2×1", "Kapı 2×1", w=2))
    b.append(P("brick", -1, -1, 2.8, "#8b5a2b", "Log wall 2×1", "Kütük duvar 2×1", w=2))
    b.append(P("brick", -1, -1, 4.0, "#8b5a2b", "Log wall 2×1", "Kütük duvar 2×1", w=2))
    for x in (-4, 2):
        b.append(P("plate", x, -1, 1.6, GOLD, "Window 2×1", "Pencere 2×1", w=2, glow=True))
    for x in range(-6, 6, 4):
        b.append(P("plate", x, -1, 4.0 + 1.2, "#6d2e46", "Porch roof 4×6", "Veranda çatısı 4×6", w=4, d=6))
        b.append(P("plate", x, -1, 5.6, WHITE, "Roof snow 4×6", "Çatı karı 4×6", w=4, d=6))
    b += [P("brick", 2, 1, 0.4, WOOD, "Rocking chair 2×1", "Sallanan sandalye 2×1", w=2), P("brick", 2, 1, 1.6, WOOD, "Chair back 2×1", "Sandalye sırtı 2×1", w=2),
          P("round-brick", -3, 2, 0.4, CANDY, "Mug table", "Kupa sehpası"), P("round-plate", -3, 2, 1.6, WHITE, "Hot cocoa", "Sıcak kakao"),
          P("brick", -4, 1, 0.4, BROWN, "Firewood 1×1", "Odun 1×1"), P("brick", -4, 1, 1.6, BROWN, "Firewood 1×1", "Odun 1×1"),
          P("round-brick", 3, 3, 0.4, ORANGE, "Cat", "Kedi")]
    for x, z in ((-8, 1), (7, 2)):
        agac(b, x, z, 3)
    sirala(b)
    b.append(P("round-plate", -0.5, 3, 4.0, GOLD, "Porch lantern", "Veranda feneri", glow=True))
    b[-1]["x"] = 0
    tahmin("tahmin-veranda", b, "verandada", "cabin porch", (
        "kütük duvarları, ahşap kapısı, ışıklı pencereleri, karlı çatısı, sallanan sandalyesi, sıcak kakaolu sehpası, odun yığını, uyuyan kedisi, veranda feneri ve çam ağaçlarıyla bir dağ kulübesinin sıcacık verandasını anlatıyor.",
        "the cozy porch of a mountain cabin with log walls, a wooden door, glowing windows, a snowy roof, a rocking chair, a table with hot cocoa, a pile of firewood, a sleeping cat, a porch lantern and pine trees."),
        ("Don't forget the cat… every piece counts.", "Kediyi unutma… her parça sayılır."))


# ---------------------------------------------------------------- 13) Ağaç 5 / 50 / 500 ve Bonsai 5 / 50 / 500
def agac_yap(s, bonsai=False):
    gov, yap1, yap2 = parca(BROWN, "Trunk", "Gövde"), parca(GREEN, "Leaves", "Yaprak"), parca(LIME, "Leaves", "Yaprak")
    sak, top = parca("#3a5a40", "Pot", "Saksı"), parca(DARK, "Soil", "Toprak")
    def f(x, y, z):
        r = math.hypot(x, z)
        if bonsai:
            if y < 1.2 * s + 0.6:
                if max(abs(x), abs(z)) < 2.2 * s + 0.5:
                    return sak if (max(abs(x), abs(z)) > 2.2 * s - 0.6 or y < 0.6) else top
                return None
            yy = y - 1.2 * s
            cx = 0.9 * s * math.sin(yy / (1.4 * s + 0.1))
            if yy < 3.2 * s and math.hypot(x - cx, z) < 0.55 * s + 0.35:
                return gov
            for (px, py, pr) in ((-1.6, 3.6, 1.6), (1.8, 3.0, 1.4), (0.2, 4.6, 1.5)):
                if (x - px * s) ** 2 + ((yy - py * s) / 0.6) ** 2 + z * z <= (pr * s + 0.3) ** 2:
                    return yap1 if (int(x + z) % 2) else yap2
            return None
        if y < 3.0 * s and r < 0.7 * s + 0.35:
            return gov
        for (px, py, pz, pr) in ((0, 4.6, 0, 2.4), (-1.4, 3.6, 0.6, 1.6), (1.5, 3.8, -0.4, 1.6), (0.3, 6.0, 0, 1.6)):
            if (x - px * s) ** 2 + (y - py * s) ** 2 + (z - pz * s) ** 2 <= (pr * s + 0.3) ** 2:
                return yap1 if (int(y / 1.2) + int(x)) % 3 else yap2
        return None
    m = int(4.2 * s) + 2
    return sekil_voksel(f, (-m, m), int(8.2 * s / 1.2) + 2, (-m, m))


def agac_karsilastir():
    g5 = [P("brick", 0, 0, 0, BROWN, "Trunk 1×1", "Gövde 1×1"), P("brick", 0, 0, 1.2, BROWN, "Trunk 1×1", "Gövde 1×1"),
          P("brick", -1, -1, 2.4, GREEN, "Leaves 3×3", "Yaprak 3×3", w=3, d=3), P("brick", -1, -1, 3.6, LIME, "Leaves 3×3", "Yaprak 3×3", w=3, d=3),
          P("plate", 0, 0, 4.8, GREEN, "Treetop 1×1", "Ağaç tepesi 1×1")]
    g50 = ayarla(uydur(agac_yap, 50, s0=0.45), 50)
    g500 = ayarla(uydur(agac_yap, 500, s0=0.9, adim=0.03), 500)
    sirala(g50, g500)
    kucuk_karsilastirma("agac-5-50-500", [g5, g50, g500], ("5", "50", "500"), (
        "Bu videoda aynı ağaç üç farklı parça bütçesiyle yan yana kuruluyor: 5, 50 ve 500 parça. 5 parçalık ağaç bir gövde ve iki yaprak bloğundan oluşurken 500 parçalık olan kalın gövdesi ve iki tonlu yeşil yaprak kümeleriyle kocaman bir ağaca dönüşüyor.",
        "In this video the same tree is built side by side with three brick budgets: 5, 50 and 500 pieces. The 5-piece tree is a trunk and two blocks of leaves, while the 500-piece one turns into a huge tree with a thick trunk and clusters of leaves in two shades of green."),
        [C("Same tree. Three budgets.", "Aynı ağaç. Üç bütçe.", at=0.15, dur=3),
         C("Five bricks… a very square tree.", "Beş parça… epey köşeli bir ağaç.", groupDone=0, dur=4),
         C("Fifty bricks gets real leaves.", "Elli parçayla gerçek yapraklar geliyor.", groupDone=1, dur=5),
         C("And five hundred? A tree you could climb.", "Peki beş yüz? Tırmanılacak bir ağaç.", at=27, dur=6),
         C("Which one would you plant?", "Sen hangisini dikerdin?", finale=2.4, dur=3.6)])


def bonsai():
    g5 = [P("brick", -1, -1, 0, "#3a5a40", "Pot 3×3", "Saksı 3×3", w=3, d=3), P("plate", -1, -1, 1.2, DARK, "Soil 3×3", "Toprak 3×3", w=3, d=3),
          P("brick", 0, 0, 1.6, BROWN, "Trunk 1×1", "Gövde 1×1"), P("plate", -2, -1, 2.8, GREEN, "Leaves 4×2", "Yaprak 4×2", w=4, d=2),
          P("plate", 0, -1, 3.2, LIME, "Leaves 3×2", "Yaprak 3×2", w=3, d=2)]
    g50 = ayarla(uydur(lambda s: agac_yap(s, True), 50, s0=0.45), 50)
    g500 = ayarla(uydur(lambda s: agac_yap(s, True), 500, s0=0.9, adim=0.03), 500)
    sirala(g50, g500)
    kucuk_karsilastirma("bonsai-5-50-500", [g5, g50, g500], ("5", "50", "500"), (
        "Bu videoda aynı bonsai ağacı üç farklı parça bütçesiyle yan yana kuruluyor: 5, 50 ve 500 parça. 5 parçalık bonsai bir saksı ve birkaç yaprak katmanından oluşurken 500 parçalık olan yeşil saksısı, kıvrımlı gövdesi ve bulut gibi yaprak kümeleriyle gerçek bir bonsaiye dönüşüyor.",
        "In this video the same bonsai tree is built side by side with three brick budgets: 5, 50 and 500 pieces. The 5-piece bonsai is a pot and a few layers of leaves, while the 500-piece one becomes a real bonsai with a green pot, a curved trunk and cloud-like clusters of leaves."),
        [C("Same bonsai. Three budgets.", "Aynı bonsai. Üç bütçe.", at=0.15, dur=3),
         C("Five bricks… a pot with a hat.", "Beş parça… şapkalı bir saksı.", groupDone=0, dur=4),
         C("Fifty bricks gets a curved trunk.", "Elli parçayla kıvrımlı bir gövde geliyor.", groupDone=1, dur=5),
         C("And five hundred? Patience, brick by brick.", "Peki beş yüz? Sabır, parça parça.", at=27, dur=6),
         C("Which one would you keep on your desk?", "Hangisini masanda tutardın?", finale=2.4, dur=3.6)])


# ---------------------------------------------------------------- 14) Roket 10 / 100 / 1.000
def roket_yap(s):
    gov, ser, bur, kan = parca(WHITE, "Rocket body", "Roket gövdesi"), parca(CANDY, "Red band", "Kırmızı bant"), parca(CANDY, "Nose cone", "Burun konisi"), parca(NAVY, "Fin", "Kanatçık")
    pen = parca(ICE2, "Window", "Pencere", glow=True, tek=True); mot = parca(DGREY, "Engine", "Motor"); ped = parca(STEEL, "Launch pad", "Fırlatma rampası")
    R, H = 1.6 * s, 9 * s
    def f(x, y, z):
        r = math.hypot(x, z)
        if y < 0.6 + 0.01:
            return ped if r < R + 2.4 * s else None
        yy = y - 1.2
        if yy < 0:
            return mot if r < R * 0.75 else None
        if yy < H:
            if r <= R:
                if r > R - 1.1:
                    if abs(yy - H * 0.62) < 0.7 and abs(x) < 0.6 and z > 0:
                        return pen
                    return ser if (abs(yy - H * 0.3) < 0.7 or abs(yy - H * 0.85) < 0.7) else gov
                return None
            if yy < H * 0.3 and r < R + 1.6 * s * (1 - yy / (H * 0.3)) and (abs(x) < 0.6 or abs(z) < 0.6):
                return kan
            return None
        if yy < H + 2.8 * s:
            return bur if r <= R * (1 - (yy - H) / (2.8 * s)) + 0.3 else None
        return None
    m = int(R + 2.4 * s) + 2
    return sekil_voksel(f, (-m, m), int((H + 2.8 * s + 1.2) / 1.2) + 2, (-m, m))


def roket():
    g10 = [P("plate", -1, -1, 0, STEEL, "Launch pad 3×3", "Fırlatma rampası 3×3", w=3, d=3),
           P("brick", 0, 0, 0.4, NAVY, "Fins 1×1", "Kanatçıklar 1×1"), P("brick", 0, 0, 1.6, WHITE, "Rocket body 1×1", "Roket gövdesi 1×1"),
           P("brick", 0, 0, 2.8, CANDY, "Red band 1×1", "Kırmızı bant 1×1"), P("brick", 0, 0, 4.0, WHITE, "Rocket body 1×1", "Roket gövdesi 1×1"),
           P("round-plate", 0, 1, 4.0, ICE2, "Window", "Pencere", glow=True), P("brick", 0, 0, 5.2, WHITE, "Rocket body 1×1", "Roket gövdesi 1×1"),
           P("round-brick", 0, 0, 6.4, CANDY, "Nose cone", "Burun konisi"), P("round-plate", 2, 2, 0, ORANGE, "Fuel tank", "Yakıt tankı"),
           P("star", 0, 0, 7.6, GOLD, "Launch star", "Fırlatma yıldızı", glow=True)]
    g100 = ayarla(uydur(roket_yap, 99, s0=0.5), 99)
    ek = []
    for x in (-12, 11):
        for k in range(5):
            ek.append(P("brick", x, -2, 1.2 * k, "#e76f51" if k % 2 else STEEL, "Launch tower 1×1", "Fırlatma kulesi 1×1"))
    for x, z in ((-10, 10), (9, 10), (-13, 4), (12, 5)):
        ek += [P("round-brick", x, z, 0, ORANGE, "Fuel tank", "Yakıt tankı"), P("round-plate", x, z, 1.2, WHITE, "Tank cap", "Tank kapağı")]
    for x in (-3, 2):
        ek += [P("brick", x, 12, 0, WHITE, "Astronaut 1×1", "Astronot 1×1"), P("round-brick", x, 12, 1.2, WHITE, "Helmet", "Kask"),
               P("round-plate", x, 12, 2.4, GOLD, "Visor", "Vizör")]
    ek += [P("plate", -2, 13, 0, STEEL, "Path 4×1", "Yol 4×1", w=4), P("plate", -2, 14, 0, STEEL, "Path 4×1", "Yol 4×1", w=4)]
    hedef = 999 - len(ek)
    g1000 = ayarla(uydur(roket_yap, hedef, s0=1.2, adim=0.03), hedef)
    sirala(g100, g1000)
    g1000 = g1000 + ek
    tepe = max(p["y"] for p in g1000)
    g100.append(P("star", -0.5, -0.5, round(max(p["y"] for p in g100) + 1.2, 2), GOLD, "Launch star", "Fırlatma yıldızı", glow=True))
    g1000.append(P("star", -0.5, -0.5, round(tepe + 1.2, 2), GOLD, "Launch star", "Fırlatma yıldızı", glow=True))
    assert len(g100) == 100 and len(g1000) == 1000, (len(g100), len(g1000))
    buyuk_karsilastirma("roket-10-100-1000", g10, g100, g1000, (
        "Bu videoda aynı roket üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık roket birkaç bloktan oluşan minik bir kuleyken 1.000 parçalık roket kırmızı bantlı beyaz gövdesi, ışıklı penceresi, lacivert kanatçıkları, fırlatma kuleleri, yakıt tankları ve astronotlarıyla bütün bir fırlatma üssüne dönüşüyor.",
        "In this video the same rocket is built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece rocket is a tiny tower of a few blocks, while the 1,000-piece one becomes a whole launch base with a white body with red bands, a glowing window, navy fins, launch towers, fuel tanks and astronauts."),
        [C("A rocket. Ten, a hundred, a thousand.", "Bir roket. On, yüz, bin.", at=0.15, dur=3),
         C("Ten bricks… ready for a short trip.", "On parça… kısa bir yolculuğa hazır.", groupDone=0, dur=4),
         C("A hundred gets fins and a nose cone.", "Yüz parçayla kanatçıklar ve burun konisi geliyor.", groupDone=1, dur=5),
         C("And a thousand? A whole launch base.", "Peki bin? Koca bir fırlatma üssü.", at=20, dur=6),
         C("Which one goes to the Moon?", "Hangisi Ay'a gider?", finale=1.2, dur=3.3)], lookY=10)


# ---------------------------------------------------------------- 15) Korsan gemisi 10 / 100 / 1.000
def gemi_yap(s):
    gov, ust, yel, dir_, bay = parca(DWOOD, "Hull", "Gövde"), parca(WOOD, "Deck", "Güverte"), parca(CREAM, "Sail", "Yelken"), parca(BROWN, "Mast", "Direk"), parca(BLACK, "Pirate flag", "Korsan bayrağı")
    kirmizi = parca(CANDY, "Hull stripe", "Gövde şeridi"); pen = parca(GOLD, "Cabin window", "Kamara penceresi", glow=True, tek=True)
    L, Wd, Hh = 6.0 * s, 2.0 * s, 2.6 * s
    def f(x, y, z):
        # gövde x boyunca, uçlar daralıyor
        if y < Hh:
            t = abs(x) / L
            if t > 1:
                return None
            w = Wd * math.sqrt(max(0, 1 - t ** 3)) * (0.55 + 0.45 * y / Hh)
            if abs(z) <= w:
                if abs(z) > w - 1.0 or y < 1.2:
                    if abs(y - Hh * 0.6) < 0.6:
                        return kirmizi
                    if x < -L * 0.75 and abs(y - Hh * 0.75) < 0.6 and abs(z) < 0.6:
                        return pen
                    return gov
                if y > Hh - 1.3:
                    return ust
            return None
        yy = y - Hh
        for mx, mh in ((-1.8 * s, 6.0 * s), (1.6 * s, 7.4 * s)):
            if abs(x - mx) < 0.75 and abs(z) < 0.75 and yy < mh:
                return dir_
            if abs(z) < 0.75 and 1.6 * s < yy < mh - 0.8 * s and abs(x - mx) < 1.9 * s * (1 - 0.35 * (yy - 1.6 * s) / (mh - 2.4 * s)) and abs(x - mx) > 0.5:
                return yel
            if abs(x - mx) < 1.0 * s + 0.3 and abs(z) < 0.75 and mh - 0.2 <= yy < mh + 1.0 and x > mx and mx > 0:
                return bay
        return None
    m = int(L) + 2
    return sekil_voksel(f, (-m, m), int((2.6 * s + 8.6 * s) / 1.2) + 2, (-int(Wd) - 2, int(Wd) + 2))


def korsan_gemisi():
    g10 = [P("plate", -3, -1, 0, SEA, "Sea 6×3", "Deniz 6×3", w=6, d=3), P("brick", -2, -1, 0.4, DWOOD, "Hull 4×2", "Gövde 4×2", w=4, d=2),
           P("plate", -2, -1, 1.6, WOOD, "Deck 4×2", "Güverte 4×2", w=4, d=2), P("round-brick", 0, -1, 2.0, BROWN, "Mast", "Direk"),
           P("round-brick", 0, -1, 3.2, BROWN, "Mast", "Direk"), P("brick", -1, 0, 2.0, CREAM, "Sail 3×1", "Yelken 3×1", w=3),
           P("brick", -1, 0, 3.2, CREAM, "Sail 3×1", "Yelken 3×1", w=3), P("round-plate", 2, 0, 1.6, GOLD, "Treasure", "Hazine", glow=True),
           P("round-plate", -4, 1, 0.4, ICE2, "Wave", "Dalga"), P("plate", 0, -1, 4.4, BLACK, "Pirate flag 1×1", "Korsan bayrağı 1×1")]
    g100 = ayarla(uydur(gemi_yap, 99, s0=0.5), 99)
    g1000 = ayarla(uydur(gemi_yap, 950, s0=1.2, adim=0.03), 950)
    sirala(g100, g1000)
    ek = []
    for x, z in ((-15, -6), (13, -7), (-14, 7), (14, 6), (0, 9), (-7, -9), (7, 9)):
        ek += [P("plate", x, z, 0, SEA, "Sea 3×2", "Deniz 3×2", w=3, d=2), P("round-plate", x + 1, z, 0.4, ICE2, "Wave", "Dalga")]
    ek += [P("plate", -14, -14, 0, SAND, "Island 4×4", "Ada 4×4", w=4, d=4), P("round-brick", -13, -13, 0.4, BROWN, "Palm trunk", "Palmiye gövdesi"),
           P("round-brick", -13, -13, 1.6, BROWN, "Palm trunk", "Palmiye gövdesi"), P("plate", -14, -14, 2.8, GREEN, "Palm leaves 3×3", "Palmiye yaprağı 3×3", w=3, d=3),
           P("brick", -12, -12, 0.4, DWOOD, "Treasure chest 2×1", "Hazine sandığı 2×1", w=2), P("round-plate", -11, -12, 1.6, GOLD, "Gold coins", "Altın paralar", glow=True)]
    for x, z in ((10, -12), (12, -11)):
        ek += [P("round-brick", x, z, 0, DGREY, "Rock", "Kaya")]
    while len(g1000) + len(ek) < 999:
        k = len(ek)
        ek.append(P("round-plate", -16 + (k * 7) % 32, 15 - (k * 3) % 6, 0, SEA, "Sea foam", "Deniz köpüğü"))
    g1000 = g1000 + ek
    tepe = max(p["y"] for p in g1000)
    g100.append(P("round-plate", 0, 0, round(max(p["y"] for p in g100) + 1.2, 2), GOLD, "Crow's nest lamp", "Gözcü feneri", glow=True))
    g1000.append(P("star", 2, 0, round(tepe + 1.2, 2), GOLD, "Crow's nest lamp", "Gözcü feneri", glow=True))
    assert len(g100) == 100 and len(g1000) == 1000, (len(g100), len(g1000))
    buyuk_karsilastirma("korsan-gemisi-10-100-1000", g10, g100, g1000, (
        "Bu videoda aynı korsan gemisi üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık gemi küçük bir gövde, bir direk ve bir yelkenden oluşurken 1.000 parçalık gemi kırmızı şeritli ahşap gövdesi, kamara pencereleri, iki direği, kocaman yelkenleri, korsan bayrağı ve hazine adasıyla bütün bir korsan macerasına dönüşüyor.",
        "In this video the same pirate ship is built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece ship is a small hull, a mast and a sail, while the 1,000-piece one becomes a whole pirate adventure with a wooden hull with a red stripe, cabin windows, two masts, huge sails, a pirate flag and a treasure island."),
        [C("A pirate ship. Ten, a hundred, a thousand.", "Bir korsan gemisi. On, yüz, bin.", at=0.15, dur=3),
         C("Ten bricks… a pirate raft.", "On parça… bir korsan salı.", groupDone=0, dur=4),
         C("A hundred gets a real hull and sails.", "Yüz parçayla gerçek bir gövde ve yelkenler geliyor.", groupDone=1, dur=5),
         C("And a thousand? A ship and a treasure island.", "Peki bin? Bir gemi ve bir hazine adası.", at=20, dur=6),
         C("Which one would you sail?", "Sen hangisiyle denize açılırdın?", finale=1.2, dur=3.3)], lookY=8)


# ---------------------------------------------------------------- Uzun video yardımcısı (10 / 100 / 1.000)
def uzun_video(on, a10, a100, a1000, acik, shorts_slug, shorts_alt, alt, kapanis, lookY=8):
    s10, s100, s1000 = buyuk_karsilastirma(shorts_slug, a10, a100, a1000, acik, shorts_alt, lookY=lookY)
    ortak = {"description": {"tr": acik[0], "en": acik[1]}}
    for ad, g, n in ((f"{on}-10", a10, 10), (f"{on}-100", a100, 100), (f"{on}-1000", a1000, 1000)):
        yaz(ad, {
            "title": f"{n:,} BRICKS", "title_tr": f"{n:,} PARÇA".replace(",", "."),
            "doneText": "DONE!", "doneText_tr": "BİTTİ!",
            "baseplate": taban(g, 2),
            "camera": kamera(g), "cameraYatay": kamera(g, yatay=True),
            **ortak,
            "bricks": g,
            "captions": alt[n],
        })
    tepe = kutu(s1000)[4]
    yaz(f"{on}-karsilastirma-yatay", {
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
            C(kapanis[0][0], kapanis[0][1], at=0.15, dur=3),
            C("Same idea, very different results.", "Aynı fikir, bambaşka sonuçlar.", at=3.4, dur=4),
            C("Let's build all three, starting small.", "Üçünü de kuralım, küçükten başlayarak.", at=8, dur=5),
            C("Stay until the end — the big one lights up.", "Sona kadar kal — büyük olanın ışıkları yanacak.", at=14, dur=6),
            C(kapanis[1][0], kapanis[1][1], finale=0.6, dur=3.6),
            C("Tell me what I should build next!", "Sırada ne yapayım, yorumlarda söyle!", finale=4.3, dur=3.7),
        ],
    })


# ---------------------------------------------------------------- 16) Kar treni 10 / 100 / 1.000 (+ uzun video)
def tren_10():
    return [
        P("plate", -3, 0, 0, DGREY, "Rail 6×1", "Ray 6×1", w=6), P("plate", -3, 1, 0, DGREY, "Rail 6×1", "Ray 6×1", w=6),
        P("brick", -2, 0, 0.4, BLACK, "Chassis 4×2", "Şasi 4×2", w=4, d=2), P("brick", -2, 0, 1.6, NAVY, "Cab 2×2", "Kabin 2×2", w=2, d=2),
        P("brick", 0, 0, 1.6, CANDY, "Boiler 2×2", "Kazan 2×2", w=2, d=2), P("plate", -2, 0, 2.8, BLACK, "Cab roof 2×2", "Kabin çatısı 2×2", w=2, d=2),
        P("round-brick", 1, 0, 2.8, BLACK, "Chimney", "Baca"), P("plate", 2, 0, 0.4, WHITE, "Snow plow 1×2", "Kar küreği 1×2", d=2),
        P("round-plate", 2, 1, 1.6, GOLD, "Headlamp", "Far", glow=True),
        P("round-plate", 1, 0, 4.0, WHITE, "Steam puff", "Buhar bulutu", glow=True),
    ]


def vagon(b, x, z, renk, en, tr, uzun=4):
    b += [P("plate", x, z, 0.4, BLACK, f"Wagon chassis {uzun}×2", f"Vagon şasisi {uzun}×2", w=uzun, d=2),
          P("brick", x, z, 0.8, renk, f"{en} {uzun}×2", f"{tr} {uzun}×2", w=uzun, d=2),
          P("plate", x, z, 2.0, WHITE, f"Wagon snow {uzun}×2", f"Vagon karı {uzun}×2", w=uzun, d=2)]


def tren_100():
    pal = {"C": parca(BLACK, "Chassis", "Şasi"), "B": parca(CANDY, "Boiler", "Kazan"), "K": parca(NAVY, "Cab", "Kabin"),
           "R": parca(GOLD, "Gold trim", "Altın süs"), "P": parca(WHITE, "Snow plow", "Kar küreği"), "F": parca(BLACK, "Chimney", "Baca"),
           "N": parca(GOLD, "Cab window", "Kabin camı", glow=True, tek=True)}
    v = ascii_voksel([
        ("p", ["CCCCCCC", "CCCCCCC"], "x"),
        ("b", ["KKBBBBP", "KKBBBBP"], "x"),
        ("b", ["NKBBBB.", "KNBBBB."], "x"),
        ("p", ["RRRRRR.", "RRRRRR."], "x"),
        ("b", ["KK...F.", "KK....."], "x"),
        ("p", ["CC.....", "CC....."], "x"),
    ], pal)
    for L in range(len(v["y"])):
        v["y"][L] = round(v["y"][L] + 0.4, 2)
    ek = []
    for x in range(-12, 12, 4):
        ek += [P("plate", x, -1, 0, DGREY, "Rail 4×1", "Ray 4×1", w=4), P("plate", x, 1, 0, DGREY, "Rail 4×1", "Ray 4×1", w=4)]
    vagon(ek, -9, -1, "#2a9d8f", "Wagon", "Vagon"); vagon(ek, -14 + 0, -1, GOLD, "Wagon", "Vagon")
    ek[-3]["x"] = -14 + 0
    vagon(ek, -19, -1, PURPLE, "Wagon", "Vagon")
    for x, z in ((-6, 4), (5, -4), (-14, 4), (9, 4)):
        agac(ek, x, z, 3 if x in (-14, 9) else 2)
    son = P("round-plate", 2, 0, 6.4, WHITE, "Steam puff", "Buhar bulutu", glow=True)
    son["x"] = 2; son["z"] = -1
    return birlestir(v, 100, ek, son, maxl=4)


def tren_1000():
    # büyük lokomotif + 3 vagon + istasyon peronu + ağaçlar
    hucre = {}
    s = 2
    pal = {k: parca(*v) for k, v in {"C": (BLACK, "Chassis", "Şasi"), "B": (CANDY, "Boiler", "Kazan"), "K": (NAVY, "Cab", "Kabin"),
                                     "R": (GOLD, "Gold trim", "Altın süs"), "P": (WHITE, "Snow plow", "Kar küreği"), "F": (BLACK, "Chimney", "Baca"),
                                     "W": (DGREY, "Wheel", "Tekerlek")}.items()}
    pen = parca(GOLD, "Cab window", "Kabin camı", glow=True, tek=True)
    Lx, Dz = 18, 6
    nL = 9
    for L in range(nL):
        for i in range(Lx):
            for j in range(Dz):
                p = None
                if L == 0:
                    p = pal["W"] if (i % 3 != 2 and j in (0, Dz - 1)) else None
                elif L == 1:
                    p = pal["C"]
                elif L <= 5:
                    if i < 5:
                        if i in (0, 4) or j in (0, Dz - 1):
                            p = pen if (L in (3, 4) and j in (0, Dz - 1) and 1 <= i <= 3) else pal["K"]
                    elif i < Lx - 2:
                        r = math.hypot(j - (Dz - 1) / 2, L - 3.2)
                        if r <= 2.9:
                            p = pal["R"] if (i % 4 == 0 and r > 2.2) else pal["B"]
                    else:
                        if L <= 3 and abs(j - (Dz - 1) / 2) <= (Dz / 2) * (1 - (i - (Lx - 2)) * 0.3):
                            p = pal["P"]
                elif L == 6:
                    if i < 5:
                        p = pal["C"]
                    elif Lx - 6 <= i <= Lx - 5 and 2 <= j <= 3:
                        p = pal["F"]
                elif L in (7, 8):
                    if Lx - 6 <= i <= Lx - 5 and 2 <= j <= 3:
                        p = pal["F"]
                if p:
                    hucre[(L, i + 20, j)] = p
    # vagonlar: şasi, 3 sıra gövde (ön yüzde ışıklı pencereler), karlı çatı
    for k, c in enumerate(("#2a9d8f", GOLD, PURPLE)):
        vg = parca(c, "Wagon body", "Vagon gövdesi"); vs = parca(BLACK, "Wagon chassis", "Vagon şasisi")
        vc = parca(WHITE, "Wagon roof", "Vagon çatısı"); vp = parca(GOLD, "Wagon window", "Vagon penceresi", glow=True, tek=True)
        i0 = 14 - 7 * k
        for i in range(i0, i0 + 6):
            for j in range(Dz):
                if j in (0, Dz - 1) and i in (i0, i0 + 1, i0 + 4, i0 + 5):
                    hucre[(0, i, j)] = pal["W"]
                hucre[(1, i, j)] = vs
                for L in (2, 3, 4):
                    hucre[(L, i, j)] = vp if (L == 3 and j in (0, Dz - 1) and i in (i0 + 1, i0 + 4)) else vg
                hucre[(5, i, j)] = vc
    v = {"hucre": hucre, "tip": ["b"] * nL, "y": [round(0.4 + 1.2 * L, 2) for L in range(nL)], "yon": [None] * nL, "ox": -18, "oz": -3}
    ek = []
    for x in range(-24, 24, 4):
        ek += [P("plate", x, -3, 0, DGREY, "Rail 4×1", "Ray 4×1", w=4), P("plate", x, 2, 0, DGREY, "Rail 4×1", "Ray 4×1", w=4)]
    for x in range(-20, 20, 4):
        ek.append(P("plate", x, 5, 0, STEEL, "Platform 4×3", "Peron 4×3", w=4, d=3))
    for x in (-16, -6, 4, 14):
        lamba(ek, x, 7)
    for x, z in ((-22, -10), (-12, -11), (0, -10), (12, -11), (21, -9), (-22, 10), (20, 10)):
        agac(ek, x, z, 3)
    for k, x in enumerate((-13, -9, -1, 7, 10)):
        ek += [P("brick", x, 6, 0.4, (CANDY, BLUE, GREEN, PURPLE, ORANGE)[k], "Passenger 1×1", "Yolcu 1×1"),
               P("round-brick", x, 6, 1.6, SKIN, "Passenger head", "Yolcu kafası")]
    son = P("round-plate", 2 + Lx - 6, -1, round(0.4 + 1.2 * nL + 0.4, 2), WHITE, "Steam cloud", "Buhar bulutu", glow=True)
    son["x"] = 2 + Lx - 6 - 0
    return birlestir(v, 1000, ek, son, maxl=4)


def kar_treni():
    a10, a100, a1000 = tren_10(), tren_100(), tren_1000()
    acik = ("Bu videoda aynı kar treni üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık tren rayların üstünde minik bir lokomotiften oluşurken 1.000 parçalık tren kırmızı kazanlı dev lokomotifi, ışıklı kabin camları, kar küreği, rengârenk üç vagonu, peronu, lambaları, yolcuları ve çam ağaçlarıyla karlı bir istasyona dönüşüyor.",
            "In this video the same snow train is built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece train is a tiny engine on the tracks, while the 1,000-piece one becomes a snowy station with a giant engine with a red boiler, glowing cab windows, a snow plow, three colorful wagons, a platform, lamps, passengers and pine trees.")
    uzun_video("tren", a10, a100, a1000, acik, "kar-treni-10-100-1000", [
        C("A snow train. Ten, a hundred, a thousand.", "Bir kar treni. On, yüz, bin.", at=0.15, dur=3),
        C("Ten bricks… a toy train.", "On parça… oyuncak bir tren.", groupDone=0, dur=4),
        C("A hundred gets wagons and a plow.", "Yüz parçayla vagonlar ve kar küreği geliyor.", groupDone=1, dur=5),
        C("And a thousand? A whole snowy station.", "Peki bin? Koca bir karlı istasyon.", at=20, dur=6),
        C("Watch the full build on my channel.", "Tam yapımı kanalımda izle.", finale=1.2, dur=3.3)],
        {10: [C("Ten bricks. Rails, an engine… and a puff of steam.", "On parça. Raylar, bir lokomotif… ve bir buhar bulutu.", brick=1, dur=5),
              C("The smallest snow train ever.", "Gelmiş geçmiş en küçük kar treni.", finale=0.4, dur=3)],
         100: [C("A hundred bricks. Now we get a real engine.", "Yüz parça. Artık gerçek bir lokomotif var.", brick=1, dur=6),
               C("Rails for the journey.", "Yolculuk için raylar.", brick=ilk(a100, "Rail"), dur=4),
               C("Two wagons behind it.", "Arkasında iki vagon.", brick=ilk(a100, "Wagon"), dur=4),
               C("And the steam goes up last.", "Ve buhar en son yükseliyor.", finale=0.4, dur=4)],
         1000: [C("And now… a thousand bricks. All aboard!", "Ve şimdi… bin parça. Herkes trene!", brick=1, dur=6),
                C("Rails first, a long track through the snow.", "Önce raylar, karın içinden uzun bir hat.", brick=2, dur=5),
                C("The engine's wheels and chassis.", "Lokomotifin tekerlekleri ve şasisi.", brick=ilk(a1000, "Wheel"), dur=5),
                C("Halfway there. Five hundred bricks in.", "Yolun yarısındayız. Beş yüz parça oldu.", brick=500, dur=5),
                C("Three wagons, three colors.", "Üç vagon, üç renk.", brick=ilk(a1000, "Wagon body"), dur=5),
                C("Passengers are waiting on the platform.", "Yolcular perende bekliyor.", brick=ilk(a1000, "Passenger"), dur=5),
                C("Last brick… the steam cloud. And now — the lights.", "Son parça… buhar bulutu. Ve şimdi — ışıklar.", brick=1000, dur=5)]},
        (("A snow train, three ways. Ten bricks, a hundred, and a thousand.", "Bir kar treni, üç farklı şekilde. On parça, yüz ve bin."),
         ("Ten, a hundred, a thousand. Which train would you ride?", "On, yüz, bin. Sen hangi trene binerdin?")))


# ---------------------------------------------------------------- 17) Dağ kulübesi 10 / 100 / 1.000 (+ uzun video)
def kulube_10():
    return [
        P("plate", -2, -2, 0, "#8b5a2b", "Floor 4×4", "Zemin 4×4", w=4, d=4),
        P("brick", -2, -2, 0.4, "#8b5a2b", "Log wall 4×1", "Kütük duvar 4×1", w=4),
        P("brick", -2, -1, 0.4, "#8b5a2b", "Log wall 1×3", "Kütük duvar 1×3", d=3),
        P("brick", 1, -1, 0.4, "#8b5a2b", "Log wall 1×3", "Kütük duvar 1×3", d=3),
        P("brick", -1, 1, 0.4, DWOOD, "Door 2×1", "Kapı 2×1", w=2),
        P("plate", -2, -2, 1.6, "#6d2e46", "Roof 4×4", "Çatı 4×4", w=4, d=4),
        P("plate", -2, -2, 2.0, WHITE, "Roof snow 4×4", "Çatı karı 4×4", w=4, d=4),
        P("brick", 1, -2, 2.4, "#7d2e1f", "Chimney 1×1", "Baca 1×1"),
        P("round-plate", 2, 2, 0, DGREEN, "Bush", "Çalı"),
        P("round-plate", 1, -2, 3.6, WHITE, "Chimney smoke", "Baca dumanı", glow=True),
    ]


def kulube_100():
    v = kulube_govde(6, 5, 3, 4, "#8b5a2b", "#5a3418", "#6d2e46")
    ek = []
    agac(ek, -6, -4, 2); agac(ek, 5, -4, 2)
    ek += [P("brick", 4, 3, 0, BROWN, "Firewood 2×1", "Odun 2×1", w=2), P("plate", -1, 4, 0, WOOD, "Porch 2×2", "Veranda 2×2", w=2, d=2)]
    son = P("round-plate", 1, -1, round(v["tepe"], 2), WHITE, "Chimney smoke", "Baca dumanı", glow=True)
    return birlestir(v, 100, ek, son, maxl=4)


def kulube_1000():
    v = kulube_govde(18, 12, 8, 8, "#8b5a2b", "#5a3418", "#6d2e46")
    ek = []
    for x, z in ((-14, -10), (13, -10), (-15, 2), (14, 2), (-13, 11), (12, 12), (0, -12)):
        agac(ek, x, z, 3)
    for x in (-5, 4):
        lamba(ek, x, 10)
    for x in range(-6, 6, 4):
        for z in (7, 9):
            ek.append(P("plate", x, z, 0, WOOD, "Porch 4×2", "Veranda 4×2", w=4, d=2))
    for k in range(3):
        ek += [P("brick", 9, 7 + k, 0, BROWN, "Firewood 2×1", "Odun 2×1", w=2), P("brick", 9, 7 + k, 1.2, DWOOD, "Firewood 2×1", "Odun 2×1", w=2)]
    ek += [P("brick", -10, 8, 0, WOOD, "Bench 3×1", "Bank 3×1", w=3), P("round-brick", -12, 9, 0, WHITE, "Snowman", "Kardan adam"),
           P("round-brick", -12, 9, 1.2, WHITE, "Snowman", "Kardan adam"), P("round-plate", -12, 9, 2.4, BLACK, "Snowman hat", "Kardan adam şapkası"),
           P("brick", 6, 10, 0, CANDY, "Sled 3×1", "Kızak 3×1", w=3)]
    for z in range(11, 14):
        ek.append(P("plate", -1, z, 0, GREY, "Path stone 2×1", "Yol taşı 2×1", w=2))
    son = P("round-brick", 4, -2, round(v["tepe"] - 1.2, 2), "#7d2e1f", "Chimney", "Baca")
    ek.append(son)
    son2 = P("round-plate", 4, -2, round(v["tepe"], 2), WHITE, "Chimney smoke", "Baca dumanı", glow=True)
    return birlestir(v, 1000, ek, son2, maxl=4)


def dag_kulubesi():
    a10, a100, a1000 = kulube_10(), kulube_100(), kulube_1000()
    acik = ("Bu videoda aynı dağ kulübesi üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık kulübe dört duvar, bir kapı ve karlı bir çatıdan oluşurken 1.000 parçalık kulübe kütük duvarları, ışıklı pencereleri, karlı bordo çatısı, geniş verandası, odun yığınları, kardan adamı, kızağı, lambaları ve çam ormanıyla sıcacık bir dağ evine dönüşüyor.",
            "In this video the same mountain cabin is built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece cabin is four walls, a door and a snowy roof, while the 1,000-piece one becomes a cozy mountain home with log walls, glowing windows, a snowy burgundy roof, a wide porch, piles of firewood, a snowman, a sled, lamps and a pine forest.")
    uzun_video("kulube", a10, a100, a1000, acik, "dag-kulubesi-10-100-1000", [
        C("A mountain cabin. Ten, a hundred, a thousand.", "Bir dağ kulübesi. On, yüz, bin.", at=0.15, dur=3),
        C("Ten bricks… cozy, but tiny.", "On parça… sıcacık ama minicik.", groupDone=0, dur=4),
        C("A hundred gets windows and firewood.", "Yüz parçayla pencereler ve odun geliyor.", groupDone=1, dur=5),
        C("And a thousand? A whole winter home.", "Peki bin? Koca bir kış evi.", at=20, dur=6),
        C("Watch the full build on my channel.", "Tam yapımı kanalımda izle.", finale=1.2, dur=3.3)],
        {10: [C("Ten bricks. Four walls, a roof… and a chimney.", "On parça. Dört duvar, bir çatı… ve bir baca.", brick=1, dur=5),
              C("The coziest tiny cabin.", "En sıcak minik kulübe.", finale=0.4, dur=3)],
         100: [C("A hundred bricks. Now we get real log walls.", "Yüz parça. Artık gerçek kütük duvarlar var.", brick=1, dur=6),
               C("Glowing windows for long winter nights.", "Uzun kış geceleri için ışıklı pencereler.", brick=ilk(a100, "Window"), dur=4),
               C("A snowy roof.", "Karlı bir çatı.", brick=ilk(a100, "Roof"), dur=4),
               C("And the smoke goes up last.", "Ve duman en son yükseliyor.", finale=0.4, dur=4)],
         1000: [C("And now… a thousand bricks. Let's build the real thing.", "Ve şimdi… bin parça. Gerçeğini yapalım.", brick=1, dur=6),
                C("A big wooden floor first.", "Önce kocaman ahşap bir zemin.", brick=2, dur=4),
                C("Seven rows of log walls.", "Yedi sıra kütük duvar.", brick=ilk(a1000, "Log wall"), dur=6),
                C("Halfway there. Five hundred bricks in.", "Yolun yarısındayız. Beş yüz parça oldu.", brick=500, dur=5),
                C("Now the roof, row by row.", "Şimdi çatı, sıra sıra.", brick=ilk(a1000, "Roof"), dur=5),
                C("A porch, firewood, a snowman and a sled.", "Bir veranda, odunlar, bir kardan adam ve bir kızak.", brick=ilk(a1000, "Porch"), dur=6),
                C("Last brick… smoke from the chimney. And now — the lights.", "Son parça… bacadan duman. Ve şimdi — ışıklar.", brick=1000, dur=5)]},
        (("A mountain cabin, three ways. Ten bricks, a hundred, and a thousand.", "Bir dağ kulübesi, üç farklı şekilde. On parça, yüz ve bin."),
         ("Ten, a hundred, a thousand. Which one would you spend the winter in?", "On, yüz, bin. Kışı hangisinde geçirirdin?")))


MODELLER = {
    "yaris-arabasi-30": yaris_arabasi, "robot-25": robot, "astronot-20": astronot, "ejderha-40": ejderha, "t-rex-45": trex,
    "yel-degirmeni-35": yel_degirmeni, "kale-kulesi-47": kale_kulesi, "itfaiye-57": itfaiye, "fener-15": fener_lamba,
    "tahmin-tren-istasyonu": tren_istasyonu, "tahmin-uzay-istasyonu": uzay_istasyonu, "tahmin-veranda": veranda,
    "agac-5-50-500": agac_karsilastir, "bonsai-5-50-500": bonsai, "roket-10-100-1000": roket,
    "korsan-gemisi-10-100-1000": korsan_gemisi, "tren": kar_treni, "kulube": dag_kulubesi,
}

if __name__ == "__main__":
    for s in sys.argv[1:] or list(MODELLER):
        print("…", s, flush=True)
        MODELLER[s]()
