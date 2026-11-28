import asyncio

trajanje_treceg = 0.1


async def dohvati_brzinu(pokusaj):
    if pokusaj == 1:
        await asyncio.sleep(0.8)
    elif pokusaj == 2:
        await asyncio.sleep(0.6)
    else:
        await asyncio.sleep(trajanje_treceg)

    return 54


async def dohvati_s_ponavljanjem():
    odgoda = 0.5

    for pokusaj in range(1, 4):
        print(f"Pokusaj {pokusaj}")

        try:
            brzina = await asyncio.wait_for(
                dohvati_brzinu(pokusaj), timeout=0.3
            )

            print(f"Uspjesan dohvat: {brzina} km/h")
            return brzina

        except asyncio.TimeoutError:
            print("Istek vremena")

            if pokusaj < 3:
                print(f"Cekanje: {odgoda} sekundi")
                await asyncio.sleep(odgoda)
                odgoda *= 2

    print("Dohvat nije uspio nakon tri pokusaja.")
    return None


async def main():
    global trajanje_treceg

    print("Prvi slucaj:")
    trajanje_treceg = 0.1
    await dohvati_s_ponavljanjem()

    print("\nDrugi slucaj:")
    trajanje_treceg = 0.8
    await dohvati_s_ponavljanjem()


asyncio.run(main())

# Klijent salje ukupno tri zahtjeva.
# Izmedu pokusaja ceka dva puta: 0.5 i 1 sekundu.
# Nakon treceg neuspjeha nema dodatnog cekanja.