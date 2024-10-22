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
    await asyncio.sleep(1)
    print(f"... corrutina ({my_id})")
    return (f"Yo era other {my_id}")


async def hello(id):
    print(f'¡Hola ... ({id})')
    await asyncio.sleep(1)
    print(f'... mundo! ({id})')
    print(await other())
    return f"Yo era hello {id}"


async def main():
    result = await asyncio.gather(hello(1), hello(2), hello(3))
    print(result)


if __name__ == "__main__":
    # Comienza la ejecución asíncrona con una corrutina, main()
    loop = asyncio.get_event_loop()
    try:
        loop.run_until_complete(main())
    finally:
        loop.close()
