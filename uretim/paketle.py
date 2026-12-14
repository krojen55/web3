"""Haftanın videolarını teslim klasörlerine ayırır ve zip'ler.

Kullanım:  python3 uretim/paketle.py hafta1 <hedef_klasör>

Her video kendi klasörüne gider:  video.mp4 · aciklama.txt · altyazi.srt · baslik.txt
Klasör adı:  "<sıra> - <gün tarih> - <saat> - <başlık>"
"""
import os
import shutil
import sys
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
CIKTI = os.path.join(ROOT, "cikti")

HAFTALAR = {
    "hafta1": [
        ("Pzt 21.12", "17.00", "zencefil-ev-40", "A Gingerbread House With Only 40 Bricks"),
        ("Pzt 21.12", "02.00", "baston-5-50-500", "Candy Cane: 5 vs 50 vs 500 Bricks"),
        ("Sal 22.12", "17.00", "noel-baba-35", "Santa Claus With Only 35 Bricks"),
        ("Sal 22.12", "02.00", "tahmin-kar-kuresi-63", "Guess The Bricks: Snow Globe"),
        ("Car 23.12", "17.00", "celenk-24", "A Christmas Wreath With 24 Bricks"),
        ("Car 23.12", "02.00", "somine-56", "Can I Build a Fireplace Under 60 Bricks?"),
        ("Per 24.12", "17.00", "atolye-10-100-1000", "Santa's Workshop: 10 vs 100 vs 1,000 Bricks"),
        ("Per 24.12", "20.00", "atolye-uzun", "Building Santa's Workshop: 10 vs 100 vs 1,000 Bricks (Uzun Video)"),
        ("Per 24.12", "02.00", "elf-20", "An Elf With Only 20 Bricks"),
        ("Cum 25.12", "17.00", "hediyeler-10-100-1000", "Christmas Morning Gifts: 10 vs 100 vs 1,000 Bricks"),
        ("Cum 25.12", "02.00", "findikkiran-30", "A Nutcracker With 30 Bricks"),
        ("Cmt 26.12", "17.00", "kutup-ayisi-40", "A Polar Bear With 40 Bricks"),
        ("Cmt 26.12", "02.00", "tahmin-geyik-ahiri-91", "Guess The Bricks: Reindeer Stable"),
        ("Paz 27.12", "17.00", "penguen-5-50-500", "Penguin: 5 vs 50 vs 500 Bricks"),
        ("Paz 27.12", "02.00", "kar-kureme-45", "A Snowplow With Only 45 Bricks"),
    ],
    "hafta2": [
        ("Pzt 28.12", "17.00", "kakao-kupa-25", "Hot Cocoa Mug With 25 Bricks"),
        ("Pzt 28.12", "02.00", "paten-28", "Can I Build Ice Skates Under 30 Bricks?"),
        ("Sal 29.12", "17.00", "iglo-10-100-1000", "Igloo: 10 vs 100 vs 1,000 Bricks"),
        ("Sal 29.12", "02.00", "snowboardcu-30", "A Snowboarder With 30 Bricks"),
        ("Car 30.12", "17.00", "konfeti-patlatici-15", "A Party Popper With Only 15 Bricks"),
        ("Car 30.12", "02.00", "tahmin-kayak-evi-103", "Guess The Bricks: Ski Lodge"),
        ("Per 31.12", "17.00", "havai-fisek-20", "A Firework Rocket With 20 Bricks"),
        ("Per 31.12", "20.00", "saat-uzun", "Building a New Year's Clock Tower: 10 vs 100 vs 1,000 Bricks (Uzun Video)"),
        ("Per 31.12", "02.00", "yil-2027-100", "2027 In Bricks: 4 Digits, 100 Bricks"),
        ("Cum 01.01", "17.00", "saat-kulesi-10-100-1000", "Clock Tower: 10 vs 100 vs 1,000 Bricks"),
        ("Cum 01.01", "02.00", "konfeti-topu-25", "A Confetti Cannon With 25 Bricks"),
        ("Cmt 02.01", "17.00", "kar-baykusu-30", "A Snowy Owl With 30 Bricks"),
        ("Cmt 02.01", "02.00", "kizak-37", "Can I Build a Sled Under 40 Bricks?"),
        ("Paz 03.01", "17.00", "tahmin-donmus-gol-100", "Guess The Bricks: Frozen Lake"),
        ("Paz 03.01", "02.00", "tilki-5-50-500", "Fox: 5 vs 50 vs 500 Bricks"),
    ],
    "hafta3": [
        ("Pzt 04.01", "17.00", "kutup-tilkisi-35", "An Arctic Fox With 35 Bricks"),
        ("Pzt 04.01", "02.00", "kar-treni-54", "Can I Build a Snow Train Engine Under 60 Bricks?"),
        ("Sal 05.01", "17.00", "deniz-feneri-10-100-1000", "Lighthouse: 10 vs 100 vs 1,000 Bricks"),
        ("Sal 05.01", "02.00", "husky-30", "A Husky With 30 Bricks"),
        ("Car 06.01", "17.00", "buz-satosu-10-100-1000", "Ice Castle: 10 vs 100 vs 1,000 Bricks"),
        ("Car 06.01", "20.00", "buz-uzun", "Building an Ice Castle: 10 vs 100 vs 1,000 Bricks (Uzun Video)"),
        ("Car 06.01", "02.00", "tahmin-buz-kapisi-96", "Guess The Bricks: Ice Castle Gate"),
        ("Per 07.01", "17.00", "telesiyej-40", "A Ski Lift With 40 Bricks"),
        ("Per 07.01", "02.00", "kar-tanesi-6-60-600", "Snowflake: 6 vs 60 vs 600 Bricks"),
        ("Cum 08.01", "17.00", "mors-30", "A Walrus With 30 Bricks"),
        ("Cum 08.01", "02.00", "kar-motoru-46", "Can I Build a Snowmobile Under 50 Bricks?"),
        ("Cmt 09.01", "17.00", "tahmin-dag-evi-135", "Guess The Bricks: Mountain Cabin"),
        ("Cmt 09.01", "02.00", "fok-20", "A Seal With Only 20 Bricks"),
        ("Paz 10.01", "17.00", "balon-5-50-500", "Hot Air Balloon: 5 vs 50 vs 500 Bricks"),
        ("Paz 10.01", "02.00", "eldiven-16", "Mittens With Only 16 Bricks"),
    ],
    "hafta4": [
        ("Pzt 11.01", "17.00", "yaris-arabasi-30", "A Race Car With 30 Bricks"),
        ("Pzt 11.01", "02.00", "roket-10-100-1000", "Rocket: 10 vs 100 vs 1,000 Bricks"),
        ("Sal 12.01", "17.00", "kar-treni-10-100-1000", "Snow Train: 10 vs 100 vs 1,000 Bricks"),
        ("Sal 12.01", "20.00", "tren-uzun", "Building a Snow Train: 10 vs 100 vs 1,000 Bricks (Uzun Video)"),
        ("Sal 12.01", "02.00", "tahmin-tren-istasyonu-114", "Guess The Bricks: Train Station"),
        ("Car 13.01", "17.00", "ejderha-40", "A Dragon With 40 Bricks"),
        ("Car 13.01", "02.00", "kale-kulesi-47", "Can I Build a Castle Tower Under 50 Bricks?"),
        ("Per 14.01", "17.00", "korsan-gemisi-10-100-1000", "Pirate Ship: 10 vs 100 vs 1,000 Bricks"),
        ("Per 14.01", "02.00", "robot-25", "A Robot With Only 25 Bricks"),
        ("Cum 15.01", "17.00", "t-rex-45", "A T-Rex With 45 Bricks"),
        ("Cum 15.01", "02.00", "tahmin-uzay-istasyonu-39", "Guess The Bricks: Space Station"),
        ("Cmt 16.01", "17.00", "yel-degirmeni-35", "A Windmill With 35 Bricks"),
        ("Cmt 16.01", "02.00", "agac-5-50-500", "Tree: 5 vs 50 vs 500 Bricks"),
        ("Paz 17.01", "17.00", "itfaiye-57", "Can I Build a Fire Truck Under 60 Bricks?"),
        ("Paz 17.01", "02.00", "astronot-20", "An Astronaut With Only 20 Bricks"),
    ],
    "son2gun": [
        ("Pzt 18.01", "17.00", "dag-kulubesi-10-100-1000", "Mountain Cabin: 10 vs 100 vs 1,000 Bricks"),
        ("Pzt 18.01", "20.00", "kulube-uzun", "Building a Cozy Mountain Cabin: 10 vs 100 vs 1,000 Bricks (Uzun Video)"),
        ("Pzt 18.01", "02.00", "tahmin-veranda-59", "Guess The Bricks: Cabin Porch"),
        ("Sal 19.01", "17.00", "fener-15", "A Lantern With Only 15 Bricks"),
        ("Sal 19.01", "02.00", "bonsai-5-50-500", "Bonsai Tree: 5 vs 50 vs 500 Bricks"),
    ],
}


