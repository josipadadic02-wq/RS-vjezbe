import asyncio
import aiohttp

SIMULACIJA = False


async def dohvati_cinjenicu(klijent, broj_zahtjeva):
    async with klijent.get("https://catfact.ninja/fact") as response:
        response.raise_for_status()
        podaci = await response.json()
        return podaci["fact"]


async def simuliraj_dohvat(broj_zahtjeva, pokusaj):
    if broj_zahtjeva == 2 and pokusaj == 1:
        await asyncio.sleep(3)

    await asyncio.sleep(0.1)

    if broj_zahtjeva == 5:
        raise aiohttp.ClientResponseError(
            None, (), status=503
        )

    return f"Simulirana cinjenica {broj_zahtjeva}"


async def dohvati_s_ponavljanjem(klijent, broj_zahtjeva, semafor):
    odgoda = 0.5

    for pokusaj in range(1, 4):
        try:
            async with semafor:
                if SIMULACIJA:
                    cinjenica = await asyncio.wait_for(
                        simuliraj_dohvat(broj_zahtjeva, pokusaj),
                        timeout=2
                    )
                else:
                    cinjenica = await asyncio.wait_for(
                        dohvati_cinjenicu(klijent, broj_zahtjeva),
                        timeout=2
                    )

            return broj_zahtjeva, pokusaj, cinjenica, None

        except asyncio.TimeoutError:
            greska = "Istek vremena"

        except aiohttp.ClientResponseError as e:
            greska = f"HTTP status {e.status}"

            if e.status != 503:
                return broj_zahtjeva, pokusaj, None, greska

        except aiohttp.ClientError:
            return broj_zahtjeva, pokusaj, None, "Greska veze"

        if pokusaj < 3:
            await asyncio.sleep(odgoda)
            odgoda *= 2

    return broj_zahtjeva, pokusaj, None, greska


async def main():
    semafor = asyncio.Semaphore(3)

    async with aiohttp.ClientSession() as klijent:
        rezultati = await asyncio.gather(
            *[
                dohvati_s_ponavljanjem(klijent, i, semafor)
                for i in range(1, 9)
            ]
        )

    uspjesni = 0
    neuspjesni = 0
    ukupno_pokusaja = 0

    for broj, pokusaji, cinjenica, greska in rezultati:
        ukupno_pokusaja += pokusaji

        print(f"\nZahtjev {broj}")
        print(f"Broj pokusaja: {pokusaji}")

        if greska is None:
            uspjesni += 1
            print(f"Cinjenica: {cinjenica}")
        else:
            neuspjesni += 1
            print(f"Neuspjeh: {greska}")

    print("\nUkupni rezultati:")
    print(f"Dohvacene cinjenice: {uspjesni}")
    print(f"Neuspjesni zahtjevi: {neuspjesni}")
    print(f"Ukupno pokusaja: {ukupno_pokusaja}")


asyncio.run(main())