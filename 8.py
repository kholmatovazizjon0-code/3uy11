import json
import os
def json_yoz(fayl_nomi, malumot):
    with open(fayl_nomi, "w", encoding="utf-8") as f:
        json.dump(malumot, f, ensure_ascii=False, indent=4)


def xavfsiz_oqi(fayl_nomi):
    try:
        with open(fayl_nomi, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Fayl topilmadi")
    except json.JSONDecodeError:
        print("JSON xato")
    return None

def talabalar_tahlili():
    talabalar = xavfsiz_oqi("talabalar.json")
    if not talabalar:
        print("Talabalar ro'yxati yo'q yoki bo'sh")
        return

    eng_yaxshi = max(talabalar, key=lambda t: t["ball"])
    ortacha = sum(t["ball"] for t in talabalar) / len(talabalar)
    otganlar = [t for t in talabalar if t["ball"] > 70]

    print(f"Eng yuqori ball: {eng_yaxshi['ism']} - {eng_yaxshi['ball']}")
    print(f"O'rtacha ball: {ortacha:.2f}")
    json_yoz("otganlar.json", otganlar)
talabalar_tahlili()