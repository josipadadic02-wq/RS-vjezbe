import asyncio
import time


async def posalji_zahtjev(kamera_id, trajanje):
    print(f"Slanje zahtjeva kameri {kamera_id}")
    await asyncio.sleep(trajanje)
    print(f"Primljen odgovor kamere {kamera_id}")
    return kamera_id


async def main():
    print("Predvideno sekvencijalno trajanje: 6 sekundi")
    print("Predvideno konkurentno trajanje: 3 sekunde")

    print("\nSekvencijalno izvrsavanje:")
    pocetak = time.perf_counter()

    await posalji_zahtjev(1, 3)
    await posalji_zahtjev(2, 1)
    await posalji_zahtjev(3, 2)

    kraj = time.perf_counter()
    print(f"Trajanje: {kraj - pocetak:.2f} sekundi")

    print("\nKonkurentno izvrsavanje:")
    pocetak = time.perf_counter()

    rezultati = await asyncio.gather(
        posalji_zahtjev(1, 3),
        posalji_zahtjev(2, 1),
        posalji_zahtjev(3, 2)
    )

    kraj = time.perf_counter()
    print(f"Trajanje: {kraj - pocetak:.2f} sekundi")
    print(f"Rezultati: {rezultati}")


asyncio.run(main())

# Kod konkurentnog izvrsavanja odgovori stizu redom
# 2, 3, 1 zbog razlicitog trajanja obrade.
# gather() vraca rezultate redoslijedom kojim su
# korutine proslijedene, odnosno 1, 2, 3.