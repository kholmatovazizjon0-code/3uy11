import json


def xavfsiz_oqi(fayl_nomi):
    try:
        with open(fayl_nomi, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("fayl topilmadi")
    except json.JSONDecodeError:
        print("JSON xato")
    return None


print(xavfsiz_oqi("talabalar.json"))