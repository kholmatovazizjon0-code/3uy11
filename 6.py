import json
import os


def json_yoz(fayl_nomi, malumot):
    with open(fayl_nomi, "w", encoding="utf-8") as f:
        json.dump(malumot, f, ensure_ascii=False, indent=4)

def nusxa_ol(manba, nishon):
    if not os.path.isfile(manba):
        return 0
    
    if os.path.exists(nishon) and os.path.samefile(manba, nishon):
        return 0

    jami = 0
    with open(manba, "rb") as kirish, open(nishon, "wb") as chiqish:
        while True:
            bolak = kirish.read(4096)
            if not bolak:
                break
            jami += chiqish.write(bolak)
    return jami
manba = input("manba fayl: ")
nishon = input("nishon fayl: ")
print("nusxalandi: (bayt) ->", nusxa_ol(manba, nishon))