def guvenli(s):
    return "".join(c for c in s if c not in '<>:"/\\|?*').strip()


def main():
    hafta, hedef = sys.argv[1], sys.argv[2]
    kok = os.path.join(hedef, "YouTube")
    os.makedirs(kok, exist_ok=True)
    eksik = []
    klasorler = []
    for k, (gun, saat, slug, baslik) in enumerate(HAFTALAR[hafta], 1):
        ad = guvenli(f"{k:02d} - {gun} - {saat} - {baslik.replace(' (Uzun Video)', '')}" + (" (Uzun Video)" if "Uzun" in baslik else ""))
        d = os.path.join(kok, ad)
        os.makedirs(d, exist_ok=True)
        for kaynak, hedef_ad in ((f"{slug}.mp4", "video.mp4"), (f"{slug}.aciklama.txt", "aciklama.txt"), (f"{slug}.srt", "altyazi.srt")):
            f = os.path.join(CIKTI, kaynak)
            if os.path.exists(f):
                shutil.copyfile(f, os.path.join(d, hedef_ad))
            else:
                eksik.append(kaynak)
        with open(os.path.join(d, "baslik.txt"), "w") as f:
            f.write(baslik.replace(" (Uzun Video)", "") + "\n")
        klasorler.append((ad, slug))
    print("\n".join(a for a, _ in klasorler))
    if eksik:
        print("EKSİK:", ", ".join(eksik))
    # Zip: Shorts tek dosyada, uzun video ayrı (gönderme sınırı 400 MB)
    for zad, secim in ((f"YouTube-{hafta}-Shorts.zip", lambda s: not s.endswith("-uzun")),
                       (f"YouTube-{hafta}-UzunVideo.zip", lambda s: s.endswith("-uzun"))):
        with zipfile.ZipFile(os.path.join(hedef, zad), "w", zipfile.ZIP_STORED) as z:
            for ad, slug in klasorler:
                if not secim(slug):
                    continue
                for f in sorted(os.listdir(os.path.join(kok, ad))):
                    z.write(os.path.join(kok, ad, f), os.path.join("YouTube", ad, f))
        print(zad, round(os.path.getsize(os.path.join(hedef, zad)) / 2 ** 20), "MB")


if __name__ == "__main__":
    main()
