import asyncio
import time


# -------------------------
# 1.1 SINKRONO SLANJE SMS-a
# -------------------------

def send_SMS(message:str,phone_number:str) -> None:
    print("Zaprimljena SMS poruka", message)
    print("Broj telefona", phone_number)

    time.sleep(2)

    print("SMS uspješno poslan!")

def main_sync():
    pocetak=time.perf_counter()

    send_SMS("Bok Ana!", "0914567894")
    send_SMS("Bok Marko","0924675987")
    send_SMS("Bok Sanja!", "095844890")

    trajanje=time.perf_counter() - pocetak
    print("Sinkrono vrijeme:", trajanje)

# 1.2 ASINKRONO SLANJE SMS PORUKA

async def async_send_SMS(message:str, phone_number:str)->None:
    print("Zaprimljena SMS poruka", message)
    print("Broj telefona", phone_number)

    await asyncio.sleep(2)
    print("SMS uspješno poslan")


async def main_async():
    pocetak=time.perf_counter()
    
    # PRVI NACIN: GATHER
    await asyncio.gather(
        async_send_SMS("Pozdrav sonja", "0958488907"),
        async_send_SMS("Pozdrav marli", "0978986532"),
        async_send_SMS("Cao cico", "09874741230")
        )

    kraj=time.perf_counter()

    print("Vrijeme s gather:", kraj - pocetak)

    #DRUGI NACIN: CREATE_TASK

    pocetak= time.perf_counter()

    zadatak1=asyncio.create_task(
        async_send_SMS("Pozdrav sonja", "0958488907")
    )

    zadatak2=asyncio.create_task(
        async_send_SMS("pozdrav marli", "0963436852")
    )

    zadatak3=asyncio.create_task(
        async_SMS("cao cico", "09456836251")
    )

    await zadatak1
    await zadatak2
    await zadatak3
    kraj=time.perf_counter()

    print("Vrijeme s create_task:", kraj- pocetak)

#ASINKRONO SLANJE SA SEMAFOROM

    semafor=asyncio.Semaphore(2)

    async def slanje_sa_semaforom(message, phone_number):
        async with semafor:
            await async_send_SMS(message, phone_number)

    pocetak=time.perf_counter()

    await asyncio.gather(
    slanje_sa_semaforom("Pozdrav Ida", "0911111111"),
    slanje_sa_semaforom("Pozdrav Karlo", "0922222222"),
    slanje_sa_semaforom("Pozdrav Ana", "0933333333")
    )

    kraj=time.perf_counter()

    print("Vrijeme sa semaforom:", kraj- pocetak)

if __name__ == "__main__":
    main_sync()
    asyncio.run(main_async())




    








    



