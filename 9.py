import json
import os


def json_yoz(fayl_nomi, malumot):
    with open(fayl_nomi, "w", encoding="utf-8") as f:
        json.dump(malumot, f, ensure_ascii=False, indent=4)

def sozlamalarni_yangilash():
    try:
        with open("sozlamalar.json", "r", encoding="utf-8") as f:
            sozlamalar = json.load(f)
    except FileNotFoundError:
        sozlamalar = {"til": "uz", "tema": "yorug'", "ovoz": 50}
        json_yoz("sozlamalar.json", sozlamalar)

    print("hozirgi holat:", sozlamalar)
    kalit = input("Kalit (til/tema/ovoz): ").strip()
    if kalit not in sozlamalar:
        print("bunday kalit yo'q")
        return

    qiymat = input("yangi qiymat: ").strip()
    if kalit == "ovoz":
        if not qiymat.isdecimal():
            print("ovoz butun son bo'lishi kerak")
            return
        qiymat = int(qiymat)

    sozlamalar[kalit] = qiymat
    json_yoz("sozlamalar.json", sozlamalar)
    print("yangi holat:", sozlamalar)
sozlamalarni_yangilash()