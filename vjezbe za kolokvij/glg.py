
import asyncio
import random
from datetime import datetime


# Vremenske konstante
ROK_DOHVATA = 4.5
RAZMAK_CIKLUSA = 5
TRAJANJE_SIMULACIJE = 30
KORAK_ODGODE = 0.5

# Vjerojatnost da se rover zaglavi
VJEROJATNOST_ZAGLAVLJIVANJA = 0.30

# Sva uspješno pristigla očitanja
sva_ocitanja = []


# --------------------------------------------------
# 2.1 DOHVAT PODATAKA S ROVERA
# --------------------------------------------------

async def get_rover_data(rover_name: str) -> dict:

    pocetak = asyncio.get_running_loop().time()
    rok = pocetak + ROK_DOHVATA

    # Osnovno kašnjenje
    osnovno_kasnjenje = 0.5 + random.uniform(0.1, 2)

    await asyncio.sleep(osnovno_kasnjenje)

    # Provjera je li se rover zaglavio
    if random.random() < VJEROJATNOST_ZAGLAVLJIVANJA:
        raise ConnectionError(
            f"Rover {rover_name} nije uspio poslati podatke "
            "i treba hitnu pomoć Zemlje."
        )

    # Priprema jednog očitanja
    ocitanje = {
        "rover_name": rover_name,
        "timestamp": datetime.now().isoformat(),
        "temperature": random.uniform(-80, 0),
        "wind_speed": random.uniform(0, 20),
        "alien_signal": random.random() < 0.20
    }

    # Pokušaji slanja s linearnim backoffom
    odgoda = KORAK_ODGODE

    while True:

        # Provjera smetnje pri slanju
        if random.random() >= 0.5:
            return ocitanje

        # Ako je slanje ometeno, čekamo prije ponavljanja
        preostalo_vrijeme = rok - asyncio.get_running_loop().time()

        if preostalo_vrijeme <= 0:
            raise TimeoutError

        try:
            await asyncio.wait_for(
                asyncio.sleep(odgoda),
                timeout=preostalo_vrijeme
            )
        except TimeoutError:
            raise TimeoutError

        # Povećavanje odgode za sljedeći pokušaj
        odgoda += KORAK_ODGODE


# --------------------------------------------------
# POMOĆNE FUNKCIJE
# --------------------------------------------------

def spremi_ocitanje(ciklus, podaci):
    sva_ocitanja.append({
        "ciklus": ciklus,
        **podaci
    })


def ispisi_sva_ocitanja():

    print("\n========== SVA PRISTIGLA OČITANJA ==========")

    if not sva_ocitanja:
        print("Nema podataka.")
        return

    for ocitanje in sva_ocitanja:
        print(ocitanje)


# --------------------------------------------------
# 2.2 I 2.3 GLAVNI DIO SIMULACIJE
# --------------------------------------------------

async def obradi_rovera(rover_name, ciklus):

    try:
        podaci = await get_rover_data(rover_name)

        # Spremamo očitanje odmah po primitku
        spremi_ocitanje(ciklus, podaci)

        return podaci

    except TimeoutError:
        print(
            f"Dohvat podataka od rovera {rover_name} "
            "je preskočen zbog vremenskog ograničenja."
        )
        return None


async def main():

    pocetak_simulacije = asyncio.get_running_loop().time()

    try:

        for ciklus, t in enumerate(
            range(0, TRAJANJE_SIMULACIJE, RAZMAK_CIKLUSA),
            start=1
        ):

            # Čekanje do planiranog početka ciklusa
            ciljano_vrijeme = pocetak_simulacije + t
            preostalo = ciljano_vrijeme - asyncio.get_running_loop().time()

            if preostalo > 0:
                await asyncio.sleep(preostalo)

            print(f"\n========== CIKLUS {ciklus} ==========")

            # Istodobno pokretanje oba rovera
            zadaci = [
                asyncio.create_task(
                    obradi_rovera("Curiosity", ciklus)
                ),
                asyncio.create_task(
                    obradi_rovera("Perseverance", ciklus)
                )
            ]

            # Čekanje završetka oba dohvata
            rezultati = await asyncio.gather(*zadaci)

            # Ispis statistike samo s pristiglim očitanjima
            pristigli = [
                rezultat for rezultat in rezultati
                if rezultat is not None
            ]

            if not pristigli:
                print(f"Ciklus {ciklus}: nema podataka.")

            else:

                prosjecna_temperatura = sum(
                    r["temperature"] for r in pristigli
                ) / len(pristigli)

                prosjecna_brzina = sum(
                    r["wind_speed"] for r in pristigli
                ) / len(pristigli)

                signal = any(
                    r["alien_signal"] for r in pristigli
                )

                print(f"Prosječna temperatura: {prosjecna_temperatura:.2f} °C")
                print(f"Prosječna brzina vjetra: {prosjecna_brzina:.2f} m/s")
                print(f"Pronađen vanzemaljski signal: {signal}")

        # Redovni završetak simulacije
        await asyncio.sleep(
            max(
                0,
                pocetak_simulacije
                + TRAJANJE_SIMULACIJE
                - asyncio.get_running_loop().time()
            )
        )

        print("\nSIMULACIJA JE ZAVRŠENA.")

        ispisi_sva_ocitanja()

    except ConnectionError:

        # Otkazivanje svih preostalih zadataka
        for zadatak in zadaci:
            if not zadatak.done():
                zadatak.cancel()

        # Čekanje završetka otkazanih zadataka
        await asyncio.gather(*zadaci, return_exceptions=True)

        print("\nMy battery is low and it's getting dark")

        # Ispis svih do tada spremljenih očitanja
        ispisi_sva_ocitanja()


# --------------------------------------------------
# POKRETANJE PROGRAMA
# --------------------------------------------------

if __name__ == "__main__":
    asyncio.run(main())
