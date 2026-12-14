import asyncio
import time


def send_SMS(message:str, phone_number:str) -> None:
    print("SMS poruka:", message)
    print("Broj telefona:", phone_number)

    time.sleep(2)
    print("Poruka uspješno poslana!")

def main_sync():
    pocetak=time.perf_counter()
    send_SMS("Pozdrav Lara", "0958488907")
    send_SMS("Pozdrav Klara", "0924796300")
    send_SMS("Pozdrav Tara", "094694523")

    trajanje=time.perf_counter() - pocetak

    print("Sinkrono trajanje:", trajanje)

async def async_send_SMS(message:str, phone_number:str) -> None:
     print("SMS poruka:", message)
     print("Broj telefona:", phone_number)

     await asyncio.sleep(2)
     print("Poruka uspješno zaprimljena!")

async def main_async():
    pocetak=time.perf_counter()
    await asyncio.gather(
        async_send_SMS("Pozdrav dubravko", "095848890"),
        async_send_SMS("Pozdrav gubarko", "095848890"),
        async_send_SMS("Pozdrav lubravko", "095848890")
    )

    kraj=time.perf_counter() 
    print("Sa gather:", kraj - pocetak)
main_sync()
asyncio.run(main_async())


... # 1.2: zasebno izmjerite slanje s gather() i bez njega.
... # 1.3: ponovno pošaljite sve tri poruke uz zajednički semafor.





