"""
Al usar un run() para cada corrutina hola(), cada una se crea
en su propio gestor de eventos, en el que está ella sola.
"""

import asyncio


async def hello():
    print('¡Hola ...')
    await asyncio.sleep(1)
    print('... mundo!')


def main():
    co_h1 = hello()
    co_h2 = hello()
    co_h3 = hello()

    asyncio.run(co_h1)
    asyncio.run(co_h2)
    asyncio.run(co_h3)


if __name__ == "__main__":
    main()
