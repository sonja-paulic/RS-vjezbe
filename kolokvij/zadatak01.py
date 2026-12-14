import asyncio
import time

def send_SMS(message:str, phone_number:str) -> None:
    print("SMS poruka:", message)
    print("Broj telefona:", phone_number)

    time.sleep(2)

    print("SMS poruka uspješno poslana!")

def main_sync():
    pocetak = time.perf_counter()
    send_SMS("Pozdrav Ida", "0947896531")
    send_SMS("Pozdrav Karlo", "0954741236")
    send_SMS("Pozdrav Zdravko", "0964789120")

    trajanje=time.perf_counter() - pocetak
    print("Sinkrono trajanje:", trajanje)

async def async_send_SMS(message:str, phone_number: str) -> None:
      print("SMS poruka:", message)
      print("Broj telefona:", phone_number)

      await asyncio.sleep(2)

      print("Poruka uspješno zaprimljena")

async def main_async():
     poruke=[
          ("Pozdrav Sonja", "0947896531"),
          ("Pozdrav Marley", "0954741236"),
          ("Pozdrav Cico", "0964789120")
     ]
 # PRVI NACIN: GATHER
     pocetak = time.perf_counter()
     await asyncio.gather(
        async_send_SMS(poruke[0][0], poruke[0][1]),
        async_send_SMS(poruke[1][0], poruke[1][1]),
        async_send_SMS(poruke[2][0], poruke[2][1]) 
     )

     trajanje=time.perf_counter() - pocetak
     print("Vrijeme s gather():", trajanje)

     # DRUGI NACIN: CREATE_TASK

     pocetak = time.perf_counter()
     task1= asyncio.create_task(
        async_send_SMS(poruke[0][0], poruke[0][1])
     )

     task2 = asyncio.create_task(
        async_send_SMS(poruke[1][0], poruke[1][1])
    )

     task3 = asyncio.create_task(
        async_send_SMS(poruke[2][0], poruke[2][1])
    )

     await task1
     await task2
     await task3

     trajanje = time.perf_counter() - pocetak
     print("Vrijeme bez gather():",trajanje)

main_sync()
asyncio.run(main_async())


    




     



    
