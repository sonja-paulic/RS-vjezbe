import asyncio

baza_korisnika = [
    {'korisnicko_ime': 'mirko123', 'email': 'mirko123@gmail.com'},
    {'korisnicko_ime': 'ana_anic', 'email': 'aanic@gmail.com'},
    {'korisnicko_ime': 'maja_0x', 'email': 'majaaaaa@gmail.com'},
    {'korisnicko_ime': 'zdeslav032', 'email': 'deso032@gmail.com'}
]

baza_lozinka = [
    {'korisnicko_ime': 'mirko123', 'lozinka': 'lozinka123'},
    {'korisnicko_ime': 'ana_anic', 'lozinka': 'super_teska_lozinka'},
    {'korisnicko_ime': 'maja_0x', 'lozinka': 's324SDFfdsj234'},
    {'korisnicko_ime': 'zdeslav032', 'lozinka': 'deso123'}
]
async def autorizacija(korisnik, lozinka):
    await asyncio.sleep(2)

    baza = next(
        (x for x in baza_lozinka
         if x['korisnicko_ime'] == korisnik['korisnicko_ime']),
        None
    )

    if baza and baza['lozinka'] == lozinka:
        return f"Korisnik {korisnik['korisnicko_ime']}: Autorizacija uspješna."
    else:
        return f"Korisnik {korisnik['korisnicko_ime']}: Autorizacija neuspješna."


async def autentifikacija(korisnik):

    await asyncio.sleep(3)

    pronadeni_korisnik = next(
        (x for x in baza_korisnika
         if x['korisnicko_ime'] == korisnik['korisnicko_ime']
         and x['email'] == korisnik['email']),
        None
    )

    if pronadeni_korisnik is None:
        return f"Korisnik {korisnik['korisnicko_ime']} nije pronađen."

    rezultat = await autorizacija(
        pronadeni_korisnik,
        korisnik['lozinka']
    )

    return rezultat
async def main():

    korisnik = {
        'korisnicko_ime': 'mirko123',
        'email': 'mirko123@gmail.com',
        'lozinka': 'lozinka123'
    }

    rezultat = await autentifikacija(korisnik)

    print(rezultat)


asyncio.run(main())
