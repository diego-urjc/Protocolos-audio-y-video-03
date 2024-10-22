"""
Contador simple. Crea una corrutina que cuenta de 1 a 5,
y al terminar devuelve el valor final. Muestra un mensaje
cuando el contador llega a 3.
"""

import asyncio


async def contador(avisa, final):
    print("Contador: comenzando...")
    for cuenta in range(1, final + 1):
        print("Contador:", cuenta)
        if cuenta == avisa:
            print("Contador: avisa =", avisa)
        await asyncio.sleep(1)
    print("Contador: terminado")
    return cuenta


async def main():
    co_contador = contador(3, 5)
    cuenta = await co_contador
    print("Main: final =", cuenta)


if __name__ == "__main__":
    asyncio.run(main())
