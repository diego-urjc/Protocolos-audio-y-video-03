"""
Normalmente no creo las corrutinas y luego las ejecuto,
o me quedo esperando por ellas, sino que lo hago todo
de una vez.
"""

import asyncio

counter = 1


async def other():
    global counter
    my_id = counter
    counter += 1
    print(f'Otra ... ({my_id})')
    # co_sleep = asyncio.sleep(1)
    # await co_sleep
    await asyncio.sleep(1)
    print(f"... corrutina ({my_id})")
    return (f"Yo era other {my_id}")


async def hello(id):
    print(f'¡Hola ... ({id})')
    # co_sleep = asyncio.sleep(1)
    # await co_sleep
    await asyncio.sleep(1)
    print(f'... mundo! ({id})')
    # co_other = other()
    # resultado = await co_other
    # print(resultado)
    print(await other())
    return f"Yo era hello {id}"


async def main():
    result = await asyncio.gather(hello(1), hello(2), hello(3))
    print(result)


if __name__ == "__main__":
    # Comienza la ejecución asíncrona con una corrutina, main()
    asyncio.run(main())
