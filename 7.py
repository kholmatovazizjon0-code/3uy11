import json
import os


def json_yoz(fayl_nomi, malumot):
    with open(fayl_nomi, "w", encoding="utf-8") as f:
        json.dump(malumot, f, ensure_ascii=False, indent=4)

def kontakt_qoshish():
    try:
        with open("kontaktlar.json", "r", encoding="utf-8") as f:
            kontaktlar = json.load(f)
    except FileNotFoundError:
        kontaktlar = {}

    ism = input("Ism: ").strip()
    telefon = input("Telefon: ").strip()
    kontaktlar[ism] = telefon

    json_yoz("kontaktlar.json", kontaktlar)
    print("jami kontaktlar:", len(kontaktlar))
kontakt_qoshish()