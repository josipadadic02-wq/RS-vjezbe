import asyncio


async def dohvati_brzinu(kamera_id):
    if kamera_id == 1:
        await asyncio.sleep(0.2)
        return 48

    elif kamera_id == 2:
        await asyncio.sleep(2)
        return 65

    elif kamera_id == 3:
        await asyncio.sleep(0.1)
        raise ConnectionError("Greska veze")

    elif kamera_id == 4:
        await asyncio.sleep(0.4)
        return 52


async def obradi_ocitanje(kamera_id):
    try:
        brzina = await asyncio.wait_for(
            dohvati_brzinu(kamera_id), timeout=1
        )
        return kamera_id, brzina, None

    except asyncio.TimeoutError:
        return kamera_id, None, "Istek vremena"

    except ConnectionError:
        return kamera_id, None, "Greska veze"


async def main():
    rezultati = await asyncio.gather(
        obradi_ocitanje(1),
        obradi_ocitanje(2),
        obradi_ocitanje(3),
        obradi_ocitanje(4)
    )

    uspjesna_ocitanja = []

    for kamera_id, brzina, greska in rezultati:
        if greska is None:
            print(f"Kamera {kamera_id}: {brzina} km/h")
            uspjesna_ocitanja.append(brzina)
        else:
            print(f"Kamera {kamera_id}: {greska}")

    if uspjesna_ocitanja:
        prosjek = sum(uspjesna_ocitanja) / len(uspjesna_ocitanja)
        print(f"Prosjecna brzina: {prosjek:.2f} km/h")
    else:
        print("Nema uspjesnih ocitanja.")


asyncio.run(main())

# Ako sve cetiri kamere zakasne, program ce za svaku
# ispisati istek vremena, a na kraju ce ispisati
# "Nema uspjesnih ocitanja."