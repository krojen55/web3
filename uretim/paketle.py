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
