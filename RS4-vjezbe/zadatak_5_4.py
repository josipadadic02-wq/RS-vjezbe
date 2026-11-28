import asyncio
import time

aktivni = 0
maksimalno = 0


async def obradi_zahtjev(broj_zahtjeva, semafor):
    global aktivni, maksimalno

    async with semafor:
        aktivni += 1
        maksimalno = max(maksimalno, aktivni)

        print(f"Zahtjev {broj_zahtjeva} zapocet. Aktivni: {aktivni}")

        await asyncio.sleep(1)

        aktivni -= 1
        print(f"Zahtjev {broj_zahtjeva} zavrsen. Aktivni: {aktivni}")


async def main():
    global aktivni, maksimalno

    for ogranicenje in [3, 4]:
        aktivni = 0
        maksimalno = 0

        semafor = asyncio.Semaphore(ogranicenje)

        print(f"\nOgranicenje: {ogranicenje}")

        pocetak = time.perf_counter()

        await asyncio.gather(
            *[obradi_zahtjev(i, semafor) for i in range(1, 9)]
        )

        trajanje = time.perf_counter() - pocetak

        print(f"Najveci broj aktivnih zahtjeva: {maksimalno}")
        print(f"Ukupno trajanje: {trajanje:.2f} sekundi")


asyncio.run(main())

# Uz ogranicenje od 3 zahtjeva potrebno je 3 sekunde.
# Uz ogranicenje od 4 zahtjeva potrebne su 2 sekunde.
# Trajanje procjenjujemo dijeljenjem broja zahtjeva
# s ogranicenjem, zaokruzivanjem na veci cijeli broj
# i mnozenjem s trajanjem jedne obrade.