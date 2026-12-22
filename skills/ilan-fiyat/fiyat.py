#!/usr/bin/env python3
"""Benzer ilan fiyatlarından ilan fiyatı, hedef ve alt sınır hesaplar. Örnek: fiyat.py 14500 15000 13900 --durum iyi"""
import argparse
from statistics import median

KATSAYI = {"yeni": 1.05, "iyi": 1.0, "kullanilmis": 0.9, "arizali": 0.5}


def yuvarla(x):
    adim = 10 if x < 1000 else 50 if x < 5000 else 100 if x < 50000 else 500
    return int(round(x / adim) * adim)


def hesapla(fiyatlar, durum="iyi"):
    if not fiyatlar or min(fiyatlar) <= 0:
        raise ValueError("Fiyatlar sıfırdan büyük olmalı.")
    orta = median(fiyatlar)
    # ortancanın yarısından ucuz ya da iki katından pahalı ilanlar hesaba katılmaz
    kalan = [f for f in fiyatlar if orta / 2 <= f <= orta * 2]
    hedef = median(kalan) * KATSAYI[durum]
    return {
        "ilan": yuvarla(hedef * 1.08),  # pazarlık payı
        "hedef": yuvarla(hedef),
        "alt": yuvarla(hedef * 0.92),
        "kullanilan": sorted(kalan),
        "disarida": sorted(f for f in fiyatlar if f not in kalan),
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("fiyatlar", nargs="+", type=float)
    p.add_argument("--durum", choices=KATSAYI, default="iyi")
    a = p.parse_args()
    try:
        s = hesapla(a.fiyatlar, a.durum)
    except ValueError as e:
        p.error(str(e))
    tl = lambda x: f"{x:,.0f} TL".replace(",", ".")
    print(f"İlan fiyatı : {tl(s['ilan'])}\nHedef       : {tl(s['hedef'])}\nAlt sınır   : {tl(s['alt'])}")
    print(f"Kullanılan  : {len(s['kullanilan'])} ilan" + (" (az veri, dikkatli ol)" if len(s["kullanilan"]) < 4 else ""))
    if s["disarida"]:
        print("Dışarıda    : " + ", ".join(tl(x) for x in s["disarida"]))
