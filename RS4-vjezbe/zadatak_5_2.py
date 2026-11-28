import asyncio
import aiohttp


async def dohvati_cinjenicu(klijent, broj_zahtjeva):
    async with klijent.get("https://catfact.ninja/fact") as response:
        response.raise_for_status()
        podaci = await response.json()

        fact = podaci["fact"]
        length = podaci["length"]

        print(f"Primljen odgovor za zahtjev {broj_zahtjeva}")

        return broj_zahtjeva, fact, length


async def main():
    async with aiohttp.ClientSession() as klijent:
        rezultati = await asyncio.gather(
            dohvati_cinjenicu(klijent, 1),
            dohvati_cinjenicu(klijent, 2),
            dohvati_cinjenicu(klijent, 3),
            dohvati_cinjenicu(klijent, 4),
            dohvati_cinjenicu(klijent, 5)
        )

    najdulja = max(rezultati, key=lambda x: x[2])

    print("\nNajdulja cinjenica:")
    print(f"Tekst: {najdulja[1]}")
    print(f"Duljina: {najdulja[2]}")
    print(f"Broj zahtjeva: {najdulja[0]}")


asyncio.run(main())