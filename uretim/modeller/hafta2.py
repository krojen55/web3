"""BRIXFORGE — 2. hafta modelleri (28 Aralık 2026 – 3 Ocak 2027, Yılbaşı).

Kullanım:  python3 modeller/hafta2.py            (hepsi)
           python3 modeller/hafta2.py kakao-kupa-25
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from olustur import P, yaz, C, agac, lamba, WHITE, SNOW, BROWN, DARK, TAN, RED, GOLD, GREEN, DGREEN, BLUE, BLACK, ORANGE
from hafta1 import (parca, ascii_voksel, ayarla, birlestir, kaydir, kutu, kamera, taban, tekli, sekil_voksel, uydur,
                    SKIN, PINK, GREY, DGREY, ICE, WOOD, DWOOD, CANDY)

PURPLE, TEAL, SILVER, NAVY, CREAM, COCOA = "#8338ec", "#2ec4b6", "#c0c7d0", "#1d3557", "#fff3d6", "#6f4518"
FOX, FOXD = "#e76f51", "#9c3d22"


def ilk(b, ad):
    return next(k for k, p in enumerate(b) if p["name"].startswith(ad)) + 1


def sirala(*gs):
    for g in gs:
        g.sort(key=lambda p: (round(p["y"], 2), p["z"], p["x"]))


# ---------------------------------------------------------------- 1) Sıcak kakao kupası (25)
def kakao():
    pal = {"M": parca(RED, "Mug", "Kupa"), "W": parca(WHITE, "Mug stripe", "Kupa şeridi"),
           "C": parca(COCOA, "Hot cocoa", "Sıcak kakao"), "H": parca(RED, "Handle", "Kulp"),
           "S": parca(WHITE, "Marshmallow", "Lokum şeker", tek=True)}
    v = ascii_voksel([
        ("p", [".MMMM.", ".MMMM.", ".MMMM.", ".MMMM."]),
        ("b", [".MMMM.", ".M..M.", ".M..MH", ".MMMM."]),
        ("b", [".WWWW.", ".W..W.", ".W..W.", ".WWWW."]),
        ("b", [".MMMM.", ".MCCM.", ".MCCMH", ".MMMM."]),
        ("p", ["......", "..SS..", "...S..", "......"]),
    ], pal)
    son = P("round-plate", -0.5, -1, 4.0, WHITE, "Steam", "Buhar", glow=True)
    b = birlestir(v, 25, [], son)
    tekli("kakao-kupa-25", 25, "SADECE 25 PARÇA", b, (
        "Bu 25 parçalık model; kırmızı gövdesi, beyaz şeridi, yan tarafındaki kulpu ve içi sıcak kakaoyla dolu bir kış kupasını anlatıyor. Son parça olan buhar yerine oturduğunda kupa ışıl ışıl parlıyor ve üstündeki lokum şekerlerle soğuk bir kış gününe hazır hale geliyor.",
        "This 25-piece model shows a winter mug with a red body, a white stripe, a handle on the side and hot cocoa inside. When the steam, the very last piece, is added, the mug starts to glow and it's ready for a cold winter day with marshmallows on top."),
        [C("Hot cocoa. Twenty-five bricks.", "Sıcak kakao. Yirmi beş parça.", at=0.15),
         C("A red mug…", "Kırmızı bir kupa…", brick=1),
         C("…a handle, so you don't burn your hands…", "…elin yanmasın diye bir kulp…", brick=ilk(b, "Handle"), dur=4),
         C("…and the best part: marshmallows.", "…ve en güzel kısım: lokum şekerler.", brick=ilk(b, "Marshmallow"), dur=4),
         C("Perfect for a snowy day.", "Karlı bir gün için mükemmel.", finale=2.2)])


# ---------------------------------------------------------------- 2) Buz pateni (30'un altında → 28)
def paten():
    pal = {"B": parca(SILVER, "Blade", "Bıçak"), "S": parca(DGREY, "Sole", "Taban"),
           "W": parca(WHITE, "Boot", "Bot"), "L": parca(CANDY, "Laces", "Bağcık"),
           "T": parca(WHITE, "Toe cap", "Burun")}
    v = ascii_voksel([
        ("p", ["BBBBBBBB", "........"], "x"),
        ("p", [".SSSSSS.", ".SSSSSS."], "x"),
        ("b", [".WWWWWW.", ".WWWWWW."], "x"),
        ("b", [".WWWW...", ".WWLL..."], "x"),
        ("b", [".WWW....", ".WLL...."], "x"),
        ("b", [".WWW....", ".WWW...."], "x"),
    ], pal)
    ekler = [P("round-plate", -3, 0, round(v["tepe"], 2), CANDY, "Pompom", "Ponpon")]
    son = P("round-plate", -3, -1, round(v["tepe"], 2), ICE, "Ice sparkle", "Buz pırıltısı", glow=True)
    b = birlestir(v, 28, ekler, son)
    tekli("paten-28", 28, "30 PARÇANIN ALTINDA?", b, (
        "Bu 28 parçalık model; gümüş bıçağı, koyu tabanı, beyaz botu ve kırmızı bağcıklarıyla bir buz patenini anlatıyor. Son parça olan buz pırıltısı yerine oturduğunda paten parlıyor ve 30 parçanın altında, iki parça eksikle tamamlanıyor.",
        "This 28-piece model shows an ice skate with a silver blade, a dark sole, a white boot and red laces. When the ice sparkle, the very last piece, is added, the skate starts to shine and it's finished under 30 pieces, with two to spare."),
        [C("Ice skates. Under thirty bricks. Can I do it?", "Buz pateni. Otuz parçanın altında. Yapabilir miyim?", at=0.15, dur=3),
         C("The blade comes first…", "Önce bıçak…", brick=1),
         C("…a white boot…", "…beyaz bir bot…", brick=ilk(b, "Boot")),
         C("…red laces. Almost there…", "…kırmızı bağcıklar. Az kaldı…", brick=ilk(b, "Laces"), dur=4),
         C("Twenty-eight. Two to spare!", "Yirmi sekiz. İki parça arttı!", finale=2.1, dur=2.9)],
        done=("MADE IT!", "BAŞARDIK!"), ekstra={"title": "UNDER 30 BRICKS?", "counterMax": 30, "counterColors": True})


# ---------------------------------------------------------------- 3) Kayakçı / snowboardcu (30)
def snowboardcu():
    pal = {"D": parca(PURPLE, "Snowboard", "Snowboard"), "K": parca(BLACK, "Boot", "Bot"),
           "P": parca(NAVY, "Snow pants", "Kar pantolonu"), "J": parca(ORANGE, "Jacket", "Mont"),
           "A": parca(ORANGE, "Arm", "Kol"), "G": parca(BLACK, "Glove", "Eldiven", tek=True),
           "F": parca(SKIN, "Face", "Yüz"), "O": parca(TEAL, "Goggles", "Kayak gözlüğü", glow=True),
           "H": parca(CANDY, "Beanie", "Bere")}
    v = ascii_voksel([
        ("p", ["DDDDDDDD", "DDDDDDDD"], "x"),
        ("b", ["..K..K..", "..K..K.."], "x"),
        ("b", ["..PPPP..", "..PPPP.."], "x"),
        ("b", ["..PPPP..", "..PPPP.."], "x"),
        ("b", ["GAJJJJAG", ".AJJJJA."], "x"),
        ("b", ["..JJJJ..", "..JJJJ.."], "x"),
        ("b", ["...FF...", "...OO..."], "x"),
        ("b", ["...HH...", "...HH..."], "x"),
    ], pal)
    son = P("round-plate", -0.5, -0.5, round(v["tepe"], 2), WHITE, "Beanie pompom", "Bere ponponu", glow=True)
    son["x"] = -1; son["z"] = -1
    b = birlestir(v, 30, [], son)
    tekli("snowboardcu-30", 30, "SADECE 30 PARÇA", b, (
        "Bu 30 parçalık model; mor snowboard'u, lacivert kar pantolonu, turuncu montu, kayak gözlüğü ve kırmızı beresiyle pistten inmeye hazır bir snowboardcuyu anlatıyor. Son parça olan bere ponponu takıldığında gözlükleri parlıyor ve snowboardcu yokuştan aşağı kaymaya hazır hale geliyor.",
        "This 30-piece model shows a snowboarder ready to hit the slopes, with a purple snowboard, navy snow pants, an orange jacket, goggles and a red beanie. When the pompom on the beanie, the very last piece, is added, the goggles light up and the snowboarder is ready to ride down the hill."),
        [C("A snowboarder. Thirty bricks.", "Bir snowboardcu. Otuz parça.", at=0.15),
         C("The board first…", "Önce snowboard…", brick=1),
         C("…a warm orange jacket…", "…sıcacık turuncu bir mont…", brick=ilk(b, "Jacket")),
         C("…and goggles for the snow.", "…ve kar için kayak gözlüğü.", brick=ilk(b, "Goggles"), dur=4),
         C("Ready to drop in!", "Yokuşa hazır!", finale=2.2)])


# ---------------------------------------------------------------- 4) Konfeti patlatıcı (15)
def konfeti_patlatici():
    b = [
        P("brick", 0, 0, 0, GOLD, "Popper base 1×1", "Patlatıcı tabanı 1×1"),
        P("plate", -1, -1, 1.2, GOLD, "Popper ring 3×3", "Patlatıcı halkası 3×3", w=3, d=3),
        P("brick", -1, -1, 1.6, PURPLE, "Popper tube 3×3", "Patlatıcı borusu 3×3", w=3, d=3),
        P("brick", -1, -1, 2.8, PINK, "Popper tube 3×3", "Patlatıcı borusu 3×3", w=3, d=3),
        P("brick", -1, -1, 4.0, PURPLE, "Popper tube 3×3", "Patlatıcı borusu 3×3", w=3, d=3),
        P("plate", -1, -1, 5.2, GOLD, "Popper rim 3×3", "Patlatıcı ağzı 3×3", w=3, d=3),
        P("plate", 0, 2, 0, CANDY, "Pull string 1×1", "Çekme ipi 1×1"),
        P("plate", 0, 3, 0, CANDY, "Pull tab 1×1", "Çekme halkası 1×1"),
    ]
    renk = (CANDY, GOLD, BLUE, GREEN, PINK, TEAL)
    yer = ((-2, -1, 6.4), (1, -2, 7.2), (-1, 1, 8.0), (2, 1, 8.8), (0, -2, 9.6), (-2, 2, 10.4))
    for k, (x, z, y) in enumerate(yer):
        b.append(P("round-plate", x, z, y, renk[k], "Confetti", "Konfeti", glow=True))
    b.append(P("star", -0.5, -0.5, 11.4, GOLD, "Party star", "Parti yıldızı", glow=True))
    b[-1]["x"] = 0; b[-1]["z"] = 0
    assert len(b) == 15, len(b)
    tekli("konfeti-patlatici-15", 15, "SADECE 15 PARÇA", b, (
        "Bu 15 parçalık model; altın tabanı, mor ve pembe çizgili gövdesi, kırmızı çekme ipi ve havaya fırlayan rengârenk konfetileriyle bir yılbaşı konfeti patlatıcısını anlatıyor. Son parça olan parti yıldızı en tepeye çıktığında bütün konfetiler parlıyor ve yeni yıl kutlaması başlıyor.",
        "This 15-piece model shows a New Year's party popper with a gold base, a purple and pink striped tube, a red pull string and colorful confetti flying into the air. When the party star, the very last piece, reaches the top, all the confetti lights up and the New Year's party begins."),
        [C("A party popper. Only fifteen bricks.", "Bir konfeti patlatıcı. Sadece on beş parça.", at=0.15),
         C("Stripes first…", "Önce çizgiler…", brick=2),
         C("…pull the string…", "…ipi çek…", brick=7),
         C("…and POP!", "…ve PAT!", brick=9, dur=4),
         C("Happy New Year!", "Mutlu yıllar!", finale=2.2)])


# ---------------------------------------------------------------- 5) Havai fişek roketi (20)
def havai_fisek():
    b = [
        P("plate", -1, -1, 0, DGREY, "Launch pad 3×3", "Fırlatma rampası 3×3", w=3, d=3),
        P("round-brick", -1, -1, 0.4, BROWN, "Stick", "Çubuk"),
        P("brick", 0, 0, 0.4, RED, "Fin 1×1", "Kanatçık 1×1"),
        P("brick", 0, -1, 0.4 + 0.0, GOLD, "Rocket body 1×1", "Roket gövdesi 1×1"),
    ]
    b = [b[0], b[1]]
    gov = [(RED, "Rocket body", "Roket gövdesi"), (WHITE, "Rocket stripe", "Roket şeridi"), (RED, "Rocket body", "Roket gövdesi"),
           (WHITE, "Rocket stripe", "Roket şeridi"), (RED, "Rocket body", "Roket gövdesi")]
    b.append(P("plate", -1, -1, 0.4, GOLD, "Fins 2×2", "Kanatçıklar 2×2", w=2, d=2))
    b[1] = P("round-brick", -2, 0, 0.4, BROWN, "Stick", "Çubuk")
    for k, (c, en, tr) in enumerate(gov):
        b.append(P("brick", -1, -1, 0.8 + 1.2 * k, c, f"{en} 2×2", f"{tr} 2×2", w=2, d=2))
    b.append(P("round-brick", -2, 0, 1.6, BROWN, "Stick", "Çubuk"))
    b.append(P("round-brick", -2, 0, 2.8, BROWN, "Stick", "Çubuk"))
    tepe = 0.8 + 1.2 * 5
    b.append(P("plate", -1, -1, tepe, GOLD, "Nose ring 2×2", "Burun halkası 2×2", w=2, d=2))
    b.append(P("round-brick", -0.5, -0.5, tepe + 0.4, RED, "Nose cone", "Burun konisi"))
    renk = (GOLD, PINK, TEAL, GREEN, BLUE, CANDY, PURPLE)
    yer = ((-4, -2, 11.4), (3, -1, 12.2), (-3, 3, 13.0), (2, 3, 13.8), (0, -4, 14.6), (4, 2, 15.4), (-4, 0, 16.2))
    for k, (x, z, y) in enumerate(yer):
        b.append(P("round-plate", x, z, y, renk[k], "Spark", "Kıvılcım", glow=True))
    b.append(P("star", -0.5, -0.5, 17.2, GOLD, "Firework burst", "Havai fişek patlaması", glow=True))
    assert len(b) == 20, len(b)
    tekli("havai-fisek-20", 20, "SADECE 20 PARÇA", b, (
        "Bu 20 parçalık model; fırlatma rampası, ahşap çubuğu, kırmızı-beyaz çizgili gövdesi ve altın kanatçıklarıyla bir yılbaşı havai fişek roketini anlatıyor. Son parça olan patlama gökyüzüne çıktığında bütün kıvılcımlar parlıyor ve yeni yıl rengârenk başlıyor.",
        "This 20-piece model shows a New Year's firework rocket with a launch pad, a wooden stick, a red and white striped body and golden fins. When the burst, the very last piece, reaches the sky, all the sparks light up and the New Year starts in full color."),
        [C("A firework. Twenty bricks.", "Bir havai fişek. Yirmi parça.", at=0.15),
         C("Launch pad first…", "Önce fırlatma rampası…", brick=1),
         C("…red and white stripes…", "…kırmızı-beyaz çizgiler…", brick=4),
         C("Three… two… one…", "Üç… iki… bir…", brick=13, dur=4),
         C("Happy New Year!", "Mutlu yıllar!", finale=2.2)], kat=0.95)


# ---------------------------------------------------------------- 6) 2027 rakamları (100)
RAKAM = {
    "2": ["XXXXX", "....X", "....X", "XXXXX", "X....", "X....", "XXXXX"],
    "0": ["XXXXX", "X...X", "X...X", "X...X", "X...X", "X...X", "XXXXX"],
    "7": ["XXXXX", "....X", "...X.", "..X..", "..X..", "..X..", "..X.."],
}


def yil_2027():
    renkler = {"2": (CANDY, "Number 2", "2 rakamı"), "0": (GOLD, "Number 0", "0 rakamı"), "7": (BLUE, "Number 7", "7 rakamı")}
    pals = [parca(c, en, tr) for c, en, tr in (renkler["2"], renkler["0"], (TEAL, "Number 2", "2 rakamı"), renkler["7"])]
    taban_p = parca(DGREY, "Stand", "Kaide")
    katmanlar = []
    # taban: 2 sıra derinlik, 23 genişlik
    katmanlar.append(("p", ["X" * 23, "X" * 23, "X" * 23], "x"))
    for satir in range(7):
        sat = ""
        for k, r in enumerate("2027"):
            sat += RAKAM[r][6 - satir].replace("X", "0123"[k]) + "."
        sat = sat[:-1]
        katmanlar.append(("b", [sat.replace(".", "."), sat], "x"))
    pal = {"X": taban_p, "0": pals[0], "1": pals[1], "2": pals[2], "3": pals[3]}
    katmanlar = [(t, [r if r else r for r in rs], *yon) for t, rs, *yon in katmanlar]
    # rakamlar 2 sıra derinlikte; tabanın orta iki sırasına otursun
    duz = [katmanlar[0]] + [(t, ["." * 23, rs[0], rs[1]], *yon) for t, rs, *yon in katmanlar[1:]]
    v = ascii_voksel(duz, pal)
    son = P("star", -0.5, 0, round(v["tepe"], 2) + 0.4, GOLD, "New Year star", "Yılbaşı yıldızı", glow=True)
    b = birlestir(v, 100, [], son, maxl=4)
    tekli("yil-2027-100", 100, "4 RAKAM · 100 PARÇA", b, (
        "Bu 100 parçalık modelde 2027 yılı; gri bir kaidenin üstünde kırmızı, altın, turkuaz ve mavi renkli dört büyük rakamla tuğla tuğla yazılıyor. Son parça olan yılbaşı yıldızı en tepeye oturduğunda rakamlar parlıyor ve yeni yıla geri sayım bitiyor.",
        "In this 100-piece model the year 2027 is built brick by brick with four big numbers in red, gold, teal and blue on a grey stand. When the New Year star, the very last piece, lands on top, the numbers light up and the countdown to the new year is over."),
        [C("2027. Four numbers, one hundred bricks.", "2027. Dört rakam, yüz parça.", at=0.15, dur=3),
         C("Row by row, all four at once…", "Sıra sıra, dördü birden…", brick=ilk(b, "Number"), dur=4),
         C("Halfway there. Can you read it yet?", "Yarısı bitti. Okuyabiliyor musun?", brick=50, dur=4),
         C("Last row…", "Son sıra…", brick=88, dur=2),
         C("Welcome, 2027!", "Hoş geldin, 2027!", finale=2.2)],
        done=("HAPPY 2027!", "MUTLU YILLAR!"), ekstra={"title": "2027 IN 100 BRICKS",
                                                      "camera": {**kamera(b, 1.05, bak=0.05), "mode": "sway", "swayDeg": 14},
                                                      "beatsPerBrick": 0.5})
    # rakamların ışığı finalde yansın
    return b


# ---------------------------------------------------------------- 7) Konfeti topu (25)
def konfeti_topu():
    pal = {"W": parca(DWOOD, "Wheel", "Tekerlek"), "C": parca(WOOD, "Cart", "Araba"),
           "B": parca(PURPLE, "Cannon barrel", "Top namlusu"), "R": parca(GOLD, "Gold band", "Altın bant")}
    v = ascii_voksel([
        ("b", ["W....W", "......", "W....W"], "x"),
        ("p", ["CCCCCC", "CCCCCC", "CCCCCC"], "x"),
        ("b", [".BBBB.", ".BBBB.", ".BBBB."], "x"),
        ("p", ["..RR..", "..RR..", "..RR.."], "x"),
        ("b", ["..BBBB", "..BBBB", "..BBBB"], "x"),
    ], pal)
    renk = (CANDY, GOLD, BLUE, GREEN, PINK, TEAL)
    ekler = []
    yer = ((4, -2, 7.4), (6, 0, 8.4), (5, 2, 9.4), (7, -1, 10.4))
    for k, (x, z, y) in enumerate(yer):
        ekler.append(P("round-plate", x, z, y, renk[k], "Confetti", "Konfeti", glow=True))
    son = P("star", 6, 0, 11.6, GOLD, "Confetti burst", "Konfeti patlaması", glow=True)
    b = birlestir(v, 25, ekler, son, sirala=False)
    sirala_ = sorted(b[:-1 - len(ekler)], key=lambda p: (round(p["y"], 2), p["z"], p["x"]))
    b = sirala_ + ekler + [son]
    tekli("konfeti-topu-25", 25, "SADECE 25 PARÇA", b, (
        "Bu 25 parçalık model; ahşap tekerlekleri, ahşap arabası, altın bantlı mor namlusu ve gökyüzüne saçılan konfetileriyle bir yılbaşı konfeti topunu anlatıyor. Son parça olan konfeti patlaması havaya çıktığında bütün konfetiler parlıyor ve parti başlıyor.",
        "This 25-piece model shows a New Year's confetti cannon with wooden wheels, a wooden cart, a purple barrel with a gold band and confetti flying into the sky. When the confetti burst, the very last piece, goes up, all the confetti lights up and the party begins."),
        [C("A confetti cannon. Twenty-five bricks.", "Bir konfeti topu. Yirmi beş parça.", at=0.15),
         C("Wheels first…", "Önce tekerlekler…", brick=1),
         C("…a big purple barrel…", "…kocaman mor bir namlu…", brick=ilk(b, "Cannon"), dur=4),
         C("Ready… aim… FIRE!", "Hazır… nişan al… ATEŞ!", brick=ilk(b, "Confetti"), dur=4),
         C("Let's party!", "Parti başlasın!", finale=2.2)])


# ---------------------------------------------------------------- 8) Kar baykuşu (30)
def kar_baykusu():
    pal = {"L": parca(BROWN, "Branch", "Dal"), "T": parca(ORANGE, "Talon", "Pençe", tek=True),
           "W": parca(WHITE, "White feathers", "Beyaz tüy"), "S": parca("#d9dee5", "Speckled feathers", "Benekli tüy"),
           "E": parca(GOLD, "Eye", "Göz", glow=True, tek=True), "B": parca(DARK, "Beak", "Gaga", tek=True)}
    v = ascii_voksel([
        ("b", ["LLLLLL", "......", "......"], "x"),
        ("p", ["......", ".T..T.", "......"]),
        ("b", [".WWWW.", ".WWWW.", "..WW.."]),
        ("b", ["SWWWWS", "SWWWWS", ".WSSW."]),
        ("b", ["SWWWWS", "SWWWWS", ".WWWW."]),
        ("b", [".WWWW.", ".WWWW.", ".EWBE."]),
        ("b", [".W..W.", ".WWWW.", ".WWWW."]),
    ], pal)
    v["hucre"] = {(L, i, (j + 1) if L == 0 else j): p for (L, i, j), p in v["hucre"].items()}
    son = P("round-plate", -1, 1, round(v["tepe"], 2), WHITE, "Snowflake", "Kar tanesi", glow=True)
    b = birlestir(v, 30, [], son)
    tekli("kar-baykusu-30", 30, "SADECE 30 PARÇA", b, (
        "Bu 30 parçalık model; ahşap bir dalın üstünde duran, bembeyaz tüyleri, benekli kanatları, turuncu pençeleri ve altın gözleriyle bir kar baykuşunu anlatıyor. Son parça olan kar tanesi başına konduğunda gözleri parlıyor ve baykuş karlı gecede nöbete başlıyor.",
        "This 30-piece model shows a snowy owl perched on a wooden branch, with snow-white feathers, speckled wings, orange talons and golden eyes. When the snowflake, the very last piece, lands on its head, its eyes start to glow and the owl begins its watch over the snowy night."),
        [C("A snowy owl. Thirty bricks.", "Bir kar baykuşu. Otuz parça.", at=0.15),
         C("A branch to sit on…", "Oturacak bir dal…", brick=1),
         C("…white feathers, a few speckles…", "…beyaz tüyler, birkaç benek…", brick=ilk(b, "Speckled"), dur=4),
         C("…and those golden eyes.", "…ve o altın gözler.", brick=ilk(b, "Eye"), dur=4),
         C("Who's watching you?", "Seni kim izliyor?", finale=2.2)])


# ---------------------------------------------------------------- 9) Kızak (40'ın altında → 37)
def kizak():
    pal = {"R": parca(CANDY, "Runner", "Kızak ayağı"), "S": parca(DGREY, "Strut", "Bağlantı", tek=True),
           "D": parca(WOOD, "Seat slat", "Oturak tahtası"), "B": parca(DWOOD, "Backrest", "Sırtlık"),
           "F": parca(CANDY, "Front curl", "Ön kıvrım")}
    v = ascii_voksel([
        ("p", ["RRRRRRRR", "........", "........", "RRRRRRRR"], "x"),
        ("b", [".S....SF", "........", "........", ".S....SF"], "x"),
        ("p", [".DDDDDD.", ".DDDDDD.", ".DDDDDD.", ".DDDDDD."], "x"),
        ("b", [".B......", ".B......", ".B......", ".B......"], "z"),
        ("b", [".B......", ".B......", ".B......", ".B......"], "z"),
    ], pal)
    ekler = [P("brick", 2, -1, 1.6, CANDY, "Scarf 2×2", "Atkı 2×2", w=2, d=2),
             P("round-plate", 0, -1, 1.6, BLUE, "Mitten", "Eldiven"),
             P("plate", 1, 1, 1.6, GOLD, "Lantern 1×1", "Fener 1×1")]
    son = P("round-brick", 2.5, -0.5, 2.8, WHITE, "Snowball", "Kartopu", glow=True)
    b = birlestir(v, 37, ekler, son)
    tekli("kizak-37", 37, "40 PARÇANIN ALTINDA?", b, (
        "Bu 37 parçalık model; kırmızı kıvrık ayakları, ahşap oturağı, koyu ahşap sırtlığı ve üstündeki atkı ile eldivenle karlı bir tepeden kaymaya hazır bir kızağı anlatıyor. Son parça olan kartopu yerine oturduğunda parlıyor ve kızak 40 parçanın altında, üç parça eksikle tamamlanıyor.",
        "This 37-piece model shows a sled ready to slide down a snowy hill, with red curled runners, a wooden seat, a dark wooden backrest and a scarf and mitten on top. When the snowball, the very last piece, is added, it starts to glow and the sled is finished under 40 pieces, with three to spare."),
        [C("A sled. Under forty bricks. Let's go.", "Bir kızak. Kırk parçanın altında. Hadi.", at=0.15, dur=3),
         C("Runners first…", "Önce kızak ayakları…", brick=1),
         C("…a wooden seat…", "…ahşap bir oturak…", brick=ilk(b, "Seat")),
         C("…a backrest. Getting close…", "…bir sırtlık. Yaklaşıyoruz…", brick=ilk(b, "Backrest"), dur=4),
         C("Thirty-seven. Three to spare!", "Otuz yedi. Üç parça arttı!", finale=2.1, dur=2.9)],
        done=("MADE IT!", "BAŞARDIK!"), ekstra={"title": "UNDER 40 BRICKS?", "counterMax": 40, "counterColors": True})


# ---------------------------------------------------------------- Ortak: kulübe gövdesi
def kulube_govde(W, D, kat, cati_kat, duvar_c, kose_c, cati_c, pen_c=GOLD, kapi_c=DWOOD, zemin_c=GREY, kapi_gen=2):
    duvar_p = parca(duvar_c, "Log wall", "Kütük duvar"); kose = parca(kose_c, "Corner log", "Köşe kütüğü")
    pen = parca(pen_c, "Window", "Pencere", glow=True, tek=True); kapi = parca(kapi_c, "Door", "Kapı")
    cat = parca(cati_c, "Roof", "Çatı"); kar = parca(WHITE, "Roof snow", "Çatı karı"); zem = parca(zemin_c, "Floor", "Zemin")
    hucre, tip, ys = {}, ["p"], [0.0]
    gx, gz = W + 2, D + 2
    for i in range(1, W + 1):
        for j in range(1, D + 1):
            hucre[(0, i, j)] = zem
    y = 0.4
    kc = (W + 1) / 2
    for L in range(kat):
        tip.append("b"); ys.append(round(y, 2)); LL = len(tip) - 1
        for i in range(1, W + 1):
            for j in range(1, D + 1):
                if i in (1, W) or j in (1, D):
                    p = kose if (i in (1, W) and j in (1, D)) else duvar_p
                    if j == D and abs(i - kc) < kapi_gen / 2 and L < min(2, kat - 1):
                        p = kapi
                    elif L % 3 == 1 and p is duvar_p and ((j in (1, D) and i % 3 == 0) or (i in (1, W) and j % 3 == 0)):
                        p = pen
                    hucre[(LL, i, j)] = p
        y += 1.2
    for k in range(cati_kat):
        zf, zb = k, gz - 1 - k
        if zf > zb:
            break
        tip.append("b"); ys.append(round(y, 2)); LL = len(tip) - 1
        for i in range(0, gx):
            for j in sorted({zf, zb}):
                hucre[(LL, i, j)] = kar if (k == cati_kat - 1 or zf + 1 > zb - 1) else cat
            if i in (1, W):
                for j in range(zf + 1, zb):
                    hucre[(LL, i, j)] = duvar_p
        y += 1.2
    return {"hucre": hucre, "tip": tip, "y": ys, "yon": [None] * len(tip), "ox": -(gx // 2), "oz": -(gz // 2), "tepe": y}


def kayakci(b, x, z, renk):
    b += [P("plate", x, z, 0, renk, "Skis 1×1", "Kayak 1×1"), P("brick", x, z, 0.4, NAVY, "Skier legs 1×1", "Kayakçı bacakları 1×1"),
          P("brick", x, z, 1.6, renk, "Skier jacket 1×1", "Kayakçı montu 1×1"), P("round-brick", x, z, 2.8, SKIN, "Skier head", "Kayakçı kafası")]


# ---------------------------------------------------------------- 10) Tahmin: kayak evi
def kayak_evi():
    v = kulube_govde(8, 6, 4, 5, "#8d5524", "#5a3418", "#3a5a40")
    ekler = []
    for x, z in ((-8, -3), (7, -4)):
        agac(ekler, x, z, 3)
    kayakci(ekler, -6, 5, CANDY); kayakci(ekler, 5, 5, BLUE)
    for x in (-3, 2):
        ekler.append(P("brick", x, 5, 0, "#b5651d", "Ski rack 1×1", "Kayak askısı 1×1"))
    lamba(ekler, -1 + 4, 6)
    b = ayarla(v, None, maxl=6, oran=0.0) + ekler
    sirala(b)
    b.append(P("round-plate", 2, -2, round(v["tepe"], 2), WHITE, "Chimney smoke", "Baca dumanı", glow=True))
    n = len(b)
    yaz(f"tahmin-kayak-evi-{n}", {
        "mode": "guess",
        "title": "GUESS THE BRICKS", "title_tr": "PARÇALARI TAHMİN ET",
        "guess": {"show": 15, "count": 5.0},
        "baseplate": taban(b, 2),
        "camera": kamera(b, 1.0),
        "description": {
            "tr": f"Bu {n} parçalık model; kütük duvarları, ışıklı pencereleri, karla kaplı yeşil çatısı, kapısının önündeki kayakçıları, kayak askıları, çam ağaçları ve sokak lambasıyla dağdaki bir kayak evini anlatıyor. Videonun sonunda her parça tek tek sayılıyor ve tahminini yorumlara yazanlar doğru cevabı görüyor.",
            "en": f"This {n}-piece model shows a ski lodge in the mountains with log walls, glowing windows, a green snow-covered roof, skiers at the door, ski racks, pine trees and a street lamp. At the end of the video every piece is counted one by one, so everyone who commented a guess can see the right answer.",
        },
        "bricks": b,
        "captions": [
            C("How many bricks in this ski lodge?", "Bu kayak evinde kaç parça var?", at=0.15, dur=4.3),
            C("Comment your guess before the reveal!", "Cevap gelmeden tahminini yorumlara yaz!", at=4.6, dur=5),
            C("Count the skiers too… every piece counts.", "Kayakçıları da say… her parça sayılır.", at=9.8, dur=5),
            C("Okay. Let's count.", "Tamam. Sayalım.", at=15, dur=4.4),
            C("Were you close?", "Yaklaşabildin mi?", finale=1.0, dur=4),
        ],
    })


# ---------------------------------------------------------------- 11) Tahmin: donmuş göl
def donmus_gol():
    buz = parca(ICE, "Ice", "Buz", glass=False)
    kiyi = parca(WHITE, "Snowy shore", "Karlı kıyı")
    hucre = {}
    for i in range(-9, 9):
        for j in range(-7, 7):
            e = ((i + 0.5) / 8.5) ** 2 + ((j + 0.5) / 6.5) ** 2
            if e <= 0.78:
                hucre[(0, i + 9, j + 7)] = buz
            elif e <= 1.0:
                hucre[(0, i + 9, j + 7)] = kiyi
    v = {"hucre": hucre, "tip": ["p"], "y": [0.0], "yon": [None], "ox": -9, "oz": -7}
    b = ayarla(v, None, maxl=6, oran=0.0)
    ek = []
    for x, z in ((-11, -6), (10, -5), (-10, 5), (11, 4), (0, -9)):
        agac(ek, x, z, 3)
    kayakci(ek, -3, 0, CANDY); kayakci(ek, 3, -2, PURPLE); kayakci(ek, 0, 2, TEAL)
    for k in range(3):
        ek[-4 - 4 * k]["name"] = "Skates 1×1"; ek[-4 - 4 * k]["name_tr"] = "Paten 1×1"
        ek[-4 - 4 * k]["color"] = SILVER
    for p in ek:
        if p["name"].startswith("Skier"):
            p["name"] = p["name"].replace("Skier", "Skater"); p["name_tr"] = p["name_tr"].replace("Kayakçı", "Patenci")
    # bank + kardan adam
    ek += [P("plate", 6, 5, 0.4 + 0.8, WOOD, "Bench 3×1", "Bank 3×1", w=3), P("brick", 6, 5, 0, DWOOD, "Bench leg 1×1", "Bank ayağı 1×1"),
           P("brick", 8, 5, 0, DWOOD, "Bench leg 1×1", "Bank ayağı 1×1")]
    ek[-3]["y"] = 1.2
    ek += [P("round-brick", -7, 1, 0, WHITE, "Snowman", "Kardan adam"), P("round-brick", -7, 1, 1.2, WHITE, "Snowman", "Kardan adam"),
           P("round-plate", -7, 1, 2.4, BLACK, "Snowman hat", "Kardan adam şapkası")]
    lamba(ek, -4, 6); lamba(ek, 4, -7)
    b = b + ek
    sirala(b)
    b.append(P("star", -0.5, 0, 9.0, GOLD, "Night star", "Gece yıldızı", glow=True))
    n = len(b)
    yaz(f"tahmin-donmus-gol-{n}", {
        "mode": "guess",
        "title": "GUESS THE BRICKS", "title_tr": "PARÇALARI TAHMİN ET",
        "guess": {"show": 15, "count": 5.0},
        "baseplate": taban(b, 2),
        "camera": kamera(b, 1.0, bak=0.3),
        "description": {
            "tr": f"Bu {n} parçalık model; buz tutmuş bir gölü, üstünde kayan üç patenciyi, karlı kıyısındaki çam ağaçlarını, bir bankı, bir kardan adamı ve iki sokak lambasını anlatıyor. Videonun sonunda her parça tek tek sayılıyor ve tahminini yorumlara yazanlar doğru cevabı görüyor.",
            "en": f"This {n}-piece model shows a frozen lake with three skaters gliding on the ice, pine trees on the snowy shore, a bench, a snowman and two street lamps. At the end of the video every piece is counted one by one, so everyone who commented a guess can see the right answer.",
        },
        "bricks": b,
        "captions": [
            C("How many bricks in this frozen lake?", "Bu donmuş gölde kaç parça var?", at=0.15, dur=4.3),
            C("Comment your guess before the reveal!", "Cevap gelmeden tahminini yorumlara yaz!", at=4.6, dur=5),
            C("The ice counts too… careful.", "Buz da sayılır… dikkat.", at=9.8, dur=5),
            C("Okay. Let's count.", "Tamam. Sayalım.", at=15, dur=4.4),
            C("Were you close?", "Yaklaşabildin mi?", finale=1.0, dur=4),
        ],
    })


# ---------------------------------------------------------------- 12) İglo 10 / 100 / 1.000
def iglo_yap(s, kapi=True):
    a, b_ = parca(WHITE, "Snow block", "Kar bloğu"), parca(ICE, "Ice block", "Buz bloğu")
    R = 4.2 * s
    def f(x, y, z):
        d = math.sqrt(x * x + y * y + z * z)
        if R - 1.25 < d <= R:
            if kapi and z > 0 and abs(x) < 0.9 * s + 0.2 and y < 2.0 * s:
                return None
            return a if (int(y / 1.2) + int((math.atan2(z, x) + 4) * R / 1.6)) % 2 else b_
        # giriş tüneli
        if kapi and R - 1.5 < z < R + 1.6 * s and abs(x) < 1.6 * s + 0.4 and y < 2.4 * s + 0.4:
            if abs(x) > 0.9 * s + 0.2 or y > 2.0 * s - 0.1:
                return a
        return None
    m = int(R) + 2
    return sekil_voksel(f, (-m, m), int(R / 1.2) + 1, (-m, m + int(2 * s) + 2))


def iglo_10():
    return [
        P("plate", -2, -2, 0, ICE, "Ice floor 4×4", "Buz zemin 4×4", w=4, d=4),
        P("brick", -2, -2, 0.4, WHITE, "Snow block 4×1", "Kar bloğu 4×1", w=4),
        P("brick", -2, -1, 0.4, WHITE, "Snow block 1×3", "Kar bloğu 1×3", d=3),
        P("brick", 1, -1, 0.4, WHITE, "Snow block 1×3", "Kar bloğu 1×3", d=3),
        P("brick", -1, -1, 1.6, ICE, "Ice block 2×2", "Buz bloğu 2×2", w=2, d=2),
        P("brick", -2, -2, 1.6, WHITE, "Snow block 4×1", "Kar bloğu 4×1", w=4),
        P("plate", -1, -1, 2.8, WHITE, "Dome top 2×2", "Kubbe tepesi 2×2", w=2, d=2),
        P("plate", -1, 2, 0, WHITE, "Tunnel 2×1", "Tünel 2×1", w=2),
        P("round-brick", 2, 2, 0, BLUE, "Penguin", "Penguen"),
        P("round-plate", -0.5, -0.5, 3.2, GOLD, "Igloo light", "İglo ışığı", glow=True),
    ]


def iglolar():
    g10 = iglo_10()
    g100 = ayarla(uydur(lambda s: iglo_yap(s), 99, s0=0.6, adim=0.03), 99) + [P("round-plate", -0.5, -0.5, 0, GOLD, "Igloo light", "İglo ışığı", glow=True)]
    v1000 = uydur(lambda s: iglo_yap(s), 960, s0=1.4, adim=0.05)
    g1000 = ayarla(v1000, 960)
    ek = []
    for x, z in ((-12, -9), (11, -10), (-13, 7)):
        agac(ek, x, z, 3)
    for x, z in ((8, 9), (10, 8), (-9, 10)):
        ek += [P("round-brick", x, z, 0, BLACK, "Penguin", "Penguen"), P("round-plate", x, z, 1.2, ORANGE, "Penguin beak", "Penguen gagası")]
    ek += [P("plate", 4, 11, 0, ICE, "Fishing hole 2×2", "Balık deliği 2×2", w=2, d=2), P("round-plate", 4, 11, 0.4, BLUE, "Fish", "Balık")]
    ek += [P("brick", -5, 11, 0, WOOD, "Sled 3×1", "Kızak 3×1", w=3), P("plate", -5, 11, 1.2, CANDY, "Sled blanket 3×1", "Kızak örtüsü 3×1", w=3)]
    sirala(g100, g1000)
    g1000 = g1000 + ek
    tepe = max(p["y"] for p in g1000)
    g1000.append(P("round-plate", -0.5, -0.5, round(tepe + 1.2, 2), GOLD, "Northern light", "Kutup ışığı", glow=True))
    assert len(g1000) == 960 + len(ek) + 1
    # hedefi tam 1000 yap: eksik kadar kar topu
    eksik = 1000 - len(g1000)
    assert eksik >= 0, eksik
    kar = []
    k = 0
    for ring in range(30):
        for ang in range(0, 360, 20):
            if len(kar) >= eksik:
                break
            a = math.radians(ang + ring * 7)
            rr = 15 + ring * 0.9
            x, z = round(math.cos(a) * rr), round(math.sin(a) * rr)
            if abs(x) < 25 and abs(z) < 25:
                kar.append(P("round-plate", x, z, 0, SNOW, "Snowball", "Kartopu"))
    g1000 = g1000[:-1] + kar + g1000[-1:]
    assert len(g1000) == 1000, len(g1000)
    s10, s100, s1000 = kaydir(g10, -16, 15), kaydir(g100, 15, 15), kaydir(g1000, 0, -8)
    yaz("iglo-10-100-1000", {
        "mode": "compare",
        "title": "10 vs 100 vs 1,000", "title_tr": "10'a karşı 100'e karşı 1.000",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.0,
        "baseplate": {"w": 52, "d": 52, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 9, "radius": 168, "height": 92, "lookY": 6, "fov": 30},
        "finaleLength": 4.5,
        "description": {
            "tr": "Bu videoda aynı iglo üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık iglo birkaç kar bloğu ve minik bir penguenden oluşurken 1.000 parçalık iglo kar ve buz bloklarından örülmüş kubbesi, giriş tüneli, penguenleri, balık deliği ve kızağıyla bütün bir kutup kampına dönüşüyor.",
            "en": "In this video the same igloo is built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece igloo is a few snow blocks and a tiny penguin, while the 1,000-piece one becomes a whole polar camp with a dome of snow and ice blocks, an entrance tunnel, penguins, a fishing hole and a sled.",
        },
        "groups": [
            {"label": "10", "label_tr": "10 parçalık", "offset": [0, 0], "duration": 5, "bricks": s10},
            {"label": "100", "label_tr": "100 parçalık", "offset": [0, 0], "duration": 12, "bricks": s100},
            {"label": "1,000", "label_tr": "1.000 parçalık", "offset": [0, 0], "duration": 21, "bricks": s1000},
        ],
        "captions": [
            C("An igloo. Ten, a hundred, a thousand.", "Bir iglo. On, yüz, bin.", at=0.15, dur=3),
            C("Ten bricks… a snow box, really.", "On parça… aslında kardan bir kutu.", groupDone=0, dur=4),
            C("A hundred gets a real dome and a tunnel.", "Yüz parçayla gerçek bir kubbe ve tünel geliyor.", groupDone=1, dur=5),
            C("And a thousand? A whole polar camp.", "Peki bin? Koca bir kutup kampı.", at=20, dur=6),
            C("Which one would you sleep in?", "Sen hangisinde uyurdun?", finale=1.2, dur=3.3),
        ],
    })


# ---------------------------------------------------------------- 13) Tilki 5 vs 50 vs 500
def tilki_yap(s):
    tur, koyu, bey = parca(FOX, "Orange fur", "Turuncu kürk"), parca(FOXD, "Dark fur", "Koyu kürk"), parca(WHITE, "White fur", "Beyaz kürk")
    siyah = parca(BLACK, "Nose", "Burun", tek=True)
    def f(x, y, z):
        # gövde (z ekseni boyunca uzun), kafa önde, kuyruk arkada
        eb = (x / (1.7 * s)) ** 2 + ((y - 2.6 * s) / (1.6 * s)) ** 2 + (z / (2.8 * s)) ** 2
        hx, hy, hz = x, y - 4.4 * s, z - 2.8 * s
        eh = (hx / (1.5 * s)) ** 2 + (hy / (1.4 * s)) ** 2 + (hz / (1.4 * s)) ** 2
        # burun
        en_ = (hx / (0.6 * s + 0.3)) ** 2 + ((hy + 0.4 * s) / (0.55 * s + 0.3)) ** 2 + ((hz - 1.6 * s) / (0.9 * s + 0.3)) ** 2
        # kulaklar
        for sx in (-1, 1):
            kx, ky, kz = x - sx * 0.9 * s, y - 6.0 * s, z - 2.6 * s
            if ky > -0.6 and ky < 1.2 * s and abs(kx) < (0.7 * s + 0.3) * (1 - ky / (1.3 * s + 0.3)) and abs(kz) < 0.45 * s + 0.3:
                return koyu if ky > 0.6 * s else tur
        if en_ <= 1:
            return siyah if hz > 2.2 * s else bey
        if eh <= 1:
            if hz > 0.5 * s and hy < -0.1 * s and abs(hx) < 1.0 * s:
                return bey
            return tur
        if eb <= 1:
            if z > 1.2 * s and abs(x) < 0.9 * s and y < 3.4 * s:
                return bey
            return tur
        # bacaklar
        for sx in (-1, 1):
            for sz in (-1, 1):
                if abs(x - sx * 1.0 * s) < 0.45 * s + 0.3 and abs(z - sz * 1.6 * s) < 0.45 * s + 0.3 and y < 1.5 * s:
                    return koyu
        # kuyruk: arkadan yukarı kıvrık
        t = (-z - 2.4 * s) / (3.0 * s)
        if 0 <= t <= 1:
            cy = 2.2 * s + 1.6 * s * t
            r = (0.9 * s + 0.3) * math.sin(math.pi * (0.25 + 0.75 * t))
            if x * x + (y - cy) ** 2 <= r * r:
                return bey if t > 0.8 else tur
        return None
    m = int(2.2 * s) + 2
    # yandan görünsün: gövde x ekseni boyunca, kafa sağda
    return sekil_voksel(lambda x, y, z: f(-z, y, x), (-int(6 * s) - 2, int(5 * s) + 2), int(7.6 * s / 1.2) + 2, (-m, m))


def tilki():
    g5 = [P("brick", -1, -1, 0, FOX, "Body 3×2", "Gövde 3×2", w=3, d=2), P("brick", 1, -1, 1.2, FOX, "Head 2×2", "Kafa 2×2", w=2, d=2),
          P("plate", 3, -1, 1.2, WHITE, "Snout 1×2", "Burun 1×2", d=2), P("brick", 1, -1, 2.4, FOXD, "Ears 1×2", "Kulaklar 1×2", d=2),
          P("round-brick", -2, -0.5, 0.4, WHITE, "Tail tip", "Kuyruk ucu")]
    g50 = ayarla(uydur(tilki_yap, 50, s0=0.5), 50)
    g500 = ayarla(uydur(tilki_yap, 500, s0=1.0, adim=0.04), 500)
    sirala(g50, g500)
    x = 0
    for g in (g5, g50, g500):
        x0, x1, z0, z1, _ = kutu(g)
        kaydir(g, x - x0, -round((z0 + z1) / 2))
        x += (x1 - x0) + 3
    for g in (g5, g50, g500):
        kaydir(g, -round(x / 2), 0)
    hepsi = g5 + g50 + g500
    cam = kamera(hepsi, 0.92, bak=0.42)
    cam.update({"mode": "sway", "swayDeg": 7})
    yaz("tilki-5-50-500", {
        "mode": "compare",
        "title": "5 vs 50 vs 500", "title_tr": "5'e karşı 50'ye karşı 500",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.4,
        "baseplate": taban(hepsi, 2),
        "camera": cam,
        "finaleLength": 6,
        "description": {
            "tr": "Bu videoda aynı tilki üç farklı parça bütçesiyle yan yana kuruluyor: 5, 50 ve 500 parça. 5 parçalık olan birkaç saniyede biterken 500 parçalık olan sivri kulakları, beyaz göğsü, koyu bacakları ve kabarık kuyruğuyla en sona kalıyor.",
            "en": "In this video the same fox is built side by side with three brick budgets: 5, 50 and 500 pieces. The 5-piece one is done in seconds, while the 500-piece one finishes last with pointy ears, a white chest, dark legs and a fluffy tail.",
        },
        "groups": [
            {"label": "5", "label_tr": "5 parçalık", "offset": [0, 0], "duration": 4, "bricks": g5},
            {"label": "50", "label_tr": "50 parçalık", "offset": [0, 0], "duration": 16, "bricks": g50},
            {"label": "500", "label_tr": "500 parçalık", "offset": [0, 0], "duration": 34, "bricks": g500},
        ],
        "captions": [
            C("Same fox. Three budgets.", "Aynı tilki. Üç bütçe.", at=0.15, dur=3),
            C("Five bricks… it has ears, at least.", "Beş parça… en azından kulakları var.", groupDone=0, dur=4),
            C("Fifty bricks gets a real tail.", "Elli parçayla gerçek bir kuyruk geliyor.", groupDone=1, dur=5),
            C("And five hundred? A fluffy winter fox.", "Peki beş yüz? Kabarık bir kış tilkisi.", at=27, dur=6),
            C("Which one is your favorite?", "Senin favorin hangisi?", finale=2.4, dur=3.6),
        ],
    })


# ---------------------------------------------------------------- 14) Saat kulesi 10 / 100 / 1.000 (+ uzun video)
TAS, TASK, CATI, SAAT = "#b8b3a7", "#8a8478", "#264653", "#fff3d6"


def saat_10():
    return [
        P("plate", -1, -1, 0, GREY, "Square 3×3", "Meydan 3×3", w=3, d=3),
        P("brick", -1, -1, 0.4, TAS, "Tower 2×2", "Kule 2×2", w=2, d=2),
        P("brick", -1, -1, 1.6, TAS, "Tower 2×2", "Kule 2×2", w=2, d=2),
        P("brick", -1, -1, 2.8, TASK, "Tower 2×2", "Kule 2×2", w=2, d=2),
        P("plate", -1, -1, 4.0, GOLD, "Clock band 2×2", "Saat bandı 2×2", w=2, d=2),
        P("brick", -1, -1, 4.4, TAS, "Clock room 2×2", "Saat odası 2×2", w=2, d=2),
        P("plate", -1, -1, 5.6, CATI, "Roof 2×2", "Çatı 2×2", w=2, d=2),
        P("round-brick", -0.5, -0.5, 6.0, CATI, "Spire", "Kule ucu"),
        P("round-plate", 1, 1, 0.4, GOLD, "Lamp", "Lamba", glow=True),
        P("round-plate", -0.5, 1, 4.4, SAAT, "Clock face", "Saat kadranı", glow=True),
    ]


def kule_voksel(W, govde_kat, saat_kat, cati_kat, kaide=None):
    """Kare kule: (kaide salonu) + gövde + saat odası (4 yüzde kadran) + piramit çatı."""
    duvar, kose = parca(TAS, "Stone wall", "Taş duvar"), parca(TASK, "Corner stone", "Köşe taşı")
    pen = parca(GOLD, "Window", "Pencere", glow=True, tek=True)
    band = parca(GOLD, "Gold band", "Altın bant"); kad = parca(SAAT, "Clock face", "Saat kadranı", glow=True)
    akr = parca(DARK, "Clock hand", "Saat ibresi", tek=True)
    cat = parca(CATI, "Roof", "Çatı"); kapi = parca(DWOOD, "Door", "Kapı"); zem = parca(GREY, "Floor", "Zemin")
    hucre, tip, ys, y = {}, [], [], 0.0
    KW = kaide[0] if kaide else W
    G = KW + 2
    o = (G - W) // 2
    tip.append("p"); ys.append(0.0)
    for i in range(1, KW + 1):
        for j in range(1, KW + 1):
            hucre[(0, i, j)] = zem
    y = 0.4

    def halka(LL, a, n, fn):
        for i in range(a, a + n):
            for j in range(a, a + n):
                if i in (a, a + n - 1) or j in (a, a + n - 1):
                    p = fn(i - a, j - a, n)
                    if p:
                        hucre[(LL, i, j)] = p

    if kaide:
        for L in range(kaide[1]):
            tip.append("b"); ys.append(round(y, 2)); LL = len(tip) - 1
            def fk(i, j, n, L=L):
                kose_mu = i in (0, n - 1) and j in (0, n - 1)
                if j == n - 1 and abs(i - (n - 1) / 2) < 1.6 and L < 2:
                    return kapi
                if not kose_mu and L % 3 == 1 and (i % 3 == 1 or j % 3 == 1) and (i in (0, n - 1)) != (j in (0, n - 1)):
                    return pen
                return kose if kose_mu else duvar
            halka(LL, 1, KW, fk)
            y += 1.2
        tip.append("p"); ys.append(round(y, 2)); LL = len(tip) - 1
        for i in range(1, KW + 1):
            for j in range(1, KW + 1):
                if not (o + 1 <= i < o + 1 + W and o + 1 <= j < o + 1 + W) or True:
                    hucre[(LL, i, j)] = band if (i in (1, KW) or j in (1, KW)) else cat
        y += 0.4
    for L in range(govde_kat):
        tip.append("b"); ys.append(round(y, 2)); LL = len(tip) - 1
        def fg(i, j, n, L=L):
            kose_mu = i in (0, n - 1) and j in (0, n - 1)
            if not kaide and j == n - 1 and abs(i - (n - 1) / 2) < 0.6 and L < 2:
                return kapi
            if not kose_mu and L % 4 == 2 and abs(i - (n - 1) / 2) < 0.6 or (not kose_mu and L % 4 == 2 and abs(j - (n - 1) / 2) < 0.6):
                return pen
            return kose if kose_mu else duvar
        halka(LL, o + 1, W, fg)
        y += 1.2
    tip.append("p"); ys.append(round(y, 2)); LL = len(tip) - 1
    halka(LL, o, W + 2, lambda i, j, n: band)
    y += 0.4
    for L in range(saat_kat):
        tip.append("b"); ys.append(round(y, 2)); LL = len(tip) - 1
        def fs(i, j, n, L=L):
            kose_mu = i in (0, n - 1) and j in (0, n - 1)
            if kose_mu:
                return kose
            m = (n - 1) / 2
            u = i if j in (0, n - 1) else j
            if abs(u - m) <= max(0.5, n / 2 - 2):
                if n >= 6 and abs(u - m) < 0.6 and L == saat_kat // 2:
                    return akr
                return kad
            return duvar
        halka(LL, o + 1, W, fs)
        y += 1.2
    tip.append("p"); ys.append(round(y, 2)); LL = len(tip) - 1
    halka(LL, o, W + 2, lambda i, j, n: band)
    y += 0.4
    for k in range(cati_kat):
        n = W - 2 * (k * W // (2 * cati_kat))
        if n < 1:
            break
        a = o + 1 + (W - n) // 2
        tip.append("b"); ys.append(round(y, 2)); LL = len(tip) - 1
        halka(LL, a, n, lambda i, j, n: cat)
        y += 1.2
    return {"hucre": hucre, "tip": tip, "y": ys, "yon": [None] * len(tip), "ox": -(G // 2), "oz": -(G // 2), "tepe": y}


def insan(b, x, z, renk):
    b += [P("brick", x, z, 0, NAVY, "Person legs 1×1", "Kişi bacakları 1×1"), P("brick", x, z, 1.2, renk, "Person coat 1×1", "Kişi montu 1×1"),
          P("round-brick", x, z, 2.4, SKIN, "Person head", "Kişi kafası")]


def bank(b, x, z):
    b += [P("brick", x, z, 0, DWOOD, "Bench leg 1×1", "Bank ayağı 1×1"), P("brick", x + 2, z, 0, DWOOD, "Bench leg 1×1", "Bank ayağı 1×1"),
          P("plate", x, z, 1.2, WOOD, "Bench seat 3×1", "Bank oturağı 3×1", w=3)]


def saat_100():
    v = kule_voksel(4, 3, 2, 3)
    ek = []
    lamba(ek, -4, 3); lamba(ek, 3, 3)
    agac(ek, -5, -4, 2); agac(ek, 4, -4, 2)
    for z in (4, 5):
        ek.append(P("plate", -1, z, 0, GREY, "Path stone 2×1", "Yol taşı 2×1", w=2))
    son = P("star", -0.5, -0.5, round(v["tepe"], 2), GOLD, "Tower star", "Kule yıldızı", glow=True)
    return birlestir(v, 100, ek, son, maxl=4)


def saat_1000():
    v = kule_voksel(8, 12, 4, 6, kaide=(14, 5))
    ek = []
    for x, z in ((-12, -10), (11, -10), (-12, 10), (11, 10)):
        agac(ek, x, z, 3)
    for x, z in ((-9, 10), (8, 10), (-11, 0), (10, 0)):
        lamba(ek, x, z)
    for x, z in ((-6, 11), (3, 11)):
        bank(ek, x, z)
    renk = (CANDY, BLUE, GREEN, PURPLE, ORANGE, TEAL, PINK, GOLD)
    for k, (x, z) in enumerate(((-4, 13), (-2, 14), (1, 13), (5, 14), (-13, 4), (12, 5), (-13, -5), (12, -4))):
        insan(ek, x, z, renk[k])
    # çeşme
    ek += [P("plate", -10, 13, 0, GREY, "Fountain base 3×3", "Çeşme tabanı 3×3", w=3, d=3), P("round-brick", -9, 14, 0.4, GREY, "Fountain", "Çeşme"),
           P("round-plate", -9, 14, 1.6, ICE, "Fountain water", "Çeşme suyu", glow=True)]
    for z in range(8, 15):
        ek.append(P("plate", -1, z, 0, GREY, "Path stone 2×1", "Yol taşı 2×1", w=2))
    son = P("star", -0.5, -0.5, round(v["tepe"], 2), GOLD, "Tower star", "Kule yıldızı", glow=True)
    return birlestir(v, 1000, ek, son, maxl=4)


def saat_kuleleri():
    a10, a100, a1000 = saat_10(), saat_100(), saat_1000()
    ortak = {"description": {
        "tr": "Bu videoda yılbaşı gecesinin saat kulesi üç farklı parça bütçesiyle kuruluyor: 10, 100 ve 1.000 parça. 10 parçalık kule birkaç taş blok ve minik bir kadrandan oluşurken 1.000 parçalık kule taş salonu, ışıklı pencereleri, dört yüzündeki parlayan saat kadranları, sivri çatısı ve etrafındaki meydanda çeşme, banklar, lambalar ve yeni yılı bekleyen insanlarla bütün bir şehir meydanına dönüşüyor.",
        "en": "In this video the New Year's Eve clock tower is built with three brick budgets: 10, 100 and 1,000 pieces. The 10-piece tower is a few stone blocks and a tiny clock face, while the 1,000-piece one becomes a whole town square with a stone hall, glowing windows, shining clock faces on all four sides, a pointed roof, a fountain, benches, lamps and people waiting for midnight.",
    }}
    s10, s100, s1000 = (kaydir([dict(p) for p in a10], -16, 16), kaydir([dict(p) for p in a100], 16, 16),
                        kaydir([dict(p) for p in a1000], 0, -8))
    gruplar = [
        {"label": "10", "label_tr": "10 parçalık", "offset": [0, 0], "duration": 5, "bricks": s10},
        {"label": "100", "label_tr": "100 parçalık", "offset": [0, 0], "duration": 12, "bricks": s100},
        {"label": "1,000", "label_tr": "1.000 parçalık", "offset": [0, 0], "duration": 21, "bricks": s1000},
    ]
    tepe = kutu(s1000)[4]
    yaz("saat-kulesi-10-100-1000", {
        "mode": "compare",
        "title": "10 vs 100 vs 1,000", "title_tr": "10'a karşı 100'e karşı 1.000",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 2.0,
        "baseplate": {"w": 52, "d": 52, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 9, "radius": max(168, round(tepe * 5.2)), "height": 92, "lookY": round(tepe * 0.3, 1), "fov": 30},
        "finaleLength": 4.5,
        **ortak,
        "groups": gruplar,
        "captions": [
            C("A clock tower. Ten, a hundred, a thousand.", "Bir saat kulesi. On, yüz, bin.", at=0.15, dur=3),
            C("Ten bricks… it still tells the time. Kind of.", "On parça… yine de saati gösteriyor. Sayılır.", groupDone=0, dur=4),
            C("A hundred gets windows and a real roof.", "Yüz parçayla pencereler ve gerçek bir çatı geliyor.", groupDone=1, dur=5),
            C("And a thousand? A whole town square at midnight.", "Peki bin? Gece yarısı koca bir şehir meydanı.", at=20, dur=6),
            C("Watch the full build on my channel.", "Tam yapımı kanalımda izle.", finale=1.2, dur=3.3),
        ],
    })
    altyazi = {
        "saat-10": [C("Ten bricks. A tower, a clock… and a little lamp.", "On parça. Bir kule, bir saat… ve küçük bir lamba.", brick=1, dur=5),
                    C("The smallest clock tower in town.", "Şehrin en küçük saat kulesi.", finale=0.4, dur=3)],
        "saat-100": [C("A hundred bricks. Now the tower gets real stone walls.", "Yüz parça. Kule artık gerçek taş duvarlara kavuşuyor.", brick=1, dur=6),
                     C("Windows for the stairs inside.", "İçerideki merdivenler için pencereler.", brick=ilk(a100, "Window"), dur=4),
                     C("And clock faces on every side.", "Ve her yüzünde bir saat kadranı.", brick=ilk(a100, "Clock face"), dur=4),
                     C("A pointed roof, lamps and trees.", "Sivri bir çatı, lambalar ve ağaçlar.", brick=ilk(a100, "Roof"), dur=5),
                     C("And the star goes on last.", "Ve yıldız en son takılıyor.", finale=0.4, dur=4)],
        "saat-1000": [C("And now… a thousand bricks. Let's build the real thing.", "Ve şimdi… bin parça. Gerçeğini yapalım.", brick=1, dur=6),
                      C("A big stone square first.", "Önce kocaman bir taş meydan.", brick=2, dur=4),
                      C("A stone hall with a big wooden door.", "Kocaman ahşap kapılı taş bir salon.", brick=ilk(a1000, "Stone wall"), dur=6),
                      C("Halfway there. Five hundred bricks in.", "Yolun yarısındayız. Beş yüz parça oldu.", brick=500, dur=5),
                      C("Now the clock room. Four faces, one for every street.", "Şimdi saat odası. Dört kadran, her sokağa bir tane.", brick=ilk(a1000, "Clock face"), dur=6),
                      C("A pointed roof, row by row.", "Sivri bir çatı, sıra sıra.", brick=ilk(a1000, "Roof"), dur=5),
                      C("People are gathering for midnight…", "İnsanlar gece yarısı için toplanıyor…", brick=ilk(a1000, "Person"), dur=6),
                      C("Last brick… the star on top. Three… two… one…", "Son parça… tepedeki yıldız. Üç… iki… bir…", brick=1000, dur=5)],
    }
    for ad, g, n in (("saat-10", a10, 10), ("saat-100", a100, 100), ("saat-1000", a1000, 1000)):
        yaz(ad, {
            "title": f"{n:,} BRICKS", "title_tr": f"{n:,} PARÇA".replace(",", "."),
            "doneText": "DONE!" if n < 1000 else "HAPPY NEW YEAR!", "doneText_tr": "BİTTİ!" if n < 1000 else "MUTLU YILLAR!",
            "baseplate": taban(g, 2),
            "camera": kamera(g), "cameraYatay": kamera(g, yatay=True),
            **ortak,
            "bricks": g,
            "captions": altyazi[ad],
        })
    yaz("saat-karsilastirma-yatay", {
        "mode": "compare",
        "title": "10 vs 100 vs 1,000", "title_tr": "10'a karşı 100'e karşı 1.000",
        "doneText": "WHICH ONE?", "doneText_tr": "HANGİSİ?", "doneHold": 99,
        "baseplate": {"w": 52, "d": 52, "color": SNOW},
        "camera": {"mode": "sway", "swayDeg": 10, "radius": 128, "height": 74, "lookY": round(tepe * 0.25, 1), "fov": 30},
        "cameraYatay": {"mode": "sway", "swayDeg": 10, "radius": 122, "height": 64, "lookY": round(tepe * 0.3, 1), "fov": 30},
        "finaleLength": 8,
        **ortak,
        "groups": gruplar,
        "captions": [
            C("A New Year's clock tower, three ways. Ten bricks, a hundred, and a thousand.", "Yılbaşı saat kulesi, üç farklı şekilde. On parça, yüz ve bin.", at=0.15, dur=3),
            C("Same idea, very different results.", "Aynı fikir, bambaşka sonuçlar.", at=3.4, dur=4),
            C("Let's build all three, starting small.", "Üçünü de kuralım, küçükten başlayarak.", at=8, dur=5),
            C("Stay until the end — the big one strikes midnight.", "Sona kadar kal — büyük olan gece yarısını vuracak.", at=14, dur=6),
            C("Ten, a hundred, a thousand. Where would you watch the fireworks?", "On, yüz, bin. Havai fişekleri nereden izlerdin?", finale=0.6, dur=3.6),
            C("Tell me what I should build next!", "Sırada ne yapayım, yorumlarda söyle!", finale=4.3, dur=3.7),
        ],
    })


MODELLER = {
    "kakao-kupa-25": kakao, "paten-28": paten, "snowboardcu-30": snowboardcu, "konfeti-patlatici-15": konfeti_patlatici,
    "havai-fisek-20": havai_fisek, "yil-2027-100": yil_2027, "konfeti-topu-25": konfeti_topu, "kar-baykusu-30": kar_baykusu,
    "kizak-37": kizak, "tahmin-kayak-evi": kayak_evi, "tahmin-donmus-gol": donmus_gol, "iglo-10-100-1000": iglolar,
    "tilki-5-50-500": tilki, "saat": saat_kuleleri,
}

if __name__ == "__main__":
    for s in sys.argv[1:] or list(MODELLER):
        print("…", s, flush=True)
        MODELLER[s]()
