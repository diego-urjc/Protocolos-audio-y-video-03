"""
Contador simple. Crea una corrutina que cuenta de 1 a 5,
y al terminar devuelve el valor final. Muestra un mensaje
cuando el contador llega a 3.
"""

import asyncio


async def contador(id, time):
    print(f"Contador {id}: starting...")
    for cuenta in range(1, time + 1):
        print(f"Contador {id}:", cuenta)

        await asyncio.sleep(1)
    print(f"Contador {id}: finishing...")
    return cuenta


async def main():
    await asyncio.gather(contador('A', 4), contador('B',2 ), contador('C',6))

asyncio.run(main())



