import asyncio
import time


def send_SMS(message: str, phone_number: str) -> None:
    print("SMS poruka:" ,message)
    print("Broj telfona:", phone_number)

    time.sleep(2)

    print("SMS uspješno poslan")

def main_sync():
    pocetak=time.perf_counter()
    send_SMS("Potdrav brle", "09736458976")
    send_SMS("Pozdrav cvrle", "0345689523")
    send_SMS("Cao cao", "0912365963")
    trajanje=time.perf_counter() - pocetak
    print("Siknorono trajanje slanja:", trajanje)
... # 1.1: izmjerite tri sekvencijalna slanja.
async def async_send_SMS (message:str, phone_number:str) -> None:
      print("SMS poruka:" ,message)
      print("Broj telfona:", phone_number)

      await asyncio.sleep(2)

      print("Poruka uspješno poslana")

async def main_async():
     pocetak=time.perf_counter()
     poruke =[
     ("Pozdrav Zdravko", "0958488907")
     ("Pozdrav Dragane", "0924563456")
     ("Cao Sonja", "0968476321")
     ]

     trajanje=time.perf_counter() - pocetak

     print("Asinkrono trajanje:", trajanje)

asyncio.run(main_async())




    



