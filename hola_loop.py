import asyncio

"""Crea una corrutina (main()), que a su vez crea otras tres
(todas a partir de hello()), y queda esperando a que terminen.
La corrutina hello() además maneja una variable global que utiliza
para mantener identificadores únicos para cada corrutina.
"""

counter = 1


async def hello():
    global counter
    my_counter = counter
    counter += 1
    print('¡Hola ...')
    await asyncio.sleep(1)
    print('... mundo!')
    return (f"Yo era hello {my_counter}, y el contador vale {counter}.")


async def main():
    co_hello1 = hello()
    co_hello2 = hello()
    co_hello3 = hello()
    result = await asyncio.gather(co_hello1, co_hello2, co_hello3)
    print(result)
    return "Las corrutinas hello() me han dicho: " + str(result)


if __name__ == "__main__":
    # Comienza la ejecución asíncrona con una corrutina, main()
    loop = asyncio.get_event_loop()
    try:
        print(loop.run_until_complete(main()))

    finally:
        loop.close()