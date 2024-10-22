"""Crea una corrutina (main()), que a su vez crea otras tres
(todas a partir de hello()), y queda esperando a que terminen.
La corrutina hello() además recibe un parámetro que permite
identificarla.
"""

import asyncio


async def hello(id):
    print('¡Hola ...')
    await asyncio.sleep(1)
    print('... mundo!')
    return f"Yo era hello {id}"


async def main():
    co_hello1 = hello(1)
    co_hello2 = hello(2)
    co_hello3 = hello(3)
    result = await asyncio.gather(co_hello1, co_hello2, co_hello3)
    print(result)


if __name__ == "__main__":
    # Comienza la ejecución asíncrona con una corrutina, main()
    asyncio.run(main())
