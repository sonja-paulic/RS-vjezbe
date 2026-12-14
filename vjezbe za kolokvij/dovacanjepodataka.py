import asyncio

async def dohvati_podatke():
    await asyncio.sleep(3)
    podaci=[broj for broj in range(1,10)]
    print("dohvaćam podatke...")
    return podaci

async def main():
    rezultat= await dohvati_podatke()
    print(rezultat)

asyncio.run(main